from typing import Annotated

from mcp.server import MCPServer
from pydantic import Field

from mcp_catalog import catalog

mcp = MCPServer(
    name="trendscout-catalog",
    instructions="Fashion product catalogue: search products and get product details.",
)


@mcp.tool()
def search_products(
    query: Annotated[
        str, Field(description="Free-text product description, e.g. 'oversized blazer'")
    ],
    max_price_inr: Annotated[
        int | None, Field(description="Maximum price in INR, or null for no limit")
    ] = None,
) -> list[dict]:
    """Search the catalogue by free-text query. Returns full product details,
    so there is no need to call get_product for the results."""
    return catalog.search_products(query, max_price_inr)


@mcp.tool()
def get_product(product_id: Annotated[int, Field(description="Numeric id of the product")]) -> dict:
    """Get full details of one catalogue product by its numeric ID."""
    return catalog.get_product(product_id)
