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

for y in range(0,h-1):
    for x in range(0,w-1):
        if world[y][x] != '#':
            continue

        for sh in range(0,h-y):
            for sw in range(1,w-x):
                if sh==0 and sw==0:
                    continue

                xx = x+sw
                yy = y+sh

                if xx<0 or xx>=w or yy<0 or yy>=h:
                    continue

                if world[yy][xx] != '#':
                    continue

                xx = x-sh
                yy = y+sw

                if xx<0 or xx>=w or yy<0 or yy>=h:
                    continue

                if world[yy][xx] != '#':
                    continue

                xx = x+sw-sh
                yy = y+sh+sw

                if xx<0 or xx>=w or yy<0 or yy>=h:
                    continue

                if world[yy][xx] != '#':
                    continue
    
                squares += 1

print(squares)
