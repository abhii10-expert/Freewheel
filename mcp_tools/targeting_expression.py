from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from mcp.server.fastmcp import FastMCP
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import make_middleware_request

class TargetingExpressionPayload(BaseModel):
    modules: Dict[str, Any] = Field(...)
    guaranteed: bool = Field(...)
    name: Optional[str] = None
    active: bool = Field(default=False)
    account_id: int = Field(...)
    alternative_id: Optional[str] = Field(default=None, max_length=191)
    notes: Optional[str] = Field(default=None, max_length=255)

def register_tools(mcp: FastMCP):
    @mcp.tool()
    async def create_targeting_expression(payload: TargetingExpressionPayload) -> dict:
        """Tool 3: Registers targeting expressions."""
        if payload.guaranteed:
            try:
                deal_id = payload.modules["app_site"]["all"]["deal_id"]["any"][0]["value"]
                if not deal_id.startswith("stv/"):
                    return {"error": "Validation Failed: FreeWheel PG deals must use 'stv/' prefix in deal_id."}
                comparator = payload.modules["app_site"]["all"]["deal_id"]["any"][0].get("comparator")
                if comparator != "equals":
                    return {"error": "Validation Failed: Comparator must be 'equals' for PG deals."}
            except (KeyError, TypeError, IndexError):
                return {"error": "Validation Failed: modules.app_site.all.deal_id.any.value is required and must be properly structured for guaranteed targeting expressions."}

        return await make_middleware_request("POST", "targeting-expressions", payload.model_dump(exclude_unset=True, mode="json"))
