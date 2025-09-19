stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "AMZN": 3500
}
portfolio = {}
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == 'DONE':
        break
    if stock not in stock_prices:
        print("Stock not found in database. Try again.")
        continue
    quantity = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + quantity
total_investment = sum(stock_prices[stock] * qty for stock, qty in portfolio.items())
print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${stock_prices[stock] * qty}")

print(f"\nTotal Investment Value: ${total_investment}")
save = input("\nDo you want to save the result to a file? (yes/no): ").lower()
if save == 'yes':
    with open(r"C:\Users\91818\Desktop\code alpha\portfolio", "w") as file:

        file.write("--- Portfolio Summary ---\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${stock_prices[stock] * qty}\n")
        file.write(f"\nTotal Investment Value: ${total_investment}\n")
    print("Saved to portfolio_summary.txt")
