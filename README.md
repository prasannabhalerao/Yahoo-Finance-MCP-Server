# Yahoo Finance MCP Server

[![M8ven Score](https://m8ven.ai/badge/mcp/prasannabhalerao-yahoo-finance-mcp-server-79hqnh?v=4bb681aa189537af8f1ad6feb8609cc0)](https://m8ven.ai/mcp/prasannabhalerao-yahoo-finance-mcp-server-79hqnh?s=readme)

A Python-based **Model Context Protocol (MCP) Server** that provides stock market and financial information using Yahoo Finance data through the `yfinance` library.

## Overview

This project exposes financial data retrieval functions as MCP tools, allowing MCP-compatible AI clients to access stock market information through a standardized interface.

## Features

- **Stock Price:** Retrieve current stock price, previous close, opening price, day high, and day low.
- **Dividend Information:** Fetch company dividend details.
- **EPS & P/E Ratio:** Retrieve earnings per share and price-to-earnings ratio.
- **Trading Information:** Access stock trading-related information.
- **Volatility:** Retrieve stock volatility information.
- **Share Information:** Fetch company share-related details.
- **Financial Metrics:** Access important financial metrics.
- **Balance Sheet:** Retrieve annual and quarterly balance sheet data.
- **Income Statement:** Retrieve annual and quarterly income statement data.

## Tech Stack

- **Language:** Python
- **MCP Framework:** Model Context Protocol (`mcp[cli]`)
- **Financial Data:** yfinance
- **Data Processing:** Pandas
- **Testing:** MCP Inspector
- **Version Control:** Git & GitHub

## Project Architecture

```text
MCP Client / Inspector
        |
        | MCP Protocol
        v
Yahoo Finance MCP Server
        |
        v
    main.py
        |
        v
   MCP Tools
        |
        v
 Financial Modules
        |
        v
     yfinance
        |
        v
   Yahoo Finance
```

## Project Structure

```text
Yahoo-Finance-MCP-Server/
│
├── main.py
├── Ticker.py
├── financials.py
├── balanceSheet.py
├── incomeStatement.py
├── companyNameSymbol.py
├── live.py
├── symbols.csv
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Yahoo-Finance-MCP-Server.git
cd Yahoo-Finance-MCP-Server
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -e .
```

### 5. Run the MCP server

```bash
python main.py
```

The server starts and waits for MCP client connections over standard input/output (STDIO).

## Testing with MCP Inspector

Run the following command in a separate terminal:

```bash
npx -y @modelcontextprotocol/inspector
```

Configure the Inspector:

- **Transport:** STDIO
- **Command:** Path to your virtual environment's Python executable
- **Arguments:** `main.py`

Connect to the server and use **List Tools** to view available tools.

### Example: Stock Price

Input:

```json
{
  "ticker": "ITC.NS"
}
```

Example output:

```json
{
  "Ticker": "ITC.NS",
  "Company Name": "ITC Limited",
  "Symbol": "ITC.NS",
  "Current Price": 303.5,
  "Previous Close": 308.25,
  "Open": 308,
  "Day High": 308.25,
  "Day Low": 301.8
}
```

*Note: Stock prices are illustrative test output and may change with market conditions.*

## How It Works

1. An MCP client sends a request to the MCP server.
2. The server exposes available financial tools through the MCP protocol.
3. The selected Python function processes the request.
4. The `yfinance` library retrieves financial information from Yahoo Finance.
5. The server returns the result to the MCP client.

## Future Enhancements

- Integrate with an LLM-powered MCP client.
- Add additional financial data tools.
- Improve error handling and logging.
- Build a conversational interface for financial data queries.

## Disclaimer

This project is intended for educational and informational purposes. Financial data is retrieved using Yahoo Finance through the `yfinance` library. It should not be considered financial advice.

## Author

**Prasanna Bhalerao**

- GitHub: [@prasannabhalerao](https://github.com/prasannabhalerao)
- LinkedIn: [Prasanna Bhalerao](https://www.linkedin.com/in/prasanna-bhalerao-72266a264/)

---

If you find this project useful, consider giving it a ⭐ on GitHub!
