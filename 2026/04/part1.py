import sys
import itertools

cases = []

colours = "roygbv"

with open(sys.argv[1]) as f:
    for line in f:
        cases.append(line.strip())

def test(pattern, case):
    for i in range(len(case)):
        if case[i] == "?":
            continue

        c = pattern[i % len(pattern)]
        if case[i] != c:
            return False

    return True


def guess(case):
    for l in range(1, len(case)+1):
        for combo in itertools.product(colours, repeat=l):
            if test("".join(combo), case):
                return l

total = 0
for case in cases:
    total += guess(case)

print(total)
