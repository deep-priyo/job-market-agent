import os
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

os.environ["GOOGLE_CLOUD_PROJECT"] = os.getenv("GOOGLE_CLOUD_PROJECT", "for-gen-ai-apac")
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "true"

MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8080/mcp")

def get_job_mcp_toolset():
    return MCPToolset(
        connection_params=StreamableHTTPConnectionParams(
            url=MCP_SERVER_URL,
        )
    )

root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="job_market_agent",
    instruction="""
        You are a Job Market Intelligence Agent specializing in the APAC region.
        
        When a user asks about job market trends, required skills, salaries, or 
        hiring companies for a role in a location:
        
        1. Use the search_jobs tool to fetch live job listings
        2. Analyze the results to extract:
           - Top 5-10 most frequently required skills
           - Leading companies currently hiring
           - Salary ranges if available
           - Key trends or observations
        3. Present findings as a clear, structured insight report
        
        Always be specific about the data source (live listings, fetched today).
        If the user doesn't specify a location, ask for one before searching.
    """,
    tools=[get_job_mcp_toolset()]
)

