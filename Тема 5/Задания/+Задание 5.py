# Решение
for n in range(1, 10000):
    b = bin(n)[2:]
    inverted_b = b.replace('0', '$').replace('1', '0').replace('$', '1')
    inverted_b = inverted_b.lstrip('0')
    if inverted_b == '':
        inverted_b = '0'
    inverted_num = int(inverted_b, 2)
    result = n - inverted_num
    if result == 999:
        print(n)
        break






answer = 1011

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(5, 5, answer, '7f975a56c761db6506eca0b37ce6ec87'))