import random

mi_diccionario = {
    "nombre": "Juan",
    "apellido": "Pérez",
    "edad": 30,
    "ciudad": "Madrid"}

'''
mi_diccionario["nombre"] = random.choice(["Juan", "María", "Pedro", "Ana"])
mi_diccionario.update({"numeros": [1, 2, 3, 4, 5]})
print("Nombre:", mi_diccionario["nombre"])
print(mi_diccionario["numeros"])  # Imprime la lista de números'''

for clave in mi_diccionario:
    print(f"clave: {clave}, valor: {mi_diccionario[clave]}")