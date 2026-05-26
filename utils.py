import sys
import httpx

# Base URL pointing back to our Node.js middleware
MIDDLEWARE_URL = "http://localhost:3000/api"

async def make_middleware_request(method: str, endpoint: str, json_payload: dict = None) -> dict:
    """Helper to route MCP tool requests to the Node.js middleware for Firebase emulator simulation."""
    url = f"{MIDDLEWARE_URL}/{endpoint.lstrip('/')}"
    async with httpx.AsyncClient() as client:
        try:
            if method.upper() == "POST":
                response = await client.post(url, json=json_payload)
            elif method.upper() == "GET":
                response = await client.get(url)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
                
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as exc:
            print(f"Middleware Error: {exc}", file=sys.stderr)
            return {"error": "Middleware request failed", "details": str(exc)}
