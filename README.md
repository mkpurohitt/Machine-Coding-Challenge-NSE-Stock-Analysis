# NIFTY 50 Sector Momentum Analysis

This project identifies the top sectors with the strongest positive momentum in the NIFTY 50 index by analyzing real-time stock data.

## Features

-   **Data Fetching**: Scrapes the NIFTY 50 stock list from Wikipedia and fetches live intraday prices using the `yfinance` library.
-   **Sector Analysis**: Groups stocks by sector and calculates the average percentage price change (momentum) for each sector.
-   **Ranking**: Displays the top 3 sectors with the highest positive momentum.

## Prerequisites

-   Python 3.x
-   `pip` (Python package installer)

## Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  Install the required dependencies:
    ```bash
    pip install requests beautifulsoup4 yfinance
    ```

## Usage

1.  **Fetch Data**:
    Run the `fetch_data.py` script to scrape the latest stock data and save it to `nifty_data.json`.
    ```bash
    python fetch_data.py
    ```

2.  **Analyze Data**:
    Run the `analyze_data.py` script to process the fetched data and display the top sectors.
    ```bash
    python analyze_data.py
    ```

## Output Example

```text
Analyzing 50 stocks...

==================================================
TOP 3 SECTORS WITH STRONGEST MOMENTUM
==================================================
Rank  Sector                         Avg Change (%) 
--------------------------------------------------
1     Information Technology         0.95%
2     Financial Services             -0.43%
3     Construction Materials         -0.50%
==================================================
```

## Files

-   `fetch_data.py`: Script to fetch stock list and prices.
-   `analyze_data.py`: Script to analyze sector momentum.
-   `nifty_data.json`: Intermediate file storing fetched stock data.
