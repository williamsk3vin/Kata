def narcissistic( value ):
    sum = 0
    pwr = len(str(value))
    val = value
    while val > 0:
        r = val % 10
        sum += (r ** pwr)
        val //= 10
    if sum == value:
        return True
    return False # Code away
