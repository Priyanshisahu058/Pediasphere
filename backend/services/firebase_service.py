import os
import logging
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

# Mock data store for local development/testing without live Firebase credentials
MOCK_CHILD_RECORDS = {
    "sample_user_123": {
        "childData": {
            "name": "Aarav Sharma",
            "gender": "Male",
            "diet": "Vegetarian",
            "country": "India",
            "allergies": "Peanuts",
            "age": {"years": 2, "months": 6, "days": 10}
        },
        "weightHistory": [
            {"date": "2023-08-01", "weight_kg": 3.2},
            {"date": "2023-11-01", "weight_kg": 5.8},
            {"date": "2024-02-01", "weight_kg": 7.5},
            {"date": "2024-05-01", "weight_kg": 9.2},
            {"date": "2024-08-01", "weight_kg": 10.8},
            {"date": "2024-11-01", "weight_kg": 11.9},
            {"date": "2025-02-01", "weight_kg": 12.8},
            {"date": "2025-05-01", "weight_kg": 13.5}
        ],
        "nutritionLogs": [
            {"meal": "Breakfast", "calories": 250, "protein_g": 8, "day": "Monday"},
            {"meal": "Lunch", "calories": 350, "protein_g": 12, "day": "Monday"},
            {"meal": "Snacks", "calories": 150, "protein_g": 4, "day": "Monday"},
            {"meal": "Dinner", "calories": 300, "protein_g": 10, "day": "Monday"},
            {"meal": "Breakfast", "calories": 260, "protein_g": 9, "day": "Tuesday"},
            {"meal": "Lunch", "calories": 340, "protein_g": 11, "day": "Tuesday"},
            {"meal": "Snacks", "calories": 140, "protein_g": 3, "day": "Tuesday"},
            {"meal": "Dinner", "calories": 310, "protein_g": 10, "day": "Tuesday"}
        ],
        "vaccinationHistory": [
            {"name": "BCG", "age": "Birth", "status": "Completed", "date": "2023-08-02"},
            {"name": "Hepatitis B (1st)", "age": "Birth", "status": "Completed", "date": "2023-08-02"},
            {"name": "OPV (Birth)", "age": "Birth", "status": "Completed", "date": "2023-08-02"},
            {"name": "DPT (1st)", "age": "6 Weeks", "status": "Completed", "date": "2023-09-14"},
            {"name": "OPV (1st)", "age": "6 Weeks", "status": "Completed", "date": "2023-09-14"},
            {"name": "DPT (2nd)", "age": "10 Weeks", "status": "Completed", "date": "2023-10-12"},
            {"name": "MMR (1st)", "age": "12 Months", "status": "Completed", "date": "2024-08-05"},
            {"name": "DPT Booster (1st)", "age": "15 Months", "status": "Pending", "date": "2024-11-05"},
            {"name": "MMR (2nd)", "age": "15 Months", "status": "Pending", "date": "2024-11-05"},
            {"name": "Typhoid Booster", "age": "2 Years", "status": "Upcoming", "date": "2025-08-01"}
        ]
    }
}

class FirebaseService:
    def __init__(self):
        self.mode = os.getenv("DATA_MODE", "mock").lower()
        self._db = None
        self._init_firebase()

    def _init_firebase(self):
        if self.mode == "mock":
            logger.info("ℹ️ FirebaseService initialized in MOCK mode.")
            return

        cred_path = os.getenv("FIREBASE_SERVICE_ACCOUNT", "serviceAccountKey.json")
        if os.path.exists(cred_path):
            try:
                import firebase_admin
                from firebase_admin import credentials, firestore
                cred = credentials.Certificate(cred_path)
                firebase_admin.initialize_app(cred)
                self._db = firestore.client()
                logger.info("✅ Firebase Admin SDK initialized successfully.")
            except Exception as e:
                logger.warning(f"⚠️ Failed to initialize Firebase Admin SDK: {e}. Falling back to mock mode.")
                self.mode = "mock"
        else:
            logger.info(f"ℹ️ Firebase service account file '{cred_path}' not found. Defaulting to mock mode.")
            self.mode = "mock"

    def get_user_child_records(self, user_id: str) -> Dict[str, Any]:
        """Fetch child health records from Firestore or mock store."""
        if self.mode == "mock" or not self._db:
            return MOCK_CHILD_RECORDS.get(user_id, MOCK_CHILD_RECORDS["sample_user_123"])

        try:
            doc_ref = self._db.collection("users").document(user_id)
            doc = doc_ref.get()
            if doc.exists:
                return doc.to_dict()
            return MOCK_CHILD_RECORDS["sample_user_123"]
        except Exception as e:
            logger.error(f"Error reading Firestore doc for user {user_id}: {e}")
            return MOCK_CHILD_RECORDS["sample_user_123"]

    def update_child_records(self, user_id: str, data: Dict[str, Any]) -> bool:
        """Update user record in Firestore."""
        if self.mode == "mock" or not self._db:
            if user_id not in MOCK_CHILD_RECORDS:
                MOCK_CHILD_RECORDS[user_id] = {}
            MOCK_CHILD_RECORDS[user_id].update(data)
            return True

        try:
            doc_ref = self._db.collection("users").document(user_id)
            doc_ref.set(data, merge=True)
            return True
        except Exception as e:
            logger.error(f"Error writing to Firestore for user {user_id}: {e}")
            return False

firebase_service_instance = FirebaseService()
