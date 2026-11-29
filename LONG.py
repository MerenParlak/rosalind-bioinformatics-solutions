reads = []
with open("rosalind_long.txt") as f:
    seq = ""
    for line in f:
        line = line.strip()
        if line.startswith(">"):
            if seq:
                reads.append(seq)
                seq = ""
        else:
            seq += line
    if seq:
        reads.append(seq)

while len(reads) > 1:
    best_overlap = -1
    best_i, best_j = 0, 0

    for i in range(len(reads)):
        for j in range(len(reads)):
            if i == j:
                continue
            max_len = min(len(reads[i]), len(reads[j]))
            for k in range(max_len, 0, -1):
                if reads[i].endswith(reads[j][:k]):
                    if k > best_overlap:
                        best_overlap = k
                        best_i, best_j = i, j
                    break

    merged = reads[best_i] + reads[best_j][best_overlap:]
    for idx in sorted([best_i, best_j], reverse=True):
        reads.pop(idx)
    reads.append(merged)

print(reads[0])
