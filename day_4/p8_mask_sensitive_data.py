def mask_card(val):
    digits = val.strip().replace("-", "").replace(" ", "")
    last_four = digits[-4:]
    return "**** **** **** " + last_four


def mask_email(val):
    name, separator, domain = val.partition("@")
    if len(name) <= 2:
        masked = "*" * len(name)
    else:
        masked = name[0] + "*" * (len(name) - 2) + name[-1]

    return masked + separator + domain


def mask_phone(val):
    return "*" * 6 + val[-4:]


n = int(input("Enter no. of types: "))

final_res = []
for _ in range(n):
    type, val = input().split(maxsplit=1)
    if type == "CARD":
        masked_card = mask_card(val)
        final_res.append(masked_card)
    elif type == "EMAIL":
        masked_email = mask_email(val)
        final_res.append(masked_email)
    elif type == "PHONE":
        masked_phone = mask_phone(val)
        final_res.append(masked_phone)

print("\n".join(final_res))
