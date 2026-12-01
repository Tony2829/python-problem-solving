n = int(input("Enter number of dishes: "))

sub_total = 0

for i in range(n):
    name, qty, price = input(
        f"Enter name, quantity, price of item {i + 1} with space: "
    ).split()

    qty = int(qty)
    price = float(price)

    sub_total += qty * price

p = int(input("Enter number of people sharing: "))

discount = 0

if sub_total >= 2000:
    discount = (sub_total) * 0.10

gst = (sub_total - discount) * 0.05

total_amt = sub_total - discount + gst

per_person = total_amt / p

print(
    f"Subtotal: {sub_total}\nDiscount: {discount}\nGST (5%): {gst}\nTotal: {total_amt}\nPer Person: {per_person:.2f}"
)
