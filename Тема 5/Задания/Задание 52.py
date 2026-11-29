# Решение
for n in range(2, 1000):
    b = bin(n)[2:]
    chet_palce = 0
    nechet_place = 0
    for i in range(len(b)):
        if b[i] == '1':
            if i % 2 == 0:
                chet_palce += 1
            else:
                nechet_place += 1
result = abs(chet_palce - nechet_place)
if result == 5:
    print(result)

answer = ...

#

from tests.conftest import result_register

if answer is not Ellipsis:
    print(result_register(5, 52, answer, 'ce5140df15d046a66883807d18d0264b'))
