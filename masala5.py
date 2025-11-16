soz1 = input("1-so'z: ").lower()
soz2 = input("2-so'z: ").lower()

if sorted(soz1) == sorted(soz2):
    print(True)
else:
    print(False)
