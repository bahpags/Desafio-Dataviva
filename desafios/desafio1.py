# O Clássico FizzBuzz

for n in range (1, 101): # Considera intervalo de 1 a 100
    if n % 3 == 0: # n é múltiplo de 3?
        if n % 5 == 0: # n é múltiplo de 3 e 5?
            print("FizzBuzz")
        print("Fizz") # n é múltiplo de 3 e não de 5

    elif n % 5 == 0: # n é múltiplo apenas de 5?
        print("Buzz")

    else: # n não é múltiplo de 3 nem 5
        print(n)
    