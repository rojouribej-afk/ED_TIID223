class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


def pedir_numero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Debes introducir un numero entero.")


def siguiente_nodo(actual, camino, visitados):
    if actual.izquierda is not None and id(actual.izquierda) not in visitados:
        camino.append((actual, "izquierda"))
        return actual.izquierda

    if actual.derecha is not None and id(actual.derecha) not in visitados:
        camino.append((actual, "derecha"))
        return actual.derecha

    while camino:
        padre, _ = camino.pop()
        if padre.derecha is not None and id(padre.derecha) not in visitados:
            camino.append((padre, "derecha"))
            return padre.derecha

    return None


def imprimir_arbol(nodo, nivel=0, prefijo="Raiz"):
    if nodo is not None:
        print(" " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel + 1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel + 1, "Derecha: ")


print("Creacion interactiva de un arbol binario")
raiz = Nodo(pedir_numero("Introduce el numero de la raiz: "))
actual = raiz
camino = []
visitados = {id(raiz)}

while True:
    opcion = input(
        f"Nodo actual [{actual.valor}] - Agregar (i)zquierdo, "
        "(d)derecho, (s) siguiente nodo o (t)erminar: "
    ).strip().lower()

    if opcion == "i":
        if actual.izquierda is not None:
            print("Este nodo ya tiene un nodo a la izquierda.")
        else:
            nuevo = Nodo(pedir_numero("Numero del nuevo nodo izquierdo: "))
            actual.izquierda = nuevo

    elif opcion == "d":
        if actual.derecha is not None:
            print("Este nodo ya tiene un nodo a la derecha.")
        else:
            nuevo = Nodo(pedir_numero("Numero del nuevo nodo derecho: "))
            actual.derecha = nuevo

    elif opcion == "s":
        nuevo = siguiente_nodo(actual, camino, visitados)
        if nuevo is None:
            print("No hay un siguiente nodo disponible.")
        else:
            actual = nuevo
            visitados.add(id(nuevo))

    elif opcion == "t":
        break

    else:
        print("Opcion no valida.")

print("\nArbol final:")
imprimir_arbol(raiz)