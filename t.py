a, b = map(int, input().split())
f1 = 0
f2 = 1
f = [f1, f2]
r = []
while f[-1] < b:
    fi = f[-1] + f[-2]
    f.append(fi)
    if fi >= a and fi <= b:
        r.append(fi)
if r == []:
    print('В заданном диапазоне нет чисел Фибоначчи')
else:
    print(*r)