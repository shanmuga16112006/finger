"""
Entry point for the Fingerprint Voting System.
Run: python run.py
"""
import os
from app import create_app

app = create_app(os.environ.get("FLASK_ENV", "development"))

if __name__ == "__main__":
    print("=" * 60)
    print("  VoteSecure — Fingerprint-Based Voting System")
    print("  http://127.0.0.1:5000")
    print("  Admin credentials: admin / Admin@12345")
    print("=" * 60)
    app.run(host="0.0.0.0", port=5000, debug=True)
