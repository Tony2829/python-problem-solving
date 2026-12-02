n = int(input("Enter no. of emails: "))

seen = set()
reported = set()

dup = []
print(f"Enter {n} emails: ")
for i in range(n):
    email = input()

    email = email.lower()

    if email not in seen:
        seen.add(email)
    elif email not in reported:
        reported.add(email)
        dup.append(email)

if len(reported) == 0:
    print("NONE")
else:
    print(f"Duplicates: {', '.join(dup)}")
