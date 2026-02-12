# Manipulação de Dados

entry = [ # Entrada em forma de lista de dicionários
  { "categoria": "Alimentação", "valor": 10 },
  { "categoria": "Transporte", "valor": 5 },
  { "categoria": "Alimentação", "valor": 20 },
  { "categoria": "Lazer", "valor": 50 }
]

sum = {} # Dicionário que receberá os valores somados por categoria

for transaction in range(len(entry)): # Percorre por cada transação
    if entry[transaction]["categoria"] not in sum: # Categoria não presente
        sum[entry[transaction]["categoria"]] = entry[transaction]["valor"]
    else: # Categoria presente, soma-se o valor da transação atual ao total
        sum[entry[transaction]["categoria"]] += entry[transaction]["valor"]

print(sum)