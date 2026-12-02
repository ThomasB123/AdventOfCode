infile = open('02input.txt','r')
order, distance = "roygbv", 0
for line in infile:
    for char in line:
        distance += 1
        while order[distance % 6] != char:
            distance += 1
print(distance)
