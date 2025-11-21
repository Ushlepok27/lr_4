a = int(input("Введите число"))
i = int(0)
d = int(1)
while i <= a:
    if(i == 0):
        i = 1
    d *= i
    i +=1
print(d)