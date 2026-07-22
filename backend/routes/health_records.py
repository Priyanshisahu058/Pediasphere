from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from ..services.firebase_service import firebase_service_instance

router = APIRouter(prefix="/api/health-records", tags=["Firebase Health Records"])

@router.get("/{user_id}")
async def get_health_records(user_id: str) -> Dict[str, Any]:
    """
    Decoupled Firebase route to fetch child health records.
    """
    try:
        records = firebase_service_instance.get_user_child_records(user_id)
        return {"status": "success", "user_id": user_id, "data": records}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/{user_id}")
async def update_health_records(user_id: str, payload: Dict[str, Any]):
    """
    Decoupled Firebase route to update child health records.
    """
    try:
        success = firebase_service_instance.update_child_records(user_id, payload)
        if success:
            return {"status": "success", "message": "Records updated successfully"}
        raise HTTPException(status_code=400, detail="Failed to update records")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
