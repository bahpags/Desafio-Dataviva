# Verificador de Palíndromo

word = input("Insira uma palavra: ") # Recebe palavra como string (diferencia maiúsculas e minúsculas)
word_backwards = word[::-1] # Cria palavra de trás para frente

print(word == word_backwards) # Compara as palavras e imprime se é um palíndromo ("True") ou não ("False")