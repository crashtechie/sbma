import os
import re
import secrets


def generate_secret_key() -> str:
    return secrets.token_urlsafe(50)


def generate_postgres_password() -> str:
    return secrets.token_urlsafe(16)


def generate_health_check_secret_key() -> str:
    return secrets.token_urlsafe(32)


def _replace_or_append_env_value(lines: list[str], key: str, value: str) -> list[str]:
    pattern = re.compile(rf"^\s*#?\s*{re.escape(key)}\s*=.*$")
    replacement = f"{key}={value}\n"
    updated_lines: list[str] = []
    replaced = False

    for line in lines:
        if pattern.match(line):
            if not replaced:
                updated_lines.append(replacement)
                replaced = True
            continue
        updated_lines.append(line)

    if not replaced:
        if updated_lines and not updated_lines[-1].endswith("\n"):
            updated_lines[-1] = f"{updated_lines[-1]}\n"
        updated_lines.append(replacement)

    return updated_lines


def update_env_file(
    secret_key: str, postgres_password: str, health_check_secret_key: str
) -> None:
    env_path = os.path.join(os.path.dirname(__file__), "..", ".env")

    with open(env_path, "r") as file:
        lines = file.readlines()

    lines = _replace_or_append_env_value(lines, "DJANGO_SECRET_KEY", secret_key)
    lines = _replace_or_append_env_value(lines, "POSTGRES_PASSWORD", postgres_password)
    lines = _replace_or_append_env_value(
        lines, "HEALTH_CHECK_SECRET_KEY", health_check_secret_key
    )

    with open(env_path, "w") as file:
        file.writelines(lines)


if __name__ == "__main__":
    new_secret_key = generate_secret_key()
    new_postgres_password = generate_postgres_password()
    new_health_check_secret_key = generate_health_check_secret_key()
    update_env_file(new_secret_key, new_postgres_password, new_health_check_secret_key)
    print(
        "Secret key, PostgreSQL password, and health check secret key have been rotated and updated in the .env file."
    )
