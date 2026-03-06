inpt = int(input("Enter a number: "))

fibonacci = [0, 1, 1]
a = 2
b = 3
c = a + b

def series(a, b):
    fibonacci.append(a)
    for i in range(int(inpt)):
        fibonacci.append(b)
        a, b = b, a + b
        if len(fibonacci) == inpt:
            break
    print(fibonacci)
series(a, b)