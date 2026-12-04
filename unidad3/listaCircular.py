class nodoSimple : 
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaCircularSimple:
    def __init__(self):
        self.cabeza = None

    def insertar_finnal(self,dato):
        nuevo = nodoSimple(dato)
        if not self.cabeza:
            self.cabeza = nuevo
            nuevo.siguiente = self.cabeza # Apunta a si mismo 
            return

        actual = self.cabeza
        while actual.siguiente != self.cabeza:
            actual = actual.siguiente

        actual.siguiente = nuevo
        nuevo.siguiente = self.cabeza  # Cierra el ciclo

    def mostar (self):
        if not self.cabeza: 
            print("Lista Vacia") 
            return

        elementos = []
        actual = self.cabeza
        while True:
            elementos.append(str(actual.dato))
            actual = actual.siguiente
            if actual == self.cabeza:
                break
        print()
        print (" ->".join(elementos) + " -> (vuelve a " +str(self.cabeza.dato) +")")
        print()

# Prueba de la lista ciercular 
lcs = ListaCircularSimple()
for valor  in [10,20,30]:
    lcs.insertar_finnal(valor)
lcs.mostar()

            