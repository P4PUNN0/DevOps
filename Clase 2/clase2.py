#Realizar un programa que solicite ala usuarios sus hobbies y al final 
# lo imprima en una lista todo junto
#tambien se le debe hacer que al ingresar los numeros en hombre te diga que no es valido y vuelva a pedir el nombre
print ("Datos del usuario:")
nombre = str(input("Ingrese su nombre: "))
while not nombre.isalpha():
    print("Error: El nombre solo puede contener letras.")
    nombre = str(input("Ingrese su nombre: "))
ingresodeHobbies = str(input("Ingrese sus hobbies separados por coma: "))
hobbies = ingresodeHobbies.split(",")
print("El nombre del usuario es: ", nombre)
print("Los hobbies del usuario son: ", hobbies)
