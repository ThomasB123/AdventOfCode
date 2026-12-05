infile = open('03input.txt','r')
grid, count = [], 0
for line in infile: grid.append(list(line.strip()))
for i in range(len(grid)-1):
    for j in range(len(grid)-1):
        if grid[i][j] == '#':
            a = 1
            while a+i < len(grid) and a+j < len(grid):
                if grid[i][j+a] == grid[i+a][j] == grid[i+a][j+a] == '#':
                    count += 1
                a += 1
print(count)
