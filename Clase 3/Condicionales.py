#Realizar una aplicacion que si el alumno paso la materia o no, 
# para esto se necesita pedir el nombre del alumno y la nota, si 
# la nota es mayor o igual a 6 el alumno paso, sino no paso.
print("Datos del alumno:")
nombre = str(input("Ingrese el nombre del alumno: "))
while not nombre.isalpha():
    print("Error: El nombre solo puede contener letras.")
    nombre = str(input("Ingrese su nombre: "))
DevOps = int(input("Ingrese la nota del alumno en DevOps: "))
POO = int(input("Ingrese la nota del alumno en POO: "))
Ingles = int(input("Ingrese la nota del alumno en Ingles: "))
FullStack = int(input("Ingrese la nota del alumno en FullStack: "))
Redes = int(input("Ingrese la nota del alumno en Redes: "))


#Agregamos todas las notas para sacar el promedio
promedio = (DevOps + POO + Ingles + FullStack + Redes) / 5
print("El promedio del alumno", nombre, "es:", promedio)
if promedio >= 70:
    print("El alumno", nombre, "aprobo.")
else:
    print("El alumno", nombre, "está reprobado.") 

 #Mandamos un mensaje de si saca 100 en todas las materias - excelente, si saca 90 - muy bien
 # 80 - bien, 70 - Apenas aprobado.
if promedio == 100:
    print("Excelente, el alumno", nombre, "sacó 100 en todas las materias.")
elif promedio >= 90:    
    print("Muy bien, el alumno", nombre, "sacó 90 o más en todas las materias.")
elif promedio >= 80:
    print("Bien, el alumno", nombre, "sacó 80 o más en todas las materias.")
else:
    print("El alumno", nombre, "no alcanzó el promedio mínimo.")