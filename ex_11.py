def reverter_string_com_pilha(texto):
    pilha = []
    texto_revertido = ""
    
    # 1. Etapa de Empilhamento (Push) - O(N)
    for caractere in texto:
        pilha.append(caractere)
    
    # 2. Etapa de Desempilhamento (Pop) - O(N)
    # O último caractere inserido sairá primeiro
    while len(pilha) > 0:
        texto_revertido += pilha.pop()
        
    return texto_revertido

# --- Testes de Execução ---
strings_teste = ["Estrutura de Dados", "Python", "A cara rajada da jararaca"]

for s in strings_teste:
    resultado = reverter_string_com_pilha(s)
    print(f"Original: {s} | Revertida: {resultado}")