# x = int(input("x = "))#1 masala
# y = int(input("y = "))
# sonlar = []
# for i in range(x, y):
#     if i % 2 == 0:
#         sonlar.append(i)
# print("sonlar =", sonlar)

# x = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)#2 masala
# y = x[:3] + x[-4:]
# print(y)

# x = [(10, 20, 40), (40, 50, 60), (70, 80, 90)]#3 masala
# y = []
# for i in x:
#     y.append(i[:-1] + (100,))
# print(y)


# x = input()#4 masala
# y = []
# for i in x:
#     if i != " ":
#         y.append(i)
# print(tuple(y))

# x = [[1, 2, 3], [4, 5, 6], [10, 11, 12], [7, 8, 9]]#5 masala
# y = x[0]
# for i in x:
#     if sum(i) > sum(y):
#         y = i
# print(y)

x = [1, 2, 3, 4]#6 masala
y = "emp"
z = []
for i in x:
    z.append(y + str(i))
print(z)
