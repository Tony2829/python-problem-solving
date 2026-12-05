# pwd = input("Enter the password: ")

# r1, r2, r3, r4, r5, r6 = False, False, False, False, False, False

# if len(pwd) >= 8:
#     r1 = True

# for ch in pwd:
#     if ch.isupper():
#         r2 = True
#     if ch.islower():
#         r3 = True
#     if ch.isdigit():
#         r4 = True
#     if ch in "!@#$%^&*":
#         r5 = True
#     if ch == " ":
#         r6 = True

# failed = []

# if r1 == False:
#     failed.append("R1")

# if r2 == False:
#     failed.append("R2")

# if r3 == False:
#     failed.append("R3")

# if r4 == False:
#     failed.append("R4")

# if r5 == False:
#     failed.append("R5")

# if r6 == True:
#     failed.append("R6")


# if len(failed) == 0:
#     print("VALID")

# else:
#     print(f"FAILED: {' '.join(map(str, failed))}")

pwd = input("Enter the password: ")

failed = []

if len(pwd) < 8:
    failed.append("R1")

if not any(ch.isupper() for ch in pwd):
    failed.append("R2")

if not any(ch.islower() for ch in pwd):
    failed.append("R3")

if not any(ch.isdigit() for ch in pwd):
    failed.append("R4")

if not any(ch in "!@#$%^&*" for ch in pwd):
    failed.append("R5")

if " " in pwd:
    failed.append("R6")

if not failed:
    print("VALID")
else:
    print(f"FAILED: {' '.join(failed)}")