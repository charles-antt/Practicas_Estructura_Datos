class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.sig = None
        self.ant = None

class ListaDoble:
    def __init__(self):
        self.cabeza = None

    def agregar(self, dato):
        nuevo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo
            return
        actual = self.cabeza
        while actual.sig:
            actual = actual.sig
        actual.sig = nuevo
        nuevo.ant = actual
    def mostrar(self):
            actual = self.cabeza
            elementos = []

            while actual:
                elementos.append(str(actual.dato))
                actual = actual.sig

            print(" <-> ".join(elementos))

# Uso de la lista doble
lista = ListaDoble()
lista.agregar(10)
lista.agregar(20)
lista.agregar(30)

lista.mostrar()