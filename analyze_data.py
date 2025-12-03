import json
from collections import defaultdict

def analyze_data():
    try:
        with open('nifty_data.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Error: nifty_data.json not found. Please run fetch_data.py first.")
        return

    sector_momentum = defaultdict(list)

    print(f"Analyzing {len(data)} stocks...")

    for stock in data:
        symbol = stock['Symbol']
        sector = stock['Sector']
        current_price = stock['Current Price']
        prev_close = stock['Previous Close']

        if prev_close == 0:
            print(f"Warning: Previous close is 0 for {symbol}. Skipping.")
            continue

        pct_change = ((current_price - prev_close) / prev_close) * 100
        sector_momentum[sector].append(pct_change)

    sector_performance = []
    for sector, changes in sector_momentum.items():
        avg_change = sum(changes) / len(changes)
        sector_performance.append({
            'Sector': sector,
            'Average Momentum (%)': avg_change,
            'Stock Count': len(changes)
        })

    # Sort by Average Momentum descending
    sector_performance.sort(key=lambda x: x['Average Momentum (%)'], reverse=True)

    print("\n" + "="*50)
    print("TOP 3 SECTORS WITH STRONGEST MOMENTUM")
    print("="*50)
    print(f"{'Rank':<5} {'Sector':<30} {'Avg Change (%)':<15}")
    print("-" * 50)

    for i, sector in enumerate(sector_performance[:3]):
        print(f"{i+1:<5} {sector['Sector']:<30} {sector['Average Momentum (%)']:.2f}%")
    
    print("="*50)

if __name__ == "__main__":
    analyze_data()
