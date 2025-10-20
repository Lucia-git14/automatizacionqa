mi_lista = ["Argentina",200,True]

#Para recorrer toda la lista:
for i in mi_lista:
    print(i)

#Funciones-> bloque de codigo reutilizable para todo el programa
#sintáxis:
#con f puedo concatenar lineas de texto
def saludo(nombre):   #lo que está dentro es el parámetro
    print(f"Hola {nombre}") #Con las llaves le digo a 'f' que eso es una variable y no un str

#llamo a la función:
saludo(nombre = input("Ingrese un nombre: ")) #lo que está dentro es el argumento

#Cuando utilizo return, no va a salir nada en pantalla pero si está retornando un valor:
#def saludo(nombre):
#   return f"Hola {nombre}"
#   print(saludo("Nati"))  -> así lo escribo para que imprima la funcion


#Modularizar con funciones o funciones anidadas:
def sumar(a,b):
    return a+b

def calculadora_simple(operacion,a,b):
    if operacion=='sumar':
        return sumar(a,b)
    else:
        return 'Operación no válida'
    
print(calculadora_simple("sumar",1,3))  #esto es hardcodear


#Manejo de excepciones:

try:
    resultado = 10/0
except ZeroDivisionError as e:
    e = 'No se puede dividir por cero'
    print(f'Error: {e}')

try:
    numero = int('abc')   #El error sería que abc no es entero, si yo pusiera '123', no me imprime nada ya que no hay errores
except ValueError as e:
    print(f'Error: {e}')


persona = {
   "nombre" : "Jaime",
   "edad" : 34
 }

try:
    print(persona['documento'])
except KeyError as e:
    print(f'Error: {e}') #o tambien es mejor poner print('La clave no existe')