from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from scrapers.google_search import fetch_opportunities
from schemas import SearchResponse

app = FastAPI(title="Maj-EduFetch API")

# Allow Frontend Requests (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Production mein exact frontend domain daalein
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Welcome to Maj-EduFetch Backend API!"}

@app.get("/api/search", response_model=SearchResponse)
def search_opportunities(q: str = Query(..., description="Search query for opportunities")):
    results = fetch_opportunities(q)
    return {
        "query": q,
        "count": len(results),
        "data": results
    }