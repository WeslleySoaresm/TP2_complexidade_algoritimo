class Queue:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.fila = [None] * capacidade
        self.inicio = 0
        self.fim = 0
        self.tamanho_atual = 0

    def is_full(self):
        return self.tamanho_atual == self.capacidade

    def is_empty(self):
        return self.tamanho_atual == 0

    def enqueue(self, item):
        if self.is_full():
            raise OverflowError("Queue Overflow: A fila está cheia.")
        
        self.fila[self.fim] = item
        # Cálculo do próximo índice usando aritmética modular (circular)
        self.fim = (self.fim + 1) % self.capacidade
        self.tamanho_atual += 1
        print(f"ENQUEUE: {item:3} | Início: {self.inicio} | Fim: {self.fim} | Fila: {self.fila}")

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue Underflow: A fila está vazia.")
        
        item_removido = self.fila[self.inicio]
        self.fila[self.inicio] = None # Limpeza lógica
        self.inicio = (self.inicio + 1) % self.capacidade
        self.tamanho_atual -= 1
        print(f"DEQUEUE: {item_removido:3} | Início: {self.inicio} | Fim: {self.fim} | Fila: {self.fila}")
        return item_removido
    
    
    
    # Criando fila de capacidade 3
f = Queue(3)

print("--- Inserções ---")
f.enqueue("A") # Primeiro a entrar
f.enqueue("B")
f.enqueue("C")

print("\n--- Remoção e Reuso de Espaço (Circular) ---")
f.dequeue()    # Remove "A" (O primeiro que entrou)
f.enqueue("D") # "D" entra na posição que era do "A" (fim volta pro início)

print("\n--- Esvaziando ---")
f.dequeue() # Remove "B"
f.dequeue() # Remove "C"
f.dequeue() # Remove "D"