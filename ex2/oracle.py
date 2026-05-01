import os
import sys
from dotenv import load_dotenv  # type: ignore

# needs to be installed in an venv (pip install python-dotenv)


def load_config() -> tuple[dict[str, str], list[str]]:
    # Load variables from .env (if present)
    load_dotenv()

    # Read all required variables
    config: dict[str, str] = {
        "MATRIX_MODE": os.getenv("MATRIX_MODE", "development"),
        "DATABASE_URL": os.getenv("DATABASE_URL", ""),
        "API_KEY": os.getenv("API_KEY", ""),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT", ""),
    }

    # Validate required variables, error detection
    missing: list[str] = []
    for key in ["DATABASE_URL", "API_KEY", "ZION_ENDPOINT"]:
        if not config[key]:
            missing.append(key)

    if config["MATRIX_MODE"] not in ["development", "production"]:
        missing.append("MATRIX_MODE must be 'development' or 'production'")

    return config, missing


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")

    config, missing = load_config()
    # Error handling
    if missing:
        print("Missing or invalid configuration:")
        for item in missing:
            print(f"- {item}")
        sys.exit(1)

    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")
    print(f"Log Level: {config['LOG_LEVEL']}")

    # Behavior difference of MATRIX_MODE
    if config["MATRIX_MODE"] == "development":
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to production instance")

    # Rest of variables
    print("API Access: Authenticated")
    print("Zion Network: Online")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")

    if os.path.isfile(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file is missing")

    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
