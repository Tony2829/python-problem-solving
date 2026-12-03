print("Enter no. of records: ")

n = int(input())

records = []

for _ in range(n):
    name, email, phone = input().split(",")

    records.append([name, email, phone])


def clean_name(records):
    cn = []
    for name in records:
        clean_name = " ".join(name[0].strip().title().split())
        cn.append(clean_name)
    return cn


def clean_email(records):
    ce = []

    for email in records:
        clean_email = email[1].strip().lower()
        ce.append(clean_email)
    return ce


def clean_phone(records):
    cp = []

    for record in records:
        digits = [digit for digit in record[2] if digit.isdigit()]

        clean_phone = "".join(digits)

        if len(digits) < 10:
            cp.append("INVALID")
        else:
            cp.append(clean_phone[-10:])

    return cp


cleaned_name = clean_name(records)
cleaned_email = clean_email(records)
cleaned_phone = clean_phone(records)

seen = set()
final_records = []

for i, email in enumerate(cleaned_email):
    if email in seen:
        continue
    else:
        seen.add(email)

    final_records.append([cleaned_name[i], email, cleaned_phone[i]])

for record in final_records:
    print("|".join(record))

# print(clean_name(records))
