#'Estructura de datos'
#listas []
mi_lista = ["Argentina", 200, True] #una variable y adentro los datos. Las posiciones empiezan desde cero
print(mi_lista[0])
#añadir un elemento a la lista:
mi_lista.append(500)

#eliminar un elemento de mi lista:
#mi_lista.remove(elemento)

#para insertar un elemento en cierta posicion de la lista:
mi_lista.insert(1,"Hola")

print(mi_lista)
#tuplas () -> es inmutable, o sea, no cambia nada, no se pueden modificar los datos
mi_tupla = ('Azul', 200)
print(mi_tupla[1])

#diccionarios {} -> tiene claves que les asigno valores
persona = {
   "nombre" : "Jaime",
   "apellido" : "Gonzales",
   "edad" : 34
 }
print(persona["apellido"])
#Si quiero acceder a todas las claves:
print(persona.keys())
#Si quiero acceder al valor de cada clave:
print(persona.values())
#Para acceder a todo:
print(persona.items())