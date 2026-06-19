import random
rows=10
cols=10
states=[".","o"]
def print_nice(x):
    for i in x:
        print("\n")
        for cells in i:
            print(cells,"", end="  ")
grid=[]
for i in range(rows):
    row=[]
    for j in range(cols):
        row.append(random.choice(states))
    grid.append(row)
print_nice(grid)
updated_grid=grid
for i in range(rows):
    for j in range(cols):
        if grid[i][j]=="o":
            count_positive=0
            for a in [i-1,i+1]:
                if a=="o":
                    count_positive+=1
                for b in [j-1,j+1]:
                    if b=="o":
                        count_positive+=1
            if count_positive==2 or count_positive==3:
                continue
            else:
                updated_grid[i][j]="."
        if grid[i][j]==".":
            for a in [i-1,i+1]:
                if a=="o":
                    count_positive+=1
                for b in [j-1,j+1]:
                    if b=="o":
                        count_positive+=1
            if count_positive==3:
                updated_grid[i][j]="o"
            else:
                continue
print_nice(updated_grid)