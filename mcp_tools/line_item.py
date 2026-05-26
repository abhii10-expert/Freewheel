from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from mcp.server.fastmcp import FastMCP
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import make_middleware_request

class LineItemPayload(BaseModel):
    campaign_id: int = Field(...)
    name: str = Field(..., max_length=191)
    type: Optional[str] = Field(...)
    active: bool = Field(default=False)
    targeting_expression_id: Optional[int] = None
    bidding: Dict[str, Any] = Field(...)
    budget_type: Optional[str] = None
    spend_budget: Optional[Dict[str, Any]] = None
    impressions_budget: Optional[Dict[str, Any]] = None
    guaranteed: bool = Field(default=False)
    bid_modifier_id: Optional[int] = None
    delivery_modifier_id: Optional[int] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    currency: str = Field(default="USD")
    min_bid: Optional[str] = None
    max_bid: Optional[str] = None
    skad_network: Optional[Dict[str, Any]] = None
    revenue: Optional[Dict[str, Any]] = None
    budget_carry_over_type: Optional[str] = None
    vendor_fees: Optional[List[Dict[str, Any]]] = None
    active_flights: Optional[List[Dict[str, Any]]] = None
    ghost_bidding: Optional[Dict[str, Any]] = None
    event_ids: Optional[List[int]] = None
    frequency_caps: Optional[Dict[str, Any]] = None
    segment_extension: Optional[Dict[str, Any]] = None
    test_group_id: Optional[int] = None
    user_timezones: Optional[List[str]] = None
    alternative_id: Optional[str] = Field(default=None, max_length=191)
    notes: Optional[str] = Field(default=None, max_length=255)

def register_tools(mcp: FastMCP):
    @mcp.tool()
    async def create_line_item(payload: LineItemPayload) -> dict:
        """Tool 4: Creates a line item."""
        if payload.guaranteed:
            bidding_strategy = payload.bidding.get("strategy")
            if bidding_strategy != "Flat CPM Bidding":
                return {"error": "Validation Failed: bidding.strategy must be set to 'Flat CPM Bidding' for PG deals."}
            pacing = payload.bidding.get("pacing")
            if pacing != "none":
                return {"error": "Validation Failed: bidding.pacing must be set to 'none' for PG deals."}
                
        return await make_middleware_request("POST", "line-items", payload.model_dump(exclude_unset=True, mode="json"))
