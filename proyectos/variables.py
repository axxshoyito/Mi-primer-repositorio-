#Esto es un comentario de una sola linea
"""Esto es un comentario de varias lineas"""


#inicializando variables
nombre = "Gabriela Alexandra Blanco Galvis"
edad = 14
estado = False
nota = 5.0

#Mostrar el contenido de las variables print ()
print(nombre)
print(edad)
print(estado)
print(nota)

#Que tipo de dato es cada variable.
print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#vamos a utlizar la función input para recoger datos por medio del teclado.
nombre = input("¿Como te llamas? ")
edad = input("¿Qué edad tienes? ")
estado = input("¿En que estado te encuentras? ")
nota = input("¿Cuál es tu nota? ")

#para visulizar que guardamos en las variables anteriores 
print("hola,",nombre,"un gusto conocerte")
print("tu edad es:",edad)
print("tu estado es:",estado)
print("tu nota es:",nota)