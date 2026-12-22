def number_pattern(n):
    if not isinstance(n, (int)):
        return 'Argument must be an integer value.'
    elif n < 1:
        return 'Argument must be an integer greater than 0.'
    pattern = ''
    for number in range(n+1):
        if number > 0:
            pattern += str(number) + ' '
        else:
            continue
    return pattern.strip()

print(number_pattern(8))
print(number_pattern(12))