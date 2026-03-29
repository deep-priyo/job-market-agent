import os
import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("job-market-server")

JSEARCH_API_KEY = os.getenv("JSEARCH_API_KEY")
JSEARCH_URL = "https://jsearch.p.rapidapi.com/search"

@mcp.tool()
async def search_jobs(query: str, location: str, num_pages: int = 2) -> dict:
    """
    Search for live job listings by role and location.
    Returns structured data including job titles, companies,
    required skills, and salary ranges.
    
    Args:
        query: Job role to search for e.g. 'data engineer', 'ML engineer'
        location: City or country e.g. 'Singapore', 'Bangalore India'
        num_pages: Number of result pages to fetch (default 2)
    """
    import traceback
    try:
        headers = {
            "X-RapidAPI-Key": JSEARCH_API_KEY,
            "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
        }
        params = {
            "query": f"{query} in {location}",
            "num_pages": str(num_pages),
            "date_posted": "month"
        }
        
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(JSEARCH_URL, headers=headers, params=params)
            print(f"JSearch status: {response.status_code}")
            data = response.json()
        
        jobs = []
        for job in data.get("data", []):
            jobs.append({
                "title": job.get("job_title"),
                "company": job.get("employer_name"),
                "location": job.get("job_city") or job.get("job_country"),
                "employment_type": job.get("job_employment_type"),
                "description_snippet": job.get("job_description", "")[:500],
                "min_salary": job.get("job_min_salary"),
                "max_salary": job.get("job_max_salary"),
                "required_skills": job.get("job_required_skills") or [],
                "posted_at": job.get("job_posted_at_datetime_utc"),
            })
        
        return {
            "query": query,
            "location": location,
            "total_results": len(jobs),
            "jobs": jobs
        }
    except Exception as e:
        traceback.print_exc()
        return {"error": str(e), "query": query, "location": location}

if __name__ == "__main__":
    import uvicorn
uvicorn.run(mcp.streamable_http_app(), host="0.0.0.0", port=8081)