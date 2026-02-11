# Validação de Parênteses

entry = list(input("Insira parênteses para validar: "))

# Em uma entrada válida, todo parêntesis aberto deve ser fechado, então sua quantidade de caracteres deve ser par
if len(entry) % 2 != 0:
    print("Inválido")

# Além disso, se a entrada é válida, escrevê-la de trás para frente e depois
# trocar a orientação dos parênteses não mudará seu conteúdo. Por exemplo:
# String válida: {[()]} -> }])([{ -> {[()]}
# String inválida: {[(])} -> )}]([{ -> {([)]} != {[(])}

else:
    inverted = entry[len(entry)-1::-1] # Entrada ao contrário. Exemplo: [()] -> ])([
    comparative = [] # Lista que se tornará o comparativo a entry
    for c in range(len(inverted)):
        match inverted[c]:
            # Inverte os parênteses de cada tipo e insere no comparativo
            case "(":
                comparative.append(")")
            case ")":
                comparative.append("(")
            case "[":
                comparative.append("]") # Inverte os colchetes.
            case "]":
                comparative.append("[")
            case "{":
                comparative.append("}") # Inverte as chaves. 
            case "}":
                comparative.append("{") 

    if entry == comparative:
        print("Válido")
    else:
        print("Inválido")