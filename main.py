import sys
import httpx
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP Server utilizing stdio transport by default
mcp = FastMCP("Pacepal-Beeswax-Bridge")

# Import utility for requests used in the resource
from utils import make_middleware_request

# Import tool registers
from mcp_tools import advertiser
from mcp_tools import campaign
from mcp_tools import targeting_expression
from mcp_tools import line_item
from mcp_tools import creative_asset
from mcp_tools import creative_layout
from mcp_tools import line_item_creative

# Register tools
advertiser.register_tools(mcp)
campaign.register_tools(mcp)
targeting_expression.register_tools(mcp)
line_item.register_tools(mcp)
creative_asset.register_tools(mcp)
creative_layout.register_tools(mcp)
line_item_creative.register_tools(mcp)

# --- Resources ---
@mcp.resource("beeswax://creatives/{creative_id}/transcode-status")
async def get_transcode_status(creative_id: int) -> str:
    """Exposes a read-only resource to track creative transcoding and approval status."""
    data = await make_middleware_request("GET", f"creatives/{creative_id}/status")
    if "error" in data:
        return f"Unable to fetch status for Creative ID {creative_id}: {data['details']}"
        
    return (
        f"Creative ID: {creative_id}\n"
        f"Transcoding State: {data.get('transcode_status', 'UNKNOWN')}\n"
        f"Approval State: {data.get('approval_status', 'UNKNOWN')}\n"
        f"Security Flags: {data.get('security_flag', 'UNKNOWN')}"
    )

if __name__ == "__main__":
    mcp.run(transport="stdio")
