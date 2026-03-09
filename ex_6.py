def selection_sort_analise(lista):
    n = len(lista)
    comparacoes = 0
    trocas = 0
    
    for i in range(n):
        # 1. Assumimos que o primeiro item do trecho não ordenado é o menor
        min_idx = i
        
        # 2. Laço interno para buscar o menor elemento no restante da lista
        for j in range(i + 1, n):
            comparacoes += 1
            if lista[j] < lista[min_idx]:
                min_idx = j
        
        # 3. Se encontramos um novo menor, fazemos a troca
        if min_idx != i:
            lista[i], lista[min_idx] = lista[min_idx], lista[i]
            trocas += 1
            
    return lista, comparacoes, trocas

# --- Testando em Diferentes Estados ---
listas_teste = {
    "Aleatória": [64, 25, 12, 22, 11],
    "Ordenada": [11, 12, 22, 25, 64],
    "Inversa": [64, 25, 22, 12, 11]
}

for nome, dados in listas_teste.items():
    _, comp, troc = selection_sort_analise(dados.copy())
    print(f"Estado: {nome:10} | Comparações: {comp} | Trocas: {troc}")