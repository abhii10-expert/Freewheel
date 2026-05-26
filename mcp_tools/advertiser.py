from pydantic import BaseModel, Field, AnyHttpUrl
from typing import Optional, Dict, Any
from mcp.server.fastmcp import FastMCP
import sys
import os

# Ensure the parent directory is in the path so we can import utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import make_middleware_request

class AdvertiserPayload(BaseModel):
    name: str = Field(..., max_length=191, description="Alphanumeric name of the advertiser profile")
    category: str = Field(..., description="Primary IAB category code")
    domain: AnyHttpUrl = Field(..., description="Primary landing page domain of the brand")
    active: bool = Field(default=False, description="Serve eligibility flag")
    app_bundle: Optional[str] = None
    default_click_url: Optional[AnyHttpUrl] = None
    default_continent: Optional[str] = None
    default_creative_thumbnail_url: Optional[str] = None
    default_currency: str = Field(default="USD", description="Primary default billing currency")
    default_campaign_preset_id: Optional[int] = None
    default_line_item_preset_id: Optional[int] = None
    default_targeting_preset_id: Optional[int] = None
    is_comcast_segment_eligible: bool = Field(default=False)
    skad_network: Optional[Dict[str, Any]] = None
    alternative_id: Optional[str] = Field(default=None, max_length=191)
    notes: Optional[str] = Field(default=None, max_length=255)

def register_tools(mcp: FastMCP):
    @mcp.tool()
    async def create_advertiser(payload: AdvertiserPayload) -> dict:
        """Tool 1: Registers and sets up the foundational brand/advertiser profile inside the ad server."""
        return await make_middleware_request("POST", "advertisers", payload.model_dump(exclude_unset=True, mode="json"))
