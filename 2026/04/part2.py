import sys
import itertools
import re

barcode = []

colours = "roygbv"

with open(sys.argv[1]) as f:
    for line in f:
        barcode.append(line.strip())

barcode = "".join(barcode)

def test(pattern):
    print(len(pattern), pattern)
    for i in range(0, len(barcode), len(pattern)):
        for j in range(len(pattern)):
            if i+j >= len(barcode):
                continue
            if barcode[i+j] == '?' or pattern[j] == '?':
                continue
            if barcode[i+j] != pattern[j]:
                return False

    return True

for i in range(20,len(barcode)//2):
    if test(barcode[:i]):
        print(i)
        break
