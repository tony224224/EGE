from itertools import *
count = 0
for s in permutations('ОЛЬГА'):
    line = "".join(s)
    if line[0] !='Ь' and 'ОЬ' not in line and "АЬ" not in line:
        count += 1
print(count)

