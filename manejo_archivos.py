#1. ESCRIBIR EN UN ARCHIVO
archivo = open("datos.txt", "w")
archivo.write("Hola.\n")
archivo.write("Mi nombre es Pablo.\n")
archivo.write("Este es el modulo de Python.\n")
archivo.close()

#2. LEER EL ARCHIVO COMPLETO
archivo = open("datos.txt", "r")
contenido = archivo.read()
print("=== Contenido completo ===")
print(contenido)
archivo.close()

#3. LEER LÍNEA POR LÍNEA
archivo = open("datos.txt", "r")
print("=== Primera línea (readline) ===")
print(archivo.readline(), end="")
print("=== Resto del archivo (for) ===")
for linea in archivo:
    print(linea, end="")
archivo.close()

#4. AÑADIR CONTENIDO (MODO APPEND)
archivo = open("datos.txt", "a")
archivo.write("Cuarta línea agregada en modo append.\n")
archivo.close()

archivo = open("datos.txt", "r")
print("=== Después de append ===")
print(archivo.read())
archivo.close()

#5. ATRIBUTOS Y CIERRE
with open("datos.txt", "r") as archivo:
    print(f"Nombre: {archivo.name}")
    print(f"Cerrado: {archivo.closed}")
    print(f"Modo: {archivo.mode}")
print(f"Cerrado después del with: {archivo.closed}")
