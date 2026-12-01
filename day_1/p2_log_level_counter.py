n = int(input("Enter no. of logs: "))

info_lst = []
error_lst = []
warn_lst = []
err_occ = []

for i in range(n):
    log = input("Enter log: ")

    if log.startswith("INFO"):
        info_lst.append(log)

    if log.startswith("WARN"):
        warn_lst.append(log)

    if log.startswith("ERROR"):
        error_lst.append(log)
        err_occ.append(i + 1)


print(
    f"INFO {len(info_lst)}\nWARN {len(warn_lst)}\nERROR {len(error_lst)}\nERROR lines: {' '.join(map(str, err_occ))}"
)
