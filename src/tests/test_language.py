import os

from localization.translations import translate
from storage.database import get_database
from storage.language_storage import load_user_language, save_user_language

get_database()  # Loads the project's .env settings.
user_id = int(os.environ["OWNER_USER_ID"])

original = load_user_language(user_id)

try:
    for language in ("sl", "en"):
        save_user_language(user_id, language)
        saved = load_user_language(user_id)

        assert saved == language
        print(saved, translate(saved, "language_saved"))
finally:
    save_user_language(user_id, original)