def primeiro_duplicado(lista_strings):
    # Hash Table para armazenar o que já foi visto
    vistos = {}
    acessos = 0
    
    for string in lista_strings:
        acessos += 1
        # Se a string já está nas chaves do dicionário, ela é a duplicada
        if string in vistos:
            print(f"DEBUG: Duplicado encontrado com {acessos} acessos.")
            return string
        
        # Caso contrário, marcamos como vista
        vistos[string] = True
        
    return None # Caso não haja duplicatas

# --- Testes ---
teste1 = ["maçã", "banana", "uva", "banana", "maçã"]
teste2 = ["python", "java", "c++", "ruby", "python"]
teste3 = ["a", "b", "c", "d", "e", "e"]

print(f"Resultado Teste 1: {primeiro_duplicado(teste1)}") # Deve retornar banana
print(f"Resultado Teste 2: {primeiro_duplicado(teste2)}") # Deve retornar python
print(f"Resultado Teste 3: {primeiro_duplicado(teste3)}") # Deve retornar e 