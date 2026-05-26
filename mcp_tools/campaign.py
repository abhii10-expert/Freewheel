from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from mcp.server.fastmcp import FastMCP
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import make_middleware_request

class CampaignPayload(BaseModel):
    name: str = Field(..., min_length=3, max_length=191)
    advertiser_id: int = Field(...)
    active: bool = Field(default=False)
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    currency: str = Field(default="USD")
    budget_type: Optional[str] = None
    spend_budget: Optional[Dict[str, Any]] = None
    impressions_budget: Optional[Dict[str, Any]] = None
    notes: Optional[str] = Field(default=None, max_length=255)
    alternative_id: Optional[str] = Field(default=None, max_length=191)
    bid_modifier_id: Optional[int] = None
    delivery_modifier_id: Optional[int] = None
    min_bid: Optional[str] = None
    max_bid: Optional[str] = None
    continents: Optional[List[str]] = None
    default_line_item_preset_id: Optional[int] = None
    default_targeting_preset_id: Optional[int] = None
    skad_network: Optional[Dict[str, Any]] = None
    revenue: Optional[Dict[str, Any]] = None
    vendor_fees: Optional[List[Dict[str, Any]]] = None
    ghost_bidding: Optional[Dict[str, Any]] = None
    event_ids: Optional[List[int]] = None
    frequency_caps: Optional[Dict[str, Any]] = None
    segment_extension: Optional[Dict[str, Any]] = None
    experiment: Optional[Dict[str, Any]] = None
    invoice_id: Optional[str] = Field(default=None, max_length=191)
    last_active: Optional[str] = None

def register_tools(mcp: FastMCP):
    @mcp.tool()
    async def create_campaign(payload: CampaignPayload) -> dict:
        """Tool 2: Creates campaign shell."""
        return await make_middleware_request("POST", "campaigns", payload.model_dump(exclude_unset=True, mode="json"))
