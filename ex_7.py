def insertion_sort_analise(lista):
    n = len(lista)
    comparacoes = 0
    deslocamentos = 0
    
    for i in range(1, n):
        chave = lista[i]
        j = i - 1
        
        # O loop while faz a comparação e o deslocamento
        while j >= 0:
            comparacoes += 1
            if chave < lista[j]:
                lista[j + 1] = lista[j] # Desloca para a direita
                deslocamentos += 1
                j -= 1
            else:
                break # Para se achar alguém menor ou igual
        
        lista[j + 1] = chave # Encaixa a chave no "buraco"
            
    return lista, comparacoes, deslocamentos

# --- Testando os Cenários ---
testes = {
    "Quase Ordenada": [1, 2, 3, 5, 4], # Apenas o 4 está fora do lugar
    "Invertida": [5, 4, 3, 2, 1]       # Pior cenário possível
}

for nome, dados in testes.items():
    _, comp, desl = insertion_sort_analise(dados.copy())
    print(f"Cenário: {nome:15} | Comparações: {comp} | Deslocamentos: {desl}")