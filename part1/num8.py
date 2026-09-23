#format specifiers

price1 = 3.14159
price2 = 2341343
price3 = 1452.34

print(f"price1 is {price1:.2f}")
print(f'price2 is {price2:10}')
print(f"price3 is {price3:^10}")

print(f"price1 is {price1:010}")
print(f"price2 is {price2:<10}")
print(f"price3 is {price3:>10}")

print(f"price1 is {price1:+}")
print(f"price2 is {price2:+,.2f}")
print(f"price3 is {price3:,}")