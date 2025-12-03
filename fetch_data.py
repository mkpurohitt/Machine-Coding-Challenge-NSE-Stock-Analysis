import requests
from bs4 import BeautifulSoup
import json
import time
import yfinance as yf

def fetch_nifty50_list():
    """Scrapes the NIFTY 50 list and sectors from Wikipedia."""
    url = "https://en.wikipedia.org/wiki/NIFTY_50"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find the constituents table
        table = soup.find('table', {'id': 'constituents'})
        if not table:
            print("Could not find the constituents table on Wikipedia.")
            return []

        stocks = []
        rows = table.find_all('tr')[1:] # Skip header
        for row in rows:
            cols = row.find_all(['th', 'td'])
            if len(cols) >= 2:
                # Symbol is usually in the second column (index 1)
                symbol = cols[1].text.strip()
                # Sector is usually in the third column (index 2)
                sector = cols[2].text.strip()
                stocks.append({'Symbol': symbol, 'Sector': sector})
        
        print(f"Found {len(stocks)} stocks from Wikipedia.")
        return stocks

    except Exception as e:
        print(f"Error fetching NIFTY 50 list: {e}")
        return []

def fetch_stock_price(symbol):
    """Fetches live price and previous close using yfinance."""
    try:
        ticker = yf.Ticker(f"{symbol}.NS")
        # Get fast info first (often faster and sufficient)
        info = ticker.fast_info
        current_price = info.last_price
        prev_close = info.previous_close
        
        # Fallback to regular info if fast_info is missing data (unlikely for major stocks)
        if current_price is None or prev_close is None:
             info = ticker.info
             current_price = info.get('currentPrice') or info.get('regularMarketPrice')
             prev_close = info.get('previousClose') or info.get('regularMarketPreviousClose')

        return current_price, prev_close

    except Exception as e:
        print(f"Error fetching price for {symbol}: {e}")
        return None, None

def main():
    print("Fetching NIFTY 50 list...", flush=True)
    stocks = fetch_nifty50_list()
    
    if not stocks:
        print("No stocks found. Exiting.", flush=True)
        return

    data = []
    print(f"Fetching prices for {len(stocks)} stocks. This may take a moment...", flush=True)
    
    
    for i, stock in enumerate(stocks):
        symbol = stock['Symbol']
        print(f"[{i+1}/{len(stocks)}] Fetching {symbol}...", flush=True)
        
        current_price, prev_close = fetch_stock_price(symbol)
        
        if current_price is not None and prev_close is not None:
            stock_data = {
                'Symbol': symbol,
                'Sector': stock['Sector'],
                'Current Price': current_price,
                'Previous Close': prev_close
            }
            data.append(stock_data)
        else:
            print(f"Failed to fetch data for {symbol}", flush=True)
        
    with open('nifty_data.json', 'w') as f:
        json.dump(data, f, indent=4)
    
    print(f"Data fetching complete. Saved {len(data)} records to nifty_data.json", flush=True)

if __name__ == "__main__":
    main()
