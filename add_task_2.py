def digital_root(num):

    if num == 0:
        return 0
    if num < 0:
        return 'Число должно быть натуральным!'
    if num > 10**7:
        return 'Слишком большое число!'
    return 1 + (num - 1) % 9