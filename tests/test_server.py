from mcp_catalog.server import mcp


async def test_search_mcp_tool():
    result = await mcp.call_tool("search_products", {"query": "blazer", "max_price_inr": 3000})
    ids = [p["id"] for p in result.structured_content["result"]]
    assert ids == [1529]
