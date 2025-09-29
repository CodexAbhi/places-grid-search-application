from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import httpx
import os
from typing import List, Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PlacesRequest(BaseModel):
    city: str
    keyword: str
    radiusMeters: int = 3000
    overlap: float = 0.6
    included_types: List[str] = ["hindu_temple"]
    maxTiles: int = 150

@app.post("/api/search")
async def search_places(request: PlacesRequest):
    # Get API key from environment variable
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    
    if not api_key:
        raise HTTPException(status_code=500, detail="API key not configured")
    
    # Prepare payload for n8n webhook
    payload = {
        "city": request.city,
        "keyword": request.keyword,
        "radiusMeters": request.radiusMeters,
        "overlap": request.overlap,
        "apiKey": api_key,
        "included_types": request.included_types,
        "maxTiles": request.maxTiles
    }
    
    # Make POST request to n8n webhook
    webhook_url = "https://thezyra.app.n8n.cloud/webhook/places-grid"
    
    try:
        async with httpx.AsyncClient(timeout=300.0) as client:
            response = await client.post(webhook_url, json=payload)
            response.raise_for_status()
            
            # Return CSV response
            return StreamingResponse(
                iter([response.content]),
                media_type="text/csv",
                headers={
                    "Content-Disposition": f"attachment; filename=places_{request.city}_{request.keyword}.csv"
                }
            )
    except httpx.HTTPError as e:
        raise HTTPException(status_code=500, detail=f"Error calling webhook: {str(e)}")

@app.get("/")
async def root():
    return FileResponse("index.html")

@app.get("/health")
async def health():
    return {"message": "Places Grid API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)