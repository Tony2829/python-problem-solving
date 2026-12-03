print("Enter no. of employee(s): ")

n = int(input())
rows = []

for i in range(n):
    name, dept, salary, join_year = input().split(",")

    salary = int(salary)
    join_year = int(join_year)

    rows.append([name, dept, salary, join_year])


def avg_by_dept(rows):
    res = {}

    departments = {row[1] for row in rows}

    for dept in departments:
        total = 0
        count = 0

        for row in rows:
            if row[1] == dept:
                total += row[2]
                count += 1

        res[dept] = total / count

    return res


print("Enter no. of top earners you want: ")

N = int(input())


def top_earners(rows, N):

    sorted_emp = sorted(rows, key=lambda x: (-x[2], x[0]))

    return [emp[0] for emp in sorted_emp[:N]]


print("Enter no. of years for tenure: ")
years = int(input())


def long_tenure(rows, years):
    tenure = []

    for row in rows:
        if 2026 - row[3] >= years:
            tenure.append(row[0])

    return tenure


op1 = avg_by_dept(rows)

for dept in sorted(op1):
    print(f"{dept}: {op1[dept]:.2f}")

op2 = top_earners(rows, N)

print(f"Top {N}: {' '.join(op2)}")

op3 = long_tenure(rows, years)

print(f"Tenure >= {years}: {' '.join(op3)}")
