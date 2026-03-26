from fastapi import FastAPI
import urllib.request
from dotenv import load_dotenv
import os
import uvicorn

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

# Dev mode flag - set to True for local development
DEV_MODE = True

MOCK_MCP_URL = os.getenv("MOCK_MCP_URL")
print(MOCK_MCP_URL)

@app.get("/hello-agent")
def hello_without_auth():
    req = urllib.request.Request(MOCK_MCP_URL+"/mock-mcp")
    try:
        response = urllib.request.urlopen(req)
        service_response = {"status": "success", "data": response.read().decode()}
    except Exception as e:
        service_response = {"status": "error at mock-agent", "message": str(e), source: "agent"}
    
    return {
        "data": service_response
    }

@app.get("/")
def main():
    return {"message": "Hello World"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)