# A program that calculates the price after discount
price = float(input('Enter price: '))
discount = float(input('Enter discount %: '))
discounted_price = price * (1 - discount / 100)
print(f'Price with discount: {discounted_price:.2f}')