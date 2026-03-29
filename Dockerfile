FROM python:3.12-slim

WORKDIR /app

COPY mcp_server/requirements.txt ./mcp_requirements.txt
COPY adk_agent/requirements.txt ./adk_requirements.txt

RUN pip install -r mcp_requirements.txt
RUN pip install -r adk_requirements.txt
RUN pip install google-adk

COPY . .

ENV PYTHONPATH=/app
ENV GOOGLE_GENAI_USE_VERTEXAI=true
ENV GOOGLE_CLOUD_LOCATION=us-central1
ENV MCP_SERVER_URL=http://localhost:8081/mcp

EXPOSE 8080

CMD ["sh", "-c", "python mcp_server/server.py & sleep 3 && adk api_server --port 8080 --host 0.0.0.0"]
