infile = open('02input.txt','r')
order, distance = "vbgyo", 0
for line in infile:
    distance += line.count("r") * 6
    for letter in order:
        distance += line.count(letter) * 6 - 1
print(distance)
