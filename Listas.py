numeros = [1, 2, 3, 4, 5]
numeros.append(69)
numeros.pop(-1)


frutas = ["manzana", "banana", "naranja"]
#print(f"frutas {frutas[0]}") 
for fruta in frutas:
    print(f"{fruta}") 

for index, fruta in enumerate(frutas):
    print(f"La fruta : {index +1}, es: {fruta}")