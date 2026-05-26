import sys
import os
import json
import asyncio
from pydantic import ValidationError

# Ensure parent directory is in the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import schemas and functions
from mcp_tools.advertiser import AdvertiserPayload
from mcp_tools.campaign import CampaignPayload
from mcp_tools.targeting_expression import TargetingExpressionPayload
from mcp_tools.line_item import LineItemPayload
from mcp_tools.creative_asset import CreativeAssetPayload
from mcp_tools.creative_layout import CreativePayload
from mcp_tools.line_item_creative import LineItemCreativeAssociationPayload

# Colors for terminal styling
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Define mock test cases
TEST_CASES = {
    "advertiser": {
        "happy": {
            "name": "Acme Corp",
            "category": "IAB1",
            "domain": "https://www.acmecorp.com",
            "default_currency": "USD",
            "active": True
        },
        "wrong": {
            "name": "A" * 200, # Too long (max 191)
            "category": "IAB1",
            "domain": "invalid-url-format", # Not a valid URI
            "default_currency": "USD"
        },
        "model": AdvertiserPayload
    },
    "campaign": {
        "happy": {
            "name": "Acme Summer Campaign",
            "advertiser_id": 12345,
            "campaign_type": "standard",
            "budget_type": "currency",
            "budget_amount": 10000.00,
            "start_date": "2026-06-01T00:00:00Z",
            "end_date": "2026-08-31T23:59:59Z",
            "active": True
        },
        "wrong": {
            "name": "", # Empty string
            "advertiser_id": "not-an-int", # Wrong type
            "campaign_type": "standard",
            "budget_amount": -100.00 # Negative budget
        },
        "model": CampaignPayload
    },
    "targeting_expression": {
        "happy": {
            "name": "US_Mobile_iOS_Targeting",
            "account_id": 123,
            "guaranteed": False,
            "modules": {
                "geo": {
                    "country": ["US"]
                }
            },
            "active": True
        },
        "wrong": {
            "name": "US_Targeting",
            "account_id": "not-an-int",
            "guaranteed": "not-a-bool",
            "modules": "should-be-dict",
            "active": "not-a-bool"
        },
        "model": TargetingExpressionPayload
    },
    "line_item": {
        "happy": {
            "name": "Acme US iOS Video Line Item",
            "campaign_id": 67890,
            "type": "video",
            "bidding": {
                "strategy": "Flat CPM Bidding",
                "pacing": "none",
                "values": [5.50]
            },
            "targeting_expression_id": 11223,
            "active": True
        },
        "wrong": {
            "name": "Acme Line Item",
            "campaign_id": 67890,
            "type": 1234, # Should be string
            "bidding": "should-be-dict"
        },
        "model": LineItemPayload
    },
    "creative_asset": {
        "happy": {
            "name": "acme_promo_video.mp4",
            "size_in_bytes": 1048576,
            "account_id": 123,
            "advertiser_id": 12345,
            "active": True
        },
        "wrong": {
            "name": "", # Missing name
            "size_in_bytes": "not-an-int",
            "account_id": "not-an-int",
            "advertiser_id": "invalid"
        },
        "model": CreativeAssetPayload
    },
    "creative": {
        "happy": {
            "name": "Acme Summer Video Creative",
            "template_id": 1,
            "account_id": 123,
            "advertiser_id": 12345,
            "creative_asset_id": 998877,
            "width": 1920,
            "height": 1080,
            "active": True
        },
        "wrong": {
            "name": "Acme Creative",
            "template_id": "not-an-int",
            "account_id": "not-an-int",
            "width": "not-an-int"
        },
        "model": CreativePayload
    },
    "line_item_creative": {
        "happy": {
            "line_item_id": 55443,
            "creative_id": 998877,
            "active": True
        },
        "wrong": {
            "line_item_id": "not-an-int",
            "creative_id": 998877,
            "active": True
        },
        "model": LineItemCreativeAssociationPayload
    }
}

def run_validation_test(name: str, payload_data: dict, is_happy: bool):
    case_type = "HAPPY PATH" if is_happy else "WRONG PATH"
    case_color = GREEN if is_happy else RED
    
    print(f"\n{BOLD}{CYAN}=== Testing {name.upper()} ({case_type}) ==={RESET}")
    print(f"{BOLD}Input Data:{RESET}\n{json.dumps(payload_data, indent=2)}")
    
    model_cls = TEST_CASES[name]["model"]
    try:
        instance = model_cls(**payload_data)
        print(f"{GREEN}✔ VALIDATION PASSED!{RESET}")
        print(f"{BOLD}Parsed Output Model:{RESET}")
        print(json.dumps(instance.model_dump(mode="json"), indent=2))
        
        if not is_happy:
            print(f"{YELLOW}⚠ Warning: Expected this validation to fail, but it passed!{RESET}")
            return False
        return True
    except ValidationError as e:
        if is_happy:
            print(f"{RED}✘ VALIDATION FAILED UNEXPECTEDLY!{RESET}")
            print(f"{RED}Errors:{RESET}\n{e}")
            return False
        else:
            print(f"{GREEN}✔ VALIDATION FAILED AS EXPECTED!{RESET}")
            print(f"{YELLOW}Caught expected validation errors:{RESET}")
            for err in e.errors():
                loc = " -> ".join(str(l) for l in err["loc"])
                print(f"  - {BOLD}{loc}{RESET}: {err['msg']} (type={err['type']})")
            return True

def show_usage():
    print(f"\n{BOLD}{CYAN}Freewheel / Beeswax MCP Server Local Test Suite{RESET}")
    print("--------------------------------------------------")
    print("This utility runs strict Pydantic model validations against your Refactored Tools.")
    print("\n" + BOLD + "Usage:" + RESET)
    print("  python3 test_tools.py <tool_name> <path_type>")
    print("  python3 test_tools.py --all")
    print("\n" + BOLD + "Available Tool Names:" + RESET)
    for name in TEST_CASES.keys():
        print(f"  - {name}")
    print("\n" + BOLD + "Available Path Types:" + RESET)
    print("  - happy   (Tests compliant configurations)")
    print("  - wrong   (Tests invalid input to trigger validation errors)")
    print("\n" + BOLD + "Alternative Live Interactive Test (MCP Inspector):" + RESET)
    print("  npx -y @modelcontextprotocol/inspector python3 main.py\n")

def main():
    args = sys.argv[1:]
    if not args or "--help" in args or "-h" in args:
        show_usage()
        sys.exit(0)
        
    if args[0] == "--all":
        print(f"{BOLD}{CYAN}=== RUNNING ALL TEST CASES FOR ALL TOOLS ==={RESET}")
        success_count = 0
        total_tests = len(TEST_CASES) * 2
        
        for name in TEST_CASES.keys():
            # Happy path
            if run_validation_test(name, TEST_CASES[name]["happy"], is_happy=True):
                success_count += 1
            # Wrong path
            if run_validation_test(name, TEST_CASES[name]["wrong"], is_happy=False):
                success_count += 1
                
        print("\n==================================================")
        if success_count == total_tests:
            print(f"{GREEN}{BOLD}ALL {success_count}/{total_tests} TESTS PASSED SUCCESSFULLY!{RESET}")
        else:
            print(f"{RED}{BOLD}SOME TESTS FAILED! Score: {success_count}/{total_tests}{RESET}")
        sys.exit(0)
        
    tool_name = args[0].lower()
    if tool_name not in TEST_CASES:
        print(f"{RED}Error: Tool name '{tool_name}' is not recognized.{RESET}")
        show_usage()
        sys.exit(1)
        
    if len(args) < 2:
        # Run both paths for the specified tool
        run_validation_test(tool_name, TEST_CASES[tool_name]["happy"], is_happy=True)
        run_validation_test(tool_name, TEST_CASES[tool_name]["wrong"], is_happy=False)
    else:
        path_type = args[1].lower()
        if path_type == "happy":
            run_validation_test(tool_name, TEST_CASES[tool_name]["happy"], is_happy=True)
        elif path_type == "wrong":
            run_validation_test(tool_name, TEST_CASES[tool_name]["wrong"], is_happy=False)
        else:
            print(f"{RED}Error: Path type '{path_type}' unrecognized. Use 'happy' or 'wrong'.{RESET}")
            sys.exit(1)

if __name__ == "__main__":
    main()
