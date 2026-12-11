# Решение
from itertools import product
count = 1
for s in product('БКФЦ',repeat=5):
    if count == 239:
        print(''.join(s))
        break
    count += 1






answer = 'БЦФЦБ'

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(8, 83, answer, 'f0a551e113a7af86f780ae14e74c3ac7'))