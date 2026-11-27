import csv
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

print("===================================")
print("     STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

    # Store user's stock investments
portfolio = {}

# Take number of stocks from user
num_stocks = int(input("\nHow many stocks do you want to add? "))

# Get stock details
for i in range(num_stocks):

    while True:

        stock_name = input("\nEnter stock symbol: ").strip().upper()

        if stock_name not in stock_prices:
            print("Invalid stock symbol! Please enter a valid symbol.")
            continue

        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero!")
                continue

            portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

            print("Stock added successfully!")
            break

        except ValueError:
            print("Please enter a valid number!")

        # Calculate total investment

total_investment = 0

print("\n===================================")
print("       YOUR STOCK PORTFOLIO")
print("===================================")

print("\nStock\tQuantity\tPrice\tInvestment")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = quantity * price

    total_investment += investment

    print(f"{stock}\t{quantity}\t\t${price}\t${investment}")

print("\n-----------------------------------")
print(f"Total Investment: ${total_investment}")
print("===================================")

# Save portfolio to CSV file

with open("portfolio_report.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Stock", "Quantity", "Price", "Investment"])

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = quantity * price

        writer.writerow([stock, quantity, price, investment])

    writer.writerow([])
    writer.writerow(["Total Investment", "", "", total_investment])

print("\nPortfolio report saved successfully!")
print("File name: portfolio_report.csv")
