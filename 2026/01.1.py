infile = open('01input.txt','r')
total, counts = 0, {}
for line in infile:
    try: counts[int(line[:-1])] += 1
    except KeyError: counts[int(line[:-1])] = 1
sorted_counts = sorted(counts, key=counts.get, reverse=True)
print(sorted_counts[0] * sorted_counts[1] * sorted_counts[2])
