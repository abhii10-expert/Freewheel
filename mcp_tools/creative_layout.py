from pydantic import BaseModel, Field, AnyHttpUrl
from typing import Optional, List, Dict, Any
from mcp.server.fastmcp import FastMCP
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import make_middleware_request

class CreativePayload(BaseModel):
    name: str = Field(..., max_length=250)
    template_id: int = Field(...)
    account_id: int = Field(...)
    active: bool = Field(default=True)
    advertiser_id: Optional[int] = None
    alternative_id: Optional[str] = Field(default=None, max_length=191)
    type: Optional[int] = Field(default=None, ge=-128, le=127)
    status_id: Optional[int] = Field(default=None, ge=-128, le=127)
    width: Optional[int] = None
    height: Optional[int] = None
    sizeless: int = Field(default=0, ge=-128, le=127)
    click_url: Optional[AnyHttpUrl] = None
    content_tag: Optional[str] = None
    attributes: Optional[Dict[str, Any]] = None
    approvals: str = Field(default="")
    assets: str = Field(default="")
    addons: str = Field(default="")
    content: str = Field(default="{}")
    pixels: str = Field(default="")
    scripts: str = Field(default="")
    click_trackers: str = Field(default="")
    events: str = Field(default="")
    progress_events: str = Field(default="")
    content_munge: Optional[str] = None
    frequency_cap: str = Field(default="")
    primary_asset: Optional[int] = None
    secondary_asset: Optional[int] = None
    native_offer: Optional[int] = None
    thumbnail_url: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    secure: Optional[int] = Field(default=1, ge=-128, le=127)
    rule_id: Optional[int] = None
    rule_key: Optional[str] = None
    vendor_fees: Optional[List[Dict[str, Any]]] = None
    notes: Optional[str] = Field(default=None, max_length=255)
    strict_validation: bool = Field(default=True)
    preview_token: Optional[str] = None
    pushed_to_server: Optional[str] = None
    content_update_date: Optional[str] = None

def register_tools(mcp: FastMCP):
    @mcp.tool()
    async def create_creative_layout(payload: CreativePayload) -> dict:
        """Tool 6: Combines transcoded assets and template variables into a deliverable creative unit."""
        return await make_middleware_request("POST", "creatives", payload.model_dump(exclude_unset=True, mode="json"))
