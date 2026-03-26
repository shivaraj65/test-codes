from fastapi import FastAPI, Request, HTTPException
import logging
import uvicorn

app = FastAPI()

# Configure logging with more detailed format
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

logger.info("Starting FastAPI application initialization")

@app.get("/mock-mcp")
async def mock_mcp(request: Request):
    logger.info("Received request to /mock-mcp endpoint")
    try:
        return {"message": "test message from the mock-mcp to Agent"}  
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}", exc_info=True)
        return {"message": "Unexpected error at mock-mcp", "error": str(e)}

@app.get("/")
def main():
    return {"message": "Hello World"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
