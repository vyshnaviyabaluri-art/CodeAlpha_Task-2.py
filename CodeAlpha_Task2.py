# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

# Number of stocks user wants to enter
n = int(input("Enter number of stocks in your portfolio: "))

# Input stock details
for i in range(n):
    stock_name = input(f"\nEnter stock symbol {i+1}: ").upper()

    if stock_name in stock_prices:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        portfolio[stock_name] = quantity
    else:
        print("Stock not found in price list!")

# Calculate total investment
print("\n----- Portfolio Summary -----")

for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_investment += investment

    print(
        f"{stock} | Price: ${stock_prices[stock]} | "
        f"Quantity: {quantity} | Value: ${investment}"
    )

print("\nTotal Investment Value = $", total_investment)

# Optional: Save result to a text file
save = input("\nDo you want to save the report? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_report.txt", "w") as file:
        file.write("Portfolio Summary\n")
        file.write("-----------------\n")

        for stock, quantity in portfolio.items():
            investment = stock_prices[stock] * quantity
            file.write(
                f"{stock} | Price: ${stock_prices[stock]} | "
                f"Quantity: {quantity} | Value: ${investment}\n"
            )

        file.write(f"\nTotal Investment Value = ${total_investment}")

    print("Report saved as portfolio_report.txt")
