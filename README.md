# Job Market Intelligence Agent

An AI-powered job market intelligence agent built with Google Agent Development Kit (ADK) and Gemini. It connects to live job listing data via a custom MCP server and delivers structured market insights through a conversational interface.

## What it does

Ask the agent natural language questions like:
- *"Which companies are hiring data engineers in Singapore?"*
- *"What skills are most in demand for ML engineers in Bangalore?"*
- *"What programming languages do companies look for in full stack engineers?"*

The agent fetches live job listings, analyzes them, and returns a structured insight report covering top companies, required skills, and hiring trends.

## Architecture
```
User → ADK Agent (Gemini 2.5 Flash) → MCP Client → Custom MCP Server → JSearch API
```

- **ADK** — Agent orchestration and LlmAgent framework
- **Gemini 2.5 Flash** — Language model for reasoning and response generation  
- **Custom MCP Server** — Built with FastMCP, wraps the JSearch API
- **JSearch API** — Live job listings data source (via RapidAPI)
- **Cloud Run** — Production deployment

## Live Endpoint
```
https://job-market-agent-414468974509.us-central1.run.app
```

### Create a session
```bash
curl -X POST "https://job-market-agent-414468974509.us-central1.run.app/apps/adk_agent/users/user/sessions" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### Query the agent
```bash
curl -X POST "https://job-market-agent-414468974509.us-central1.run.app/run" \
  -H "Content-Type: application/json" \
  -d '{
    "app_name": "adk_agent",
    "user_id": "user",
    "session_id": "YOUR_SESSION_ID",
    "new_message": {
      "role": "user",
      "parts": [{"text": "Which companies are hiring data engineers in Singapore?"}]
    }
  }'
```

## Setup

### Prerequisites
- Google Cloud project with Vertex AI and Cloud Run enabled
- JSearch API key from RapidAPI
- Python 3.12+

### Local development
```bash
# Clone the repo
git clone https://github.com/deep-priyo/job-market-agent.git
cd job-market-agent

# Create virtual environments
python3 -m venv .venv
python3 -m venv mcp_venv

# Install dependencies
source .venv/bin/activate
pip install -r adk_agent/requirements.txt

source mcp_venv/bin/activate
pip install -r mcp_server/requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env with your keys

# Terminal 1 - Start MCP server
source mcp_venv/bin/activate
python mcp_server/server.py

# Terminal 2 - Start ADK agent
source .venv/bin/activate
adk web --allow_origins="*"
```

### Environment variables

| Variable | Description |
|----------|-------------|
| `JSEARCH_API_KEY` | RapidAPI key for JSearch |
| `GOOGLE_CLOUD_PROJECT` | Your GCP project ID |
| `GOOGLE_GENAI_USE_VERTEXAI` | Set to `true` |
| `GOOGLE_CLOUD_LOCATION` | e.g. `us-central1` |
| `MCP_SERVER_URL` | MCP server URL e.g. `http://localhost:8081/mcp` |

## Deployment
```bash
gcloud run deploy job-market-agent \
  --source . \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 2Gi \
  --timeout 300
```

## Built for

Gen AI Academy APAC Edition — Project Submission
