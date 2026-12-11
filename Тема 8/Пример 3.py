from itertools import product
count = 1
for word in product('ВЕКНО', repeat=5):
    line = "".join(word)
    if line[0] == 'О':
        print(count)
        break
    count += 1