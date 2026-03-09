import random

def maior_unico_quadratico(lista):
    n = len(lista)
    comparacoes = 0
    maior_unico = None

    for i in range(n):
        contagem = 0
        for j in range(n):
            comparacoes += 1
            if lista[i] == lista[j]:
                contagem += 1
        
        # Se apareceu apenas uma vez, verificamos se é o maior
        if contagem == 1:
            if maior_unico is None or lista[i] > maior_unico:
                maior_unico = lista[i]
                
    return maior_unico, comparacoes





def maior_unico_hash(lista):
    frequencia = {}
    acessos = 0
    
    # Passo 1: Contar frequências - O(n)
    for num in lista:
        acessos += 1
        frequencia[num] = frequencia.get(num, 0) + 1
    
    maior_unico = None
    
    # Passo 2: Buscar o maior entre os que tem frequência 1 - O(n)
    for num, qtd in frequencia.items():
        acessos += 1
        if qtd == 1:
            if maior_unico is None or num > maior_unico:
                maior_unico = num
                
    return maior_unico, acessos




# Gerando lista de 5.000 números
lista_teste = [random.randint(1, 1000) for _ in range(5000)]

res1, comp1 = maior_unico_quadratico(lista_teste)
res2, comp2 = maior_unico_hash(lista_teste)

print(f"Quadrático -> Resultado: {res1} | Esforço: {comp1} comparações")
print(f"Hash Table -> Resultado: {res2} | Esforço: {comp2} acessos")