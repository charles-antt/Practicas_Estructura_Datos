class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None


class ArbolBST:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insertar_recursivo(self.raiz, valor)

    def _insertar_recursivo(self, actual, valor):
        if valor < actual.valor:
            if actual.izquierda is None:
                actual.izquierda = Nodo(valor)
            else:
                self._insertar_recursivo(actual.izquierda, valor)
        elif valor > actual.valor:
            if actual.derecha is None:
                actual.derecha = Nodo(valor)
            else:
                self._insertar_recursivo(actual.derecha, valor)

    def buscar(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, actual, valor):
        if actual is None:
            return False
        if valor == actual.valor:
            return True
        if valor < actual.valor:
            return self._buscar_recursivo(actual.izquierda, valor)
        return self._buscar_recursivo(actual.derecha, valor)


# Prueba con los números del ejemplo anterior
arbol = ArbolBST()
for numero in [10, 5, 15, 2, 7]:
    arbol.insertar(numero)

print("¿Existe el 7?", arbol.buscar(7))   # True
print("¿Existe el 99?", arbol.buscar(99)) # False