""" 
Tipo de Estructura:

Lista, Tuples, Diccionarios, Colecciones (Set, Collections)
Tablas Hash, GraphQL


"""
# List
my_list = [1, 2, 3, 4, 5]

my_list[0]

# Tuples
my_tuple = (1, 2, 3, 4, 5)

my_tuple[3]

# Dict
my_dict = {"a": 1, "b": 2, "c": 1}

my_dict["c"]

# Set
my_set = { 1, 2, 3, 4, 5 }


# Table Hash 

my_hash = {
    "config": {
        "host": "",
        "port": "",
        "user": "",
        "pass": ""
    }
}

my_hash["config"]["host"]
my_hash["config"]["pass"]

# Stack
my_stack = [1, 2, 3, 4, 5] # FILO o LIFO (Last In First Out)

# Queue
my_queue = [1, 2, 3, 4, 5] # FIFO (First In First Out)

# Ejemplo de Clase para manejar una cola
class Queue():
    def __init__(self):
        self.lista = []

    def items(self):
        print(self.lista)

    def enqueue(self, valor):
        self.lista.append(valor)

    def dequeue(self):
        if len(self.lista) != 0:
            self.lista.pop(0)
        else: 
            print("no hay elementos en la cola")

q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)

q.items()

q.dequeue()

q.items()