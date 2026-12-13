
"""Unit tests for Yahoo Finance MCP tools.

These tests mock Yahoo Finance functions.
They do not make real network requests.
"""

import pytest
import main


@pytest.mark.parametrize(
    ("tool_function", "module", "module_function", "arguments"),
    [
        (main.stock_price, main.financials, "get_prices",
         {"ticker": "ITC.NS"}),

        (main.dividend_info, main.financials, "get_dividend_info",
         {"ticker": "ITC.NS"}),

        (main.eps_pe, main.financials, "get_EPS_PE",
         {"ticker": "ITC.NS"}),

        (main.trading_info, main.financials, "get_trading_info",
         {"ticker": "ITC.NS"}),

        (main.volatilet_info, main.financials, "volatility",
         {"ticker": "ITC.NS"}),

        (main.share_info, main.financials, "get_share_info",
         {"ticker": "ITC.NS"}),

        (main.get_financials_tool, main.financials, "get_financials",
         {"ticker": "ITC.NS"}),

        (main.balance_sheet, main.balanceSheet, "get_balance_sheet",
         {"ticker": "ITC.NS", "frequency": "yearly"}),

        (main.income_statement, main.incomeStatement,
         "get_income_statement",
         {"ticker": "ITC.NS", "frequency": "yearly"}),
    ],
)
def test_tool_delegates_to_financial_function(
    monkeypatch, tool_function, module, module_function, arguments
):
    fake_ticker = object()
    expected_result = {"status": "success"}
    received = {}

    # Mock ticker creation
    def fake_create_ticker(symbol):
        received["ticker"] = symbol
        return fake_ticker

    monkeypatch.setattr(main, "create_ticker", fake_create_ticker)

    # Mock the underlying financial function
    def fake_financial_function(*args):
        received["args"] = args
        return expected_result

    monkeypatch.setattr(module, module_function, fake_financial_function)

    # Execute the MCP tool
    result = tool_function(**arguments)

    # Verify the result
    assert result == expected_result

    # Verify ticker creation
    assert received["ticker"] == arguments["ticker"]

    # Verify the correct ticker object was passed
    assert received["args"][0] is fake_ticker

    # Verify frequency for financial statements
    if "frequency" in arguments:
        assert received["args"][1] == arguments["frequency"]


def test_read_only_annotations():
    annotations = main.READ_ONLY_ANNOTATIONS

    assert annotations.readOnlyHint is True
    assert annotations.destructiveHint is False
    assert annotations.idempotentHint is True
    assert annotations.openWorldHint is True
