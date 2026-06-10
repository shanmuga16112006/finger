import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "vote-secure-key-2024-change-in-prod"
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or \
        "sqlite:///" + os.path.join(BASE_DIR, "voting.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True

    # Fingerprint sensor serial port (update as needed)
    FINGERPRINT_PORT = os.environ.get("FINGERPRINT_PORT") or "COM3"
    FINGERPRINT_BAUD = int(os.environ.get("FINGERPRINT_BAUD") or 57600)

    # Simulation mode when no physical sensor is connected
    FINGERPRINT_SIMULATE = os.environ.get("FINGERPRINT_SIMULATE", "true").lower() == "true"

    # WebAuthn / Passkeys
    # RP_ID must match the domain the app is served from (no port).
    # For Android phone access on LAN, set this to your PC's LAN IP.
    # e.g. WEBAUTHN_RP_ID=192.168.1.5  WEBAUTHN_ORIGIN=http://192.168.1.5:5000
    WEBAUTHN_RP_ID     = os.environ.get("WEBAUTHN_RP_ID", "localhost")
    WEBAUTHN_RP_ORIGIN = os.environ.get("WEBAUTHN_RP_ORIGIN", "http://localhost:5000")

    ADMIN_DEFAULT_USERNAME = "admin"
    ADMIN_DEFAULT_PASSWORD = "Admin@12345"


class DevelopmentConfig(Config):
    DEBUG = True
    FINGERPRINT_SIMULATE = True


class ProductionConfig(Config):
    DEBUG = False
    FINGERPRINT_SIMULATE = False


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}
