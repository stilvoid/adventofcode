import sys

world = []

with open(sys.argv[1]) as f:
    for line in f:
        world.append(line.strip())

print(world)

h = len(world)
w = len(world[0])

print(w,h)

squares = 0

for y1 in range(0,h-1):
    for x1 in range(0,w-1):
        for s in range(1,min(h-y1,w-x1)):
            x2=x1+s
            y2=y1+s
            if world[y1][x1]=='#' and world[y1][x2]=='#' and world[y2][x1]=='#' and world[y2][x2]=='#':
                squares+=1

print(squares)
