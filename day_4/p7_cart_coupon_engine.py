from coupons import apply_coupon


n = int(input("Enter no. of items: "))

cart = []

for _ in range(n):
    price, qty = input().split()
    price = int(price)
    qty = int(qty)
    cart.append([price, qty])

print("Enter coupon code: ")
coupon_code = input()

res = apply_coupon(cart, coupon_code)

if res[0] == "Applied":
    print(f"Applied: {res[1]}")
elif res[0] == "Not eligible":
    print("Not eligible")
else:
    print("Invalid coupon")

print(f"Payable: {res[2]:.2f}")
