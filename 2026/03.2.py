infile = open('03input.txt','r')
grid, count = [], 0
for line in infile: grid.append(list(line.strip()))
for i in range(len(grid)-1):
    for j in range(len(grid)-1):
        if grid[i][j] == '#':
            a = 0
            while a+i < len(grid):
                b = 1
                while i+a+b < len(grid) and b+j < len(grid) and j-a >= 0:
                    if grid[i+a][j+b] == grid[i+a+b][j+b-a] == grid[i+b][j-a] == '#':
                        count += 1
                    b += 1
                a += 1
print(count)
