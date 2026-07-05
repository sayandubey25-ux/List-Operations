list=['Bright', 'Champs', 1, 2, 3, 20.1]
print(list)
print(*list)
print(list[0:4])
print(list[4:])
print(list[:5])
print(list[:])
print(list[: :2])
print(list[: :-1])
for i in range(0, len(list)):
   print(list[i])
print(list[0])
print(list[5])
print(list[-2])
print(list[len(list)-1])
print(list[-4])
for i in list:
    print(i, end=" ")
print(*list)
for i in range(-1, -len(list)-1, -1):
    print((list[i]), end=" ")