from itertools import product

for line in product('ABCD', repeat=3):
    print(''.join(line))

print('---')

for a in 'ABCD':
    for b in 'ABCD':
        for c in 'ABCD':
            print(a+b+c)

print('---')

for line in product('ABCD', '0123', 'ABCD', '0123'):
    print(''.join(line))

print('---')