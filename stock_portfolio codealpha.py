
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0

file = open("portfolio.txt", "w")

n = int(input("Enter the number of stocks you want to buy: "))

for i in range(n):
    stock = input("\nEnter stock name (AAPL/TSLA/GOOGL/MSFT): ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(f"{stock} = ${investment}")

        file.write(f"{stock} - Quantity: {quantity}, Investment: ${investment}\n")

    else:
        print("Stock not available!")

print("\nTotal Investment Value = $", total_investment)

file.write(f"\nTotal Investment Value = ${total_investment}")
file.close()

print("Portfolio details saved in portfolio.txt")