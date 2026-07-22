from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict
from ..services.ai_service import ai_service_instance

router = APIRouter(prefix="/api/chat", tags=["Groq AI"])

class ChatRequest(BaseModel):
    message: str
    history: Optional[List[Dict[str, str]]] = []
    user_id: Optional[str] = "anonymous"

class ChatResponse(BaseModel):
    reply: str
    latency_ms: float
    model: str = "llama3-8b-8192"

@router.post("", response_model=ChatResponse)
async def chat_with_groq(payload: ChatRequest):
    """
    Sub-100ms decoupled Groq LPU inference endpoint for child nutrition & vaccination.
    """
    try:
        reply, latency_ms = await ai_service_instance.get_chat_response(
            user_message=payload.message,
            history=payload.history
        )
        return ChatResponse(reply=reply, latency_ms=latency_ms)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class ShoppingRequest(BaseModel):
    age_group: str
    category: str
    query: Optional[str] = ""
    budget: Optional[str] = ""

@router.post("/shopping-guide")
async def get_shopping_recommendations(payload: ShoppingRequest):
    """
    Decoupled Groq AI shopping recommendations endpoint.
    """
    try:
        recommendations, latency_ms = await ai_service_instance.get_shopping_recommendations(
            age_group=payload.age_group,
            category=payload.category,
            query=payload.query,
            budget=payload.budget
        )
        return {"status": "success", "recommendations": recommendations, "latency_ms": latency_ms}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class VaccineGuidanceRequest(BaseModel):
    child_age_months: float
    vaccination_history: Optional[List[Dict[str, str]]] = []
    query: Optional[str] = ""

@router.post("/vaccination-guidance")
async def get_vaccination_guidance(payload: VaccineGuidanceRequest):
    """
    Groq AI vaccination guidance endpoint using child age & history context.
    """
    try:
        data, latency_ms = await ai_service_instance.get_vaccination_guidance(
            child_age_months=payload.child_age_months,
            vaccination_history=payload.vaccination_history,
            query=payload.query
        )
        return {"status": "success", "data": data, "latency_ms": latency_ms}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

