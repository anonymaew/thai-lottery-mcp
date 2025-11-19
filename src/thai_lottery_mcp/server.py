from fastmcp import FastMCP

from thai_lottery_mcp.lib import check_and_format, list_all_prizes

mcp = FastMCP("Thai Lottery Checker Server")
http_app = mcp.http_app()


@mcp.tool
def check_number(number: str) -> str:
    """Check the lottery number for the prize"""
    return check_and_format(number)


@mcp.tool
def list_prizes() -> str:
    """List all available prizes"""
    return list_all_prizes()
