def tub_son_aniqlash(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Test qilish
print(tub_son_aniqlash(25))  # False
print(tub_son_aniqlash(23))  # True
print(tub_son_aniqlash(37))  # True
print(tub_son_aniqlash(48))  # False
