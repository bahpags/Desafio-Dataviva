# Encontrar Duplicados

list = input("Insira uma lista de inteiros com um número repetido: ") # Entrada
list = list[1:len(list)-1].split(", ") # Desconsidera o primeiro e último caracteres ("[" e "]") e transforma em lista de valores (strings)

repeat = None # Variável para guardar o valor repetido

for i in list:
    for j in list[list.index(i)+1:]: # Compara um valor aos valores posteriores na lista
        if i == j: # Se o valor se repete, guarda e sai do loop
            repeat = i
            break
    
    if repeat != None: # Se o valor repetido foi encontrado, sai do loop e imprime
        break

print(repeat)