class Estacion: 
    def __init__(self, nombre):
        self.nombre = nombre
        self.sig = None # Estacion siguiente 
        self.ant = None # Estacion anterior 

class LineaMetro: 
    def __init__(self):
        self.cabeza = None 
        self.actual = None # Posicion actual del metro 

    def agregar_estacion (self, nombre):
        nueva = Estacion(nombre)
        if not self.cabeza:
            self.cabeza = nueva 
            self.actual = nueva 
            print (f"🚅 Tren iniciado en la terminal : {self.actual.nombre}")
            return

        # Recorrer hasta la ultima estación 
        temp = self.cabeza
        while temp.sig:
            temp = temp.sig

        # Conexion en ambas direcciones 
        temp.sig = nueva 
        nueva.ant = temp
        print(f"📍 Estacion Agregada: {nombre}")

    def avanzar(self):
        if self.actual and self.actual.sig:
            self.actual = self.actual.sig
            print (f" ➡️ Avanzando a: {self.actual.nombre}")
        else:
            print(f"🛑 Llegast a la estación final de la línea ")

    def retroceder(self):
        if self.actual and self.actual.ant:
            self.actual = self.actual.ant
            print(f"⬅️ Retrocediendo a: {self.actual.nombre}")
        else:
            print(f"🛑 Estás en la primera estación de la línea")

# --- Uso del Metro --- 
metro = LineaMetro()

# Crear la línea del Metro
metro.agregar_estacion("Estacion Central")
print()
metro.agregar_estacion("Estación Universidad")
print()
metro.agregar_estacion("Estacion Aeropuerto")
print()

# Mover el tren
metro.avanzar()     # Avanza a: Estacion Universidad
print()
metro.avanzar()     # Avanza a: Estacion Aeropuerto
print()
metro.avanzar()     # Avanza a: Avisa que llegó a la estación final 
print()

metro.retroceder()  # Retrodece a: Estación Universidad
print()