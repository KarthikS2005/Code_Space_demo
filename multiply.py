multiply = lambda a, b: a * b

table_of_2 = list(map(lambda i: multiply(2, i), range(1, 11)))
print("Values:", table_of_2)

for i in range(1, 11):
    print(f"2 x {i} = {multiply(2, i)}")