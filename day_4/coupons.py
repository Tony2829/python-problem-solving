def apply_coupon(lines, code):

    total = 0
    for line in lines:
        price = line[0]
        qty = line[1]
        total += price * qty

    if code == "FLAT100":
        if total >= 500:
            discount = 100
            status = "Applied"
        else:
            discount = 0
            status = "Not eligible"

    elif code == "PERCENT10":
        discount = min(0.10 * total, 200)
        status = "Applied"

    elif code == "BUY2GET1":
        discount = 0

        for line in lines:
            price = line[0]
            qty = line[1]

            free_qty = qty // 3

            discount += price * free_qty

        status = "Applied"

    else:
        return ["Invalid coupon", code, total]

    payable = max(0, total - discount)

    return [status, code, payable]
