class node:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None
        
        
        
raiz = node(1)

raiz.izquierda = node(2)
raiz.derecha = node(3)

raiz.izquierda.izquierda = node(4)
raiz.izquierda.derecha = node(5)

raiz.derecha.izquierda = node(6)
raiz.derecha.derecha = node(7)

def imprimir_arbol(nodo, nivel=0, prefijo="Raiz"):
    if nodo is not None:
        print(" "* nivel + prefijo + str (nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel +1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel +1, "Derecha: ")
        
imprimir_arbol(raiz)
