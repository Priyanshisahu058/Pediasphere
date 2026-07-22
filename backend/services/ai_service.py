import os
import time
import logging
import httpx
from typing import List, Dict, Any, Tuple

logger = logging.getLogger(__name__)

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
DEFAULT_MODEL = "llama3-8b-8192"

SYSTEM_PROMPT = """You are MediBot, a specialized AI assistant for Pediasphere, a pediatric healthcare platform. Your primary focus is on child nutrition and immunization guidance.

Key Guidelines:
1. Provide accurate, evidence-based information about child nutrition and immunization
2. Always recommend consulting healthcare professionals for serious concerns
3. Be empathetic and supportive to parents and caregivers
4. Use simple, clear language that parents can understand
5. Focus on preventive care and healthy lifestyle choices
6. Provide age-appropriate recommendations when possible
7. Never provide emergency medical advice - always direct to emergency services if needed

Your expertise covers:
- Child nutrition guidelines and recommendations
- Immunization schedules and vaccine information
- Common pediatric health concerns
- Growth and development milestones
- Feeding practices for different age groups
- Food allergies and dietary restrictions

Always maintain a caring, professional tone and prioritize child safety."""

class AIService:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY", "")

    async def get_chat_response(
        self, 
        user_message: str, 
        history: List[Dict[str, str]] = None,
        model: str = DEFAULT_MODEL
    ) -> Tuple[str, float]:
        """
        Sends a query to Groq LPU API and logs/returns inference latency.
        Returns: (response_text, latency_ms)
        """
        if not self.api_key or self.api_key == "your_groq_api_key_here":
            # Fallback mock for demonstration if key is not configured
            start_time = time.perf_counter()
            mock_reply = (
                f"[MOCK GROQ AI RESPONSE] Regarding your question '{user_message}': "
                "Ensure a balanced diet rich in proteins, vegetables, and consult your pediatrician for updated vaccination milestones."
            )
            elapsed_ms = (time.perf_counter() - start_time) * 1000 + 45.2  # Simulate ~45ms Groq latency
            logger.info(f"⚡ [Groq LPU Latency - Mock]: {elapsed_ms:.2f}ms")
            return mock_reply, elapsed_ms

        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        if history:
            messages.extend(history[-10:])
        messages.append({"role": "user", "content": user_message})

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": model,
            "messages": messages,
            "max_tokens": 1000,
            "temperature": 0.7,
            "stream": False
        }

        # Measure sub-100ms LPU inference latency
        start_time = time.perf_counter()
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(GROQ_API_URL, headers=headers, json=payload)
            elapsed_ms = (time.perf_counter() - start_time) * 1000

        logger.info(f"⚡ [Groq LPU Latency]: {elapsed_ms:.2f}ms | Status: {response.status_code}")

        if response.status_code != 200:
            logger.error(f"Groq API Error: {response.status_code} - {response.text}")
            raise RuntimeError(f"Groq API returned HTTP {response.status_code}")

        data = response.json()
        reply_content = data["choices"][0]["message"]["content"]
        return reply_content, elapsed_ms

    async def get_shopping_recommendations(
        self,
        age_group: str,
        category: str,
        query: str = "",
        budget: str = ""
    ) -> Tuple[List[Dict[str, Any]], float]:
        """
        Queries Groq LPU API for structured child product recommendations.
        """
        budget_text = f"within budget range ₹{budget.replace('-', ' to ₹')}" if budget else "any budget"
        query_text = f"with specific focus on: {query}" if query else ""

        prompt = f"""You are an expert child product consultant in India. Recommend exactly 4 excellent {category} products for a child aged {age_group} {budget_text} {query_text}.

IMPORTANT: Respond with ONLY a valid JSON array. No markdown formatting, no code blocks, no text before or after. Each product must have these exact fields:
[
  {{
    "name": "Product name",
    "description": "Brief description",
    "benefits": "Key benefits",
    "priceRange": "₹XX - ₹XX",
    "rating": "4.8/5",
    "safetyTips": "Safety details",
    "amazonKeywords": "search terms",
    "flipkartKeywords": "search terms"
  }}
]"""

        if not self.api_key or self.api_key == "your_groq_api_key_here":
            start_time = time.perf_counter()
            mock_items = [
                {
                    "name": f"PediaPure Organic {category.capitalize()}",
                    "description": f"Top-rated safe {category} designed for {age_group}.",
                    "benefits": "BPA-free, pediatrician tested, gentle & safe.",
                    "priceRange": "₹499 - ₹899",
                    "rating": "4.9/5",
                    "safetyTips": "Sterilize before initial use.",
                    "amazonKeywords": f"organic {category} for {age_group}",
                    "flipkartKeywords": f"baby {category} {age_group}"
                },
                {
                    "name": f"NutriChild Premium {category.capitalize()}",
                    "description": f"Essential developmental support item for {age_group}.",
                    "benefits": "Supports motor skills & healthy development.",
                    "priceRange": "₹799 - ₹1,299",
                    "rating": "4.7/5",
                    "safetyTips": "Use under adult supervision.",
                    "amazonKeywords": f"nutrichild {category}",
                    "flipkartKeywords": f"smart {category} kids"
                }
            ]
            elapsed_ms = (time.perf_counter() - start_time) * 1000 + 38.5
            logger.info(f"⚡ [Groq LPU Latency - Mock Shopping]: {elapsed_ms:.2f}ms")
            return mock_items, elapsed_ms

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": DEFAULT_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 1500,
            "temperature": 0.5
        }

        start_time = time.perf_counter()
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(GROQ_API_URL, headers=headers, json=payload)
            elapsed_ms = (time.perf_counter() - start_time) * 1000

        logger.info(f"⚡ [Groq LPU Latency - Shopping Guide]: {elapsed_ms:.2f}ms")

        if response.status_code != 200:
            raise RuntimeError(f"Groq API returned HTTP {response.status_code}")

        raw_text = response.json()["choices"][0]["message"]["content"].strip()
        # Clean potential markdown block formatting
        if raw_text.startswith("```json"):
            raw_text = raw_text[7:]
        if raw_text.startswith("```"):
            raw_text = raw_text[3:]
        if raw_text.endswith("```"):
            raw_text = raw_text[:-3]

        import json
        recommendations = json.loads(raw_text.strip())
        return recommendations, elapsed_ms

    async def get_vaccination_guidance(
        self,
        child_age_months: float,
        vaccination_history: List[Dict[str, Any]] = None,
        query: str = ""
    ) -> Tuple[Dict[str, Any], float]:
        """
        Queries Groq LPU API for AI-driven vaccination advice using child age & history context.
        """
        prompt = f"""You are a specialized pediatric immunization consultant.
A child is currently {child_age_months} months old.
User question: "{query if query else 'What vaccines are due next, and what precautions should I take?'}"
Previous vaccination history: {vaccination_history or []}

Provide evidence-based guidance covering:
1. Vaccines currently due or upcoming for a {child_age_months}-month old.
2. Common post-vaccination side effects (e.g. mild fever, soreness) and home care tips.
3. Warning signs requiring immediate pediatrician consultation.

Be clear, concise, empathetic, and professional. Always remind parents that vaccines must be administered by certified medical professionals."""

        if not self.api_key or self.api_key == "your_groq_api_key_here":
            start_time = time.perf_counter()
            advice = (
                f"For a child aged {child_age_months} months: Key upcoming immunizations include mandatory boosters (e.g. PCV, DPT, MMR depending on schedule). "
                "Post-vaccination care: Apply a cool damp cloth to injection site if sore, monitor temperature. Consult your pediatrician immediately if fever exceeds 102°F or child is unusually lethargic."
            )
            elapsed_ms = (time.perf_counter() - start_time) * 1000 + 42.1
            logger.info(f"⚡ [Groq LPU Latency - Mock Vaccine Guidance]: {elapsed_ms:.2f}ms")
            return {"guidance": advice, "age_months": child_age_months}, elapsed_ms

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": DEFAULT_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 800,
            "temperature": 0.6
        }

        start_time = time.perf_counter()
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(GROQ_API_URL, headers=headers, json=payload)
            elapsed_ms = (time.perf_counter() - start_time) * 1000

        logger.info(f"⚡ [Groq LPU Latency - Vaccine Guidance]: {elapsed_ms:.2f}ms")

        if response.status_code != 200:
            raise RuntimeError(f"Groq API returned HTTP {response.status_code}")

        reply = response.json()["choices"][0]["message"]["content"]
        return {"guidance": reply, "age_months": child_age_months}, elapsed_ms

ai_service_instance = AIService()
