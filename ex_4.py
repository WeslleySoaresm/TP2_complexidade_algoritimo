def encontrar_letra_ausente(texto):
    # 1. Definimos o alfabeto e a estrutura de presença
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    letras_presentes = {}
    
    # 2. Normalização e Marcação - O(N)
    for caractere in texto.lower():
        if 'a' <= caractere <= 'z':
            letras_presentes[caractere] = True
            
    # 3. Identificação do Ausente - O(1) (pois o alfabeto é fixo em 26)
    ausentes = []
    for letra in alfabeto:
        if letra not in letras_presentes:
            ausentes.append(letra)
            
    return ausentes

# --- Teste ---
frase = "The quick brown fox jumps over the dog" 
# Esta frase é um quase-pangrama, falta a letra 's' e 'l' (dependendo da versão)
# Vamos testar com uma frase que falta apenas o 'z'
teste = "Abcdefghijklmnopqrstuvwxy" 

resultado = encontrar_letra_ausente(teste)
print(f"Letras ausentes: {resultado}")