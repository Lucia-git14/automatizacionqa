#SINTÁXIS BÁSICA
"""
Tipos de datos:
str -> cadena de texto
int -> enteros
float -> decimales
bool -> true o false
"""
nombre = 'Lucia'
edad = 20
altura = 1.60
esMayorDeEdad = True

#Entrada y salida de datos
print(nombre) #Para mostrar o que salgan datos ya sea las variables que puse o cualquier cosa que escriba
#Si yo le pongo comillas a nombre, me va a mostrar el str nombre
input("Ingresa tu fruta favorita: ") #Recibe datos en str

anioDeNacimiento = input("Ingrese su año de nacimiento: ")
print(anioDeNacimiento) #En esta variable se guarda el str ya que lo obtuve mediante el input que le asigne arriba
#Pero como yo necesito que sea un dato de tipo entero hago lo siguiente:
#convertidoANumero = int(anioDeNacimiento) | Otra forma de hacerlo en la misma linea de codigo:
anioDeNacimiento = int(input("Ingrese su año de nacimiento: "))
#Si quiero saber qué tipo de dato está manejando la variable utilizo la funcion type:
print(type(anioDeNacimiento))


#Operaciones básicas
'Suma = 2+3'
'Potencia = 2**2 (2 elevado al cuadrado en este caso)'
'División = 10/5 -> el cual me devuelve del decimal '
'Division entera = 10//5 -> me devuelve la parte entera'
'resto = 4%2 -> me devuelve el resto de la division de 4/2'
#Operadores lógicos:
'resultado = 5 > 2 -> me va a devolver un dato booleano ya que estoy diciendo que 5 es mayor que 2'
'resultado = 5!=2 -> esto significa distinto a'
'resultado = 5==2 -> esto significa que tal es igual al otro'
'and/y: '
licencia = True
(edad >= True) and (licencia == True) #Esto es true, son las tablas de verdad de lógica
'or/o:'
cursarEnOtra = True
edad > 18 or cursarEnOtra #Al menos una debe ser verdadera para que la expresión en general sea verdadera
'not/negación:'
not(edad > 18 or cursarEnOtra) #Para negar toda la expresion, me devuelve lo contrario a lo que está en parentesis


#Condicionales
#if: me va a permitir ejecutar un bloque de codigo mientras se cumpla una condicion. La tabulacion es importante para que todo ese codigo lo come como condicion
puntuacion = int(input("Ingrese una nota del 0 al 10: "))  #Esta nota que ingresa me va a permitir evaluar ciertas condiciones.
#Si se sacó más de 9 tendrá un excelente, 
if puntuacion >=9:      #if va a ser la apertura de la condicion
    print("Excelente")
elif puntuacion >=8:    #elif es para repreguntar, para evaluar otra expresion que no está dentro del if. Si necesito evaluar mas de una condicion utilizo elif
    print("Bien")
else:                   #else es todo lo que no es al if,  no lleva otra condicion. 
    print("Desaprobado")

#for
#Voy a entrar en un bucle en la que recorro una cierta cantidad de veces hasta que se cumpla la condicion
#Range
#recibe tres expresiones separadas por coma
'range(stop) 10             | Me va a mostrar esa cantidad de numeros hasta que sean 10'
'range(start, stop)         | Brindo el numero que quiero que empiece y hasta donde termina'
'range(star, stop, step)    | El step va a ser cada cuando, o sea una sucesion. Es decir, que empiece en 2, termine hasta llegar al 10 y que vaya de 2 en dos'
#Ejemplo: quiero mostrar en pantalla los 10 primeros numero empezando en el 2 y que itere de 2 en 2. Pongo 21 porque como va de 2 en 2 solo me va amostrar 5 numeros
for i in range(0, 21, 2):
    print(i)

for j in range(11):
    if j == 5:
        break    #termina la ejecución cuando j llega al número que está en la quinta posicón
    print(j)

#while. Uso una variable iteradora en la que tengo que ir sumando como un contador para que no sea un bucle infinito
a = 1
while a <= 5:
    print(a)
    a = a+1
    