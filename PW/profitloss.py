cost_price = int(input("Enter a Cost Price : "))
selling_price = int(input("Enter a Sell Price : "))

if cost_price<selling_price:
    profit=selling_price-cost_price
    print(f"Profit : ", profit)
elif cost_price>selling_price:
    loss=cost_price-selling_price
    print(f"loss : ", loss)
else:
    print("Same Price")