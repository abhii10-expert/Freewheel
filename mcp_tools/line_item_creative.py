from pydantic import BaseModel, Field
from typing import Optional
from mcp.server.fastmcp import FastMCP
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import make_middleware_request

class LineItemCreativeAssociationPayload(BaseModel):
    creative_id: int = Field(...)
    line_item_id: int = Field(...)
    active: bool = Field(default=True)
    weight: Optional[int] = Field(default=None, ge=1, le=100)
    start_date: Optional[str] = None
    end_date: Optional[str] = None

def register_tools(mcp: FastMCP):
    @mcp.tool()
    async def associate_line_item_creative(payload: LineItemCreativeAssociationPayload) -> dict:
        """Tool 7: Establishes the final binding route between active creatives and delivery line items."""
        path = f"line_items/{payload.line_item_id}/creatives"
        return await make_middleware_request("POST", path, payload.model_dump(exclude_unset=True, mode="json"))
