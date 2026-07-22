from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from ..services.analytics_service import analytics_service_instance

router = APIRouter(prefix="/api/analytics", tags=["Analytics Dashboards"])

@router.get("/weight-trend/{user_id}")
async def get_weight_trend(user_id: str):
    """
    Returns base64 encoded Matplotlib line chart of child weight history.
    """
    try:
        b64_image = analytics_service_instance.generate_weight_trend_chart(user_id)
        return {"user_id": user_id, "chart_type": "weight_trend", "image_base64": b64_image}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/nutrition-breakdown/{user_id}")
async def get_nutrition_breakdown(user_id: str):
    """
    Returns base64 encoded Seaborn bar chart of aggregated calories & protein.
    """
    try:
        b64_image = analytics_service_instance.generate_nutrient_breakdown_chart(user_id)
        return {"user_id": user_id, "chart_type": "nutrition_breakdown", "image_base64": b64_image}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/vaccination-timeline/{user_id}")
async def get_vaccination_timeline(user_id: str):
    """
    Returns base64 encoded Matplotlib/Seaborn vaccination timeline.
    """
    try:
        b64_image = analytics_service_instance.generate_vaccination_timeline_chart(user_id)
        return {"user_id": user_id, "chart_type": "vaccination_timeline", "image_base64": b64_image}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
