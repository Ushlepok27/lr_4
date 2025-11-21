a = int(input("Введите число"))
s = []
for i in range(a + 1):  
    if(i <= 10):
        i *= 3
    s.append(i) 
    print(s)

