
import sys
import traceback

try:
    from mcp.server.fastmcp import FastMCP
    from mcp.types import ToolAnnotations

    import financials
    import balanceSheet
    import incomeStatement

    from Ticker import Tick, create_ticker
    from companyNameSymbol import list_of_name_symbols

except ImportError:
    traceback.print_exc()
    sys.exit(1)

except Exception:
    traceback.print_exc()
    sys.exit(1)


# Initialize MCP server
mcp = FastMCP("yahoo_finance_mcp")


# Common annotations for read-only financial data tools
READ_ONLY_ANNOTATIONS = ToolAnnotations(
    readOnlyHint=True,
    destructiveHint=False,
    idempotentHint=True,
    openWorldHint=True,
)


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def stock_price(ticker: str) -> dict:
    """
    Get the stock price for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        dict: A dictionary containing the stock price information.
    """
    try:
        tick = create_ticker(ticker)
        return financials.get_prices(tick)
    except Exception:
        raise


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def dividend_info(ticker: str) -> dict:
    """
    Get the dividend information for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        dict: A dictionary containing the dividend information.
    """
    try:
        tick = create_ticker(ticker)
        return financials.get_dividend_info(tick)
    except Exception:
        raise


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def eps_pe(ticker: str) -> dict:
    """
    Get the EPS and PE ratio for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        dict: A dictionary containing the EPS and PE ratio information.
    """
    try:
        tick = create_ticker(ticker)
        return financials.get_EPS_PE(tick)
    except Exception:
        raise


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def trading_info(ticker: str) -> dict:
    """
    Get the trading information for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        dict: A dictionary containing the trading information.
    """
    try:
        tick = create_ticker(ticker)
        return financials.get_trading_info(tick)
    except Exception:
        raise


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def volatilet_info(ticker: str) -> dict:
    """
    Get the volatility information for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        dict: A dictionary containing the volatility information.
    """
    try:
        tick = create_ticker(ticker)
        return financials.volatility(tick)
    except Exception:
        raise


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def share_info(ticker: str) -> dict:
    """
    Get the share information for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        dict: A dictionary containing the share information.
    """
    try:
        tick = create_ticker(ticker)
        return financials.get_share_info(tick)
    except Exception:
        raise


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def get_financials_tool(ticker: str) -> dict:
    """
    Get the financials for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.

    Returns:
        dict: A dictionary containing the financials.
    """
    try:
        tick = create_ticker(ticker)
        return financials.get_financials(tick)
    except Exception:
        raise


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def balance_sheet(ticker: str, frequency: str = "yearly") -> dict:
    """
    Get the balance sheet for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.
        frequency (str): The frequency of the balance sheet.
                         Options: yearly, quarterly, trailing.
                         Default is yearly.

    Returns:
        dict: A dictionary containing the balance sheet information.
    """
    try:
        tick = create_ticker(ticker)
        return balanceSheet.get_balance_sheet(tick, frequency)
    except Exception:
        raise


@mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
def income_statement(ticker: str, frequency: str = "yearly") -> dict:
    """
    Get the income statement for the given ticker.

    Args:
        ticker (str): The stock ticker symbol.
        frequency (str): The frequency of the income statement.
                         Options: yearly, quarterly, trailing.
                         Default is yearly.

    Returns:
        dict: A dictionary containing the income statement information.
    """
    try:
        tick = create_ticker(ticker)
        return incomeStatement.get_income_statement(tick, frequency)
    except Exception:
        raise


if __name__ == "__main__":
    print("Starting MCP server...", file=sys.stderr)

    try:
        mcp.run()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
