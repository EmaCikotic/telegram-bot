import asyncio
import hmac
import json
import signal
import sys

from telegram import Update
from tornado.httpserver import HTTPServer
from tornado.web import Application, HTTPError, RequestHandler


class HealthHandler(RequestHandler):
    def get(self):
        self.set_header("Content-Type", "text/plain; charset=utf-8")
        self.set_header("Cache-Control", "no-store")
        self.write("OK")


class TelegramWebhookHandler(RequestHandler):
    def initialize(self, telegram_app, secret):
        self.telegram_app = telegram_app
        self.secret = secret

    async def post(self):
        supplied_secret = self.request.headers.get(
            "X-Telegram-Bot-Api-Secret-Token", ""
        )

        if not hmac.compare_digest(
            supplied_secret.encode("utf-8"), self.secret.encode("utf-8")
        ):
            raise HTTPError(403)

        try:
            data = json.loads(self.request.body)
            if not isinstance(data, dict) or type(data.get("update_id")) is not int:
                raise ValueError("Missing update ID.")
            update = Update.de_json(data, self.telegram_app.bot)
        except (ValueError, TypeError, KeyError, UnicodeDecodeError):
            raise HTTPError(400, reason="Invalid Telegram update") from None

        await self.telegram_app.update_queue.put(update)
        self.set_header("Content-Type", "text/plain; charset=utf-8")
        self.write("OK")


async def run_webhook_with_health(telegram_app, public_url, secret, port):
    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()

    # Render uses SIGTERM when stopping or replacing the service.
    if sys.platform != "win32":
        loop.add_signal_handler(signal.SIGTERM, stop_event.set)

    web_app = Application(
        [
            (r"/health/?", HealthHandler),
            (
                r"/telegram/?",
                TelegramWebhookHandler,
                {"telegram_app": telegram_app, "secret": secret},
            ),
        ]
    )
    server = HTTPServer(web_app)

    try:
        async with telegram_app:
            await telegram_app.start()
            try:
                server.listen(port, address="0.0.0.0")
                await telegram_app.bot.set_webhook(
                    url=f"{public_url.rstrip('/')}/telegram",
                    secret_token=secret,
                )
                await stop_event.wait()
            finally:
                server.stop()
                await server.close_all_connections()
                await telegram_app.stop()
    finally:
        if sys.platform != "win32":
            loop.remove_signal_handler(signal.SIGTERM)
