from pydantic import BaseModel, Field
from typing import Optional
from mcp.server.fastmcp import FastMCP
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import make_middleware_request

class CreativeAssetPayload(BaseModel):
    name: str = Field(...)
    size_in_bytes: int = Field(..., ge=-2147483648, le=2147483647)
    account_id: int = Field(...)
    advertiser_id: Optional[int] = Field(...)
    video_encoding_profile_id: Optional[int] = None
    video_encoding_profile: str = Field(default="default")
    active: bool = Field(default=False)
    notes: Optional[str] = Field(default=None, max_length=255)

def register_tools(mcp: FastMCP):
    @mcp.tool()
    async def register_creative_asset(payload: CreativeAssetPayload) -> dict:
        """Tool 5: Initializes the creative file asset register."""
        return await make_middleware_request("POST", "creative-assets", payload.model_dump(exclude_unset=True, mode="json"))
