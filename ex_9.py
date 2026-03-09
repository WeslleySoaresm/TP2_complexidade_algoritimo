class Stack:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.pilha = [None] * capacidade  # Alocação fixa (contiguidade)
        self.topo = -1  # Índice do último elemento inserido

    def is_full(self):
        return self.topo == self.capacidade - 1

    def is_empty(self):
        return self.topo == -1

    def push(self, item):
        if self.is_full():
            # Tratamento de Overflow
            raise OverflowError("Stack Overflow: A pilha atingiu sua capacidade máxima.")
        
        self.topo += 1
        self.pilha[self.topo] = item
        print(f"PUSH: {item} | Estado Atual: {self.get_state()}")

    def pop(self):
        if self.is_empty():
            # Tratamento de Underflow
            raise IndexError("Stack Underflow: Tentativa de remover de uma pilha vazia.")
        
        item_removido = self.pilha[self.topo]
        self.pilha[self.topo] = None  # Limpeza lógica
        self.topo -= 1
        print(f"POP: {item_removido}  | Estado Atual: {self.get_state()}")
        return item_removido

    def get_state(self):
        # Retorna apenas a parte ocupada da pilha para visualização
        return self.pilha[:self.topo + 1]
    
    
    
    
    # Criando uma pilha com capacidade para 3 elementos
minha_pilha = Stack(3)

print("--- Iniciando Operações ---")
try:
    minha_pilha.push("A")
    minha_pilha.push("B")
    minha_pilha.push("C")
    
    # Tentativa de causar Overflow
    print("\nTentando forçar Overflow...")
    minha_pilha.push("D") 
    
except OverflowError as e:
    print(f"Erro capturado: {e}")

print("\n--- Esvaziando a Pilha ---")
try:
    minha_pilha.pop()
    minha_pilha.pop()
    minha_pilha.pop()
    
    # Tentativa de causar Underflow
    print("\nTentando forçar Underflow...")
    minha_pilha.pop()
    
except IndexError as e:
    print(f"Erro capturado: {e}")