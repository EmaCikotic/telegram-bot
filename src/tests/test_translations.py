"""Run from the repository root: python src/tests/check_translations.py.

Inspects source files only. Does not import the bot, access Supabase,
or send Telegram messages.
"""

import ast
from pathlib import Path
from string import Formatter


def main():
    src = Path.cwd() / "src"
    translations_path = src / "localization" / "translations.py"
    tree = ast.parse(translations_path.read_text(encoding="utf-8-sig"))
    assignment = next(
        node for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "TRANSLATIONS" for t in node.targets)
    )
    errors = []

    # Python otherwise silently accepts duplicate dictionary keys.
    for node in ast.walk(assignment.value):
        if isinstance(node, ast.Dict):
            seen = set()
            for key in node.keys:
                if isinstance(key, ast.Constant):
                    if key.value in seen:
                        errors.append(f"Duplicate key {key.value!r} at line {key.lineno}")
                    seen.add(key.value)

    translations = ast.literal_eval(assignment.value)
    english = translations["en"]
    slovenian = translations["sl"]

    for language, messages in translations.items():
        for key in english.keys() - messages.keys():
            errors.append(f"Missing {language} translation: {key}")
        for key in messages.keys() - english.keys():
            errors.append(f"Missing English translation: {key}")

    def fields(message):
        return {
            (field, spec, conversion)
            for _, field, spec, conversion in Formatter().parse(message)
            if field is not None
        }

    for key in english.keys() & slovenian.keys():
        if fields(english[key]) != fields(slovenian[key]):
            errors.append(f"Different English/Slovenian placeholders: {key}")

    for path in src.rglob("*.py"):
        module = ast.parse(path.read_text(encoding="utf-8-sig"))
        for node in ast.walk(module):
            if (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "translate"
                and len(node.args) >= 2
                and isinstance(node.args[1], ast.Constant)
                and isinstance(node.args[1].value, str)
            ):
                key = node.args[1].value
                for language, messages in translations.items():
                    if key not in messages:
                        errors.append(f"{path}:{node.lineno}: missing {language} key {key!r}")

    if errors:
        print("\n".join(sorted(set(errors))))
        raise SystemExit(1)

    print(f"Translation checks passed: {len(english)} keys per language.")
    print("Checked duplicate keys, matching placeholders and literal translate() references.")
    print("Dynamic warning keys, wording and Telegram behavior still require review/testing.")


if __name__ == "__main__":
    main()
