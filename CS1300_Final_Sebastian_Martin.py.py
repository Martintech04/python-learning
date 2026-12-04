for number in range(1, 21):
  if number % 2 == 0:
    print(number, "is even")
  else:
    print(number, "is odd")

n = 7
for i in range(1,11):
    print(n * i)

def squares(n):
    result = []

    for i in range(1, n + 1):
        result.append(i ** 2)

    return result

print(squares(1))
print(squares(3))
print(squares(5))
print(squares(0))
