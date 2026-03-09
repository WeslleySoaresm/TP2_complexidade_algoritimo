def primeiro_nao_repetido(texto):
    contagem = {}
    
    # Passo 1: Contar frequências - O(n)
    for char in texto:
        contagem[char] = contagem.get(char, 0) + 1
    
    # Passo 2: Encontrar o primeiro com contagem 1 - O(n)
    for char in texto:
        if contagem[char] == 1:
            return char
            
    return None # Caso todos se repitam

# Testes
print(f"Teste 'estatistica': {primeiro_nao_repetido('estatistica')}") # Deve ser 'e'
print(f"Teste 'bubulo': {primeiro_nao_repetido('bubulo')}")           # Deve ser 'l'