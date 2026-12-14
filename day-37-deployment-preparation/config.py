import os


def load_config():
    secret = os.environ.get("SECRET_KEY")
    if not secret:
        raise RuntimeError("SECRET_KEY is not set")
    return {
        "SECRET_KEY": secret,
        "DATABASE_URL": os.environ.get("DATABASE_URL", "sqlite:///app.db"),
        "DEBUG": os.environ.get("DEBUG", "false").lower() == "true",
    }


if __name__ == "__main__":
    config = load_config()
    print("Database:", config["DATABASE_URL"])
    print("Debug   :", config["DEBUG"])
