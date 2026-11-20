# 1.- IMPLEMEMNTAR LA MATRZ USANDO LISTAS SIN LIBRERIAS EXTERNAS
matriz = [[1,2,3], [4,5,6], [7,8,9]]

def sumar_diagonal_principal (matriz, indice=0):
    # 2.- DEFINIR UN CASO BASE CLARO QUE DETENGA LA RECURSION CUANDO SE 
    # HAYAN RECORRIDO TODAS LAS FILAS 
    if indice == len(matriz):
        return 0
    # 3.- DEFINIR EL PASO RECURSIVO QUE SUME EL ELEMENTO ACTUAL DE LA DIAGONAL Y AVANCE 
    # AL SIGUIENTE INDICE 
    return matriz[indice][indice] + sumar_diagonal_principal(matriz, indice +1)
resultado = sumar_diagonal_principal(matriz)

print()
print("--- EXAMEN UNIDAD 2 ---")
print()
print (f"La suma de la diagonal principal es: {resultado}")
print()