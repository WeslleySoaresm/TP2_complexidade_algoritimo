# --- Teste com Grandes Volumes ---
import random

def intersecao_linear(array_a, array_b):
    hash_table = {}
    intersecao = []
    acessos = 0 # Para medirmos a eficiência
    
    # Etapa 1: Popular a Hash Table com o primeiro array - O(N)
    for elemento in array_a:
        hash_table[elemento] = True
        acessos += 1
        
    # Etapa 2: Verificar elementos do segundo array - O(M)
    for elemento in array_b:
        acessos += 1
        # A busca na hash table é instantânea O(1)
        if elemento in hash_table:
            intersecao.append(elemento)
            # Opcional: remover da hash para evitar duplicatas na interseção
            del hash_table[elemento] 
            
    return intersecao, acessos



# Criando dois arrays de 10.000 elementos cada
lista_1 = random.sample(range(1, 50000), 10000)
lista_2 = random.sample(range(1, 50000), 10000)

resultado, total_acessos = intersecao_linear(lista_1, lista_2)

print(f"Tamanho da Interseção: {len(resultado)}")
print(f"Total de elementos processados: {len(lista_1) + len(lista_2)}")
print(f"Total de acessos à estrutura: {total_acessos}")