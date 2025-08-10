# https://usaco.org/index.php?page=viewproblem2&cpid=665

read = open("cowsignal.in")
out = open("cowsignal.out", "w")

m, n, k = [int(i) for i in read.readline().split()]

for i in range(m):
    line = read.readline()
    # Loop through each character incrementing by the multiplier (k)
    for j in range(0, n * k, k):
        # Insert the current character one index in front
        for _ in range(k - 1):
            line = line[:j] + line[j] + line[j:]

    for _ in range(k):
        out.writelines(line)
