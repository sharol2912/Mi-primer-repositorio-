#Esto es un comentario de una sola linea
"""Esto es un comentario
 de varias lineas"""

#Inicializando variables
nombre="Sharol Vanesa"
edad=14
estado=True
nota=5.0

#Mostrar e contenido de las variables con la funcion print()
print(nombre)
print(edad)
print(estado)
print(nota)

#Que tipo de dato contiene cada variable.
print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#Vamos a utilizar la funcion input para recoger datos por medio del teclado.
nombre=input("¿como te llamas?")
edad=input("¿que edad tienes?")
estado=input("¿en que estado te encuentras?")
nota=input("¿cual es tu nota?")

#Para visualizar que guardamos en la variable anteriores
print("Hola," ,nombre, "un gusto conocerte")
print("Tu edad es:",edad)
print("Tu estado es:",estado)
print("Tu nota es:",nota)