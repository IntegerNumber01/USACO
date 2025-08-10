# https://usaco.org/index.php?page=viewproblem2&cpid=665

read = open("cowsignal.in")
out = open("cowsignal.out", "w")

m, n, k = [int(i) for i in read.readline().split()]

for i in range(m):
    line = read.readline()
    string = ""
    # Loop through each character incrementing by the multiplier (k)
    for j in range(n):
        # Extend each character by the multiplier (k)
        string = string + line[j] * k

    for _ in range(k):
        out.write(string + "\n")
