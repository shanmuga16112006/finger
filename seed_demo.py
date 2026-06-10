"""
seed_demo.py
============
Populates the database with sample candidates and voters for quick demo.
Run: python seed_demo.py
"""
from app import create_app, db
from app.models import Candidate, Voter, FingerprintTemplate

app = create_app("development")

CANDIDATES = [
    {"candidate_id": "CND001", "full_name": "Arun Kumar",    "party": "National Democratic Party",   "constituency": "Central District"},
    {"candidate_id": "CND002", "full_name": "Priya Sharma",  "party": "Progressive Alliance",        "constituency": "Central District"},
    {"candidate_id": "CND003", "full_name": "Rajan Thomas",  "party": "United People's Front",       "constituency": "Central District"},
    {"candidate_id": "CND004", "full_name": "Meena Devi",    "party": "Green Future Party",          "constituency": "Central District"},
]

VOTERS = [
    {"voter_id": "VOT001", "full_name": "Ramesh Kumar",    "age": 35, "mobile_number": "9876543210", "fp_id": "FP001RAMESH"},
    {"voter_id": "VOT002", "full_name": "Sunita Patel",    "age": 28, "mobile_number": "9876543211", "fp_id": "FP002SUNITA"},
    {"voter_id": "VOT003", "full_name": "Mohan Das",       "age": 45, "mobile_number": "9876543212", "fp_id": "FP003MOHAN"},
    {"voter_id": "VOT004", "full_name": "Anita Singh",     "age": 31, "mobile_number": "9876543213", "fp_id": "FP004ANITA"},
    {"voter_id": "VOT005", "full_name": "Vijay Krishnan",  "age": 52, "mobile_number": "9876543214", "fp_id": "FP005VIJAY"},
]

with app.app_context():
    added = 0
    for c in CANDIDATES:
        if not Candidate.query.filter_by(candidate_id=c["candidate_id"]).first():
            db.session.add(Candidate(**c))
            added += 1
    print(f"Added {added} candidates.")

    added = 0
    for v in VOTERS:
        fp_id = v.pop("fp_id")
        if not Voter.query.filter_by(voter_id=v["voter_id"]).first():
            if not FingerprintTemplate.query.filter_by(fingerprint_id=fp_id).first():
                db.session.add(FingerprintTemplate(
                    fingerprint_id=fp_id, template_data="DEMO"
                ))
            db.session.add(Voter(fingerprint_id=fp_id, **v))
            added += 1
    db.session.commit()
    print(f"Added {added} voters.")
    print("\nDemo fingerprint IDs for voting portal:")
    for v in VOTERS:
        pass  # already popped fp_id above; re-print from the original list

VOTER_FPS = [
    ("VOT001", "FP001RAMESH"),
    ("VOT002", "FP002SUNITA"),
    ("VOT003", "FP003MOHAN"),
    ("VOT004", "FP004ANITA"),
    ("VOT005", "FP005VIJAY"),
]
print("\n  Voter ID  | Fingerprint ID")
print("  ----------|----------------")
for vid, fp in VOTER_FPS:
    print(f"  {vid}    | {fp}")

print("\nDone! Run: python run.py")
