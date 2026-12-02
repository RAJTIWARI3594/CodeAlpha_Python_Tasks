"""Task 2: Stock Portfolio Tracker — hardcoded prices, total value, optional .txt/.csv save."""
import csv
import os

PRICES = {"AAPL": 180, "TSLA": 250, "GOOGL": 150, "MSFT": 320, "AMZN": 140}


def total_value(portfolio):
    total = 0
    for symbol, qty in portfolio.items():
        price = PRICES.get(symbol.upper())
        if price is None:
            print(f"Warning: '{symbol}' not in price list, skipped.")
            continue
        total += price * qty
    return total


def save_results(portfolio, filename="portfolio.txt"):
    total = total_value(portfolio)
    if filename.lower().endswith(".csv"):
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price", "Value"])
            for symbol, qty in portfolio.items():
                price = PRICES.get(symbol.upper(), 0)
                writer.writerow([symbol.upper(), qty, price, price * qty])
            writer.writerow(["TOTAL", "", "", total])
    else:
        with open(filename, "w") as f:
            for symbol, qty in portfolio.items():
                price = PRICES.get(symbol.upper(), 0)
                f.write(f"{symbol.upper()}: {qty} x ${price} = ${price*qty}\n")
            f.write(f"TOTAL: ${total}\n")
    return total


def main():
    print("Stock Portfolio Tracker")
    print("Available: " + ", ".join(PRICES.keys()))
    portfolio = {}
    try:
        while True:
            try:
                symbol = input("Enter stock symbol (or 'done'): ").strip()
            except EOFError:
                break
            if symbol.lower() == "done":
                break
            if not symbol:
                continue
            try:
                qty = int(input(f"Quantity for {symbol.upper()}: ").strip())
            except (ValueError, EOFError):
                print("Please enter a valid quantity.")
                continue
            portfolio[symbol.upper()] = qty
    except KeyboardInterrupt:
        print("\nInterrupted.")
        return
    if not portfolio:
        print("No stocks entered.")
        return
    total = total_value(portfolio)
    print(f"\nPortfolio: {portfolio}")
    print(f"Total investment value: ${total}")
    try:
        save = input("Save result to file? (y/n, .txt or .csv): ").strip()
    except EOFError:
        save = ""
    if save.lower() in ("y", "yes"):
        fn = "portfolio.txt"
        save_results(portfolio, fn)
        print(f"Saved to {fn}")


if __name__ == "__main__":
    main()
