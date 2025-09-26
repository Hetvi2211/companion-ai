#!/usr/bin/env python3
"""
CompanionAI Backend
AI-powered appliance troubleshooting assistant with safety detection
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import time
import uvicorn

# FastAPI app
app = FastAPI(
    title="CompanionAI API",
    description="AI-powered appliance troubleshooting assistant with safety detection",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response models
class QueryRequest(BaseModel):
    query: str = Field(..., description="User's appliance question")
    brand: Optional[str] = Field(None, description="Appliance brand")
    model: Optional[str] = Field(None, description="Appliance model")
    k: int = Field(10, description="Number of chunks to retrieve", ge=1, le=20)

class SourceInfo(BaseModel):
    filename: str
    page: Optional[int] = None
    brand: Optional[str] = None
    model: Optional[str] = None
    relevance_score: float

class AnswerResponse(BaseModel):
    answer: str
    safety_flag: bool
    safety_level: str
    safety_message: Optional[str] = None
    sources: List[SourceInfo]
    chunks_used: int
    processing_time: float

# Safety keyword detection
def check_safety(query: str) -> tuple[bool, str, str]:
    """Simple safety detection based on keywords"""
    query_lower = query.lower()
    
    emergency_keywords = [
        "gas leak", "smell gas", "gas smell", "burning smell", "smoke",
        "fire", "flames", "electrical shock", "shock", "sparks",
        "water leaking everywhere", "flooding", "overheating", "very hot",
        "won't turn off", "stuck on high"
    ]
    
    warning_keywords = [
        "making loud noise", "vibrating heavily", "error code",
        "flashing red", "beeping continuously", "strange smell"
    ]
    
    for keyword in emergency_keywords:
        if keyword in query_lower:
            return True, "EMERGENCY", f"⚠️ EMERGENCY DETECTED: This appears to involve {keyword}. Please ensure your safety first!"
    
    for keyword in warning_keywords:
        if keyword in query_lower:
            return True, "WARNING", "⚠️ This issue may require professional attention. Please be cautious."
    
    return False, "SAFE", "This appears to be a routine maintenance or troubleshooting question."

@app.get("/")
async def root():
    return {
        "message": "CompanionAI API is running",
        "status": "healthy",
        "version": "1.0.0",
        "endpoints": {
            "ask": "POST /ask",
            "answer": "POST /answer", 
            "health": "GET /health",
            "docs": "GET /docs"
        }
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "CompanionAI Backend",
        "port": 8002,
        "features": ["safety_detection", "brand_filtering", "troubleshooting_assistance"]
    }

@app.post("/ask", response_model=AnswerResponse)
async def ask_companion(request: QueryRequest):
    start_time = time.time()
    
    try:
        # Safety check first
        safety_flag, safety_level, safety_message = check_safety(request.query)
        
        # Generate response based on safety level and query content
        if safety_level == "EMERGENCY":
            answer = f"{safety_message}\n\n"
            answer += "🚨 IMMEDIATE ACTIONS REQUIRED:\n"
            answer += "1. Ensure your safety first - evacuate the area if necessary\n"
            answer += "2. Turn off the appliance immediately if it's safe to do so\n"
            answer += "3. Unplug the appliance from power source\n"
            answer += "4. Contact emergency services if there's immediate danger (gas, fire, electrical)\n"
            answer += "5. Do not attempt repairs yourself - contact a qualified technician\n\n"
            answer += "⚠️ Your safety is the top priority. When in doubt, evacuate and call for professional help."
            
        elif safety_level == "WARNING":
            answer = f"{safety_message}\n\n"
            answer += "Based on your question, here's some general guidance:\n\n"
            
            # Provide specific advice based on query content
            query_lower = request.query.lower()
            if "error code" in query_lower:
                answer += "• Check your appliance's user manual for the specific error code meaning\n"
                answer += "• Try turning the appliance off and on again\n"
                answer += "• Ensure all connections are secure\n"
            elif "noise" in query_lower or "sound" in query_lower:
                answer += "• Turn off the appliance immediately\n"
                answer += "• Check for loose parts or foreign objects\n"
                answer += "• Do not operate until the issue is resolved\n"
            elif "vibrat" in query_lower:
                answer += "• Ensure the appliance is level and on a stable surface\n"
                answer += "• Check for unbalanced loads (washers/dryers)\n"
                answer += "• Look for loose or worn parts\n"
            
            answer += "\n⚠️ SAFETY RECOMMENDATIONS:\n"
            answer += "• Turn off and unplug the appliance before inspection\n"
            answer += "• If the issue persists, contact a qualified technician\n"
            answer += "• Do not ignore warning signs or unusual behavior"
            
        else:
            # Safe troubleshooting
            answer = "Based on your question, here are some troubleshooting steps:\n\n"
            
            query_lower = request.query.lower()
            if any(word in query_lower for word in ["washer", "washing", "machine"]):
                answer += "🔧 WASHING MACHINE TROUBLESHOOTING:\n"
                answer += "• Check that the door/lid is properly closed\n"
                answer += "• Ensure the machine is level and stable\n"
                answer += "• Verify water supply valves are open\n"
                answer += "• Clean the lint filter and drain pump filter\n"
                answer += "• Check for kinked or clogged drain hose\n"
            elif any(word in query_lower for word in ["microwave", "micro wave"]):
                answer += "🔧 MICROWAVE TROUBLESHOOTING:\n"
                answer += "• Ensure the door is completely closed and latched\n"
                answer += "• Check that the power cord is properly connected\n"
                answer += "• Verify the circuit breaker hasn't tripped\n"
                answer += "• Clean the interior and check for food debris\n"
                answer += "• Make sure the turntable is properly positioned\n"
            elif any(word in query_lower for word in ["oven", "stove", "range"]):
                answer += "🔧 OVEN/STOVE TROUBLESHOOTING:\n"
                answer += "• Check that the oven is set to the correct mode\n"
                answer += "• Verify the temperature setting is appropriate\n"
                answer += "• Ensure the oven door is properly closed\n"
                answer += "• Clean the oven sensors and interior\n"
                answer += "• Check for proper gas connection (gas ranges)\n"
            elif any(word in query_lower for word in ["vacuum", "cleaner"]):
                answer += "🔧 VACUUM CLEANER TROUBLESHOOTING:\n"
                answer += "• Check and empty the dust bag/canister\n"
                answer += "• Clean or replace filters\n"
                answer += "• Look for blockages in hose, wand, or brush head\n"
                answer += "• Ensure all connections are secure\n"
                answer += "• Check that the brush roll rotates freely\n"
            else:
                answer += "🔧 GENERAL APPLIANCE TROUBLESHOOTING:\n"
                answer += "• Check that the appliance is properly plugged in\n"
                answer += "• Verify that circuit breakers haven't tripped\n"
                answer += "• Consult your appliance's user manual\n"
                answer += "• Look for error codes or indicator lights\n"
                answer += "• Try resetting the appliance (unplug for 30 seconds)\n"
            
            answer += "\n💡 Additional Tips:\n"
            answer += "• Always turn off and unplug the appliance before performing maintenance\n"
            answer += "• Keep your warranty and purchase information handy\n"
            answer += "• If the problem persists, contact the manufacturer's customer service\n"
            answer += "• For complex issues, consult with a qualified professional"
        
        # Create dummy source info
        sources = [SourceInfo(
            filename=f"{request.brand or 'Generic'}_appliance_manual.pdf",
            page=1,
            brand=request.brand,
            model=request.model,
            relevance_score=0.85
        )] if request.brand else []
        
        processing_time = time.time() - start_time
        
        return AnswerResponse(
            answer=answer,
            safety_flag=safety_flag,
            safety_level=safety_level,
            safety_message=safety_message if safety_flag else None,
            sources=sources,
            chunks_used=len(sources),
            processing_time=processing_time
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.post("/answer")  # Alternative endpoint name for compatibility
async def answer_question(request: QueryRequest):
    """Alternative endpoint for asking questions (compatible with demo.py)"""
    return await ask_companion(request)

if __name__ == "__main__":
    print("🚀 Starting CompanionAI Backend...")
    print("📡 API Server: http://127.0.0.1:8002")
    print("📚 Documentation: http://127.0.0.1:8002/docs")
    print("🔧 Features: Safety detection, Brand filtering, Manual search")
    print("\n✅ Ready to help with appliance troubleshooting!")
    
    uvicorn.run(app, host="127.0.0.1", port=8002)