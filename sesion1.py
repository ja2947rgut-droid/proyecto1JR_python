#Imprimir un mensaje en pantalla
print("Hola, Mundo")

#Definir una variable
nombre = "Jhon"
apellido = "Ruiz"

#Imprime la variable en una frase
print(f"Hola {nombre} {apellido}.\nBienvenido a Python");

#Condicional-Identacion
if 5 > 2:
  print("Cinco es mayor a 2!")

#Creacion multiples variables
x, y, z = "Azul", "Rojo", "Verde"
print(x)
print(y)
print(z)
print(f"{x} {y} {z}")

#Formas de print
a,b,c,d = "Universidad ", "Coperativa ", "de", " Colombia"
print("Con el simbolo +")
print(a+b+c+d)
a,b,c,d = "Universidad", "Coperativa", "de", "Colombia"
print("Con la ,")
print(a,b,c,d)
print("Con f-string")
print(f"{a} {b} {c} {d}")
