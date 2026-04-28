print(" Welcome to Shayan Store")
product = int (input("enter the product price :"))
quantity = int (input("enter the quantity :"))
subtotal = product * quantity
discount = 60
total = subtotal - (subtotal*discount/100)


# print("your product is", product, "your quantity is", quantity, "your subtotal is", subtotal, "your discount is", discount)
print(f"your product is {product }  your quantity is {quantity} your subtotal is {subtotal } your discount is {discount} so your total vale is {total}")