from itertools import *
glasnye = ("ЕАИ")
count = 0
for s in permutations('ГЕРАСИМ'):
    line = "".join(s)
    if line[1] in glasnye and line[3] in glasnye and line[5] in glasnye:
        count += 1


