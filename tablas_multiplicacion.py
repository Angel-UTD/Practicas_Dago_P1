'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control
  2.- Sin funciones

'''
num = float(input("Ingresa un numero: ".upper().strip()))
multiplicacion = 1
resultado = multiplicacion * num
print(f"{num} x 1 es igual a = {resultado}")
nmultiplicacion = multiplicacion + 1
resultado = nmultiplicacion * num
print(f"{num} x 2 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num
print(f"{num} x 3 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num
print(f"{num} x 4 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num
print(f"{num} x 5 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num
print(f"{num} x 6 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num
print(f"{num} x 7 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num
print(f"{num} x 8 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num
print(f"{num} x 9 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num
print(f"{num} x 10 es igual a = {resultado}")
nmultiplicacion += 1
resultado = nmultiplicacion * num

'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- con estructuras de control
  2.- Sin funciones

'''
print("\033c")
num_2 = float(input("Ingresa un numero: ".upper().strip()))

for multi in range(1, 11):
    result2 = multi * num_2
    print(result2)

print("\033c")
num_3 = 1
while num_3 <= 10:
    result2_2 = num_3 * num_2
    print(result2_2)
    num_3+= 1

'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- sin estructuras de control
  2.- con funciones

'''

def multiplicacion(num_f, contadorf):
    multif = num_f * contadorf
    print(multif)
    contadorf+= 1
    return contadorf

contadorf = 1
num_4 = float(input("Ingresa un numero ".strip()))
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)
contadorf = multiplicacion(num_4, contadorf)


'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- con estructuras de control
  2.- con funciones

'''  
num_5 = float(input("Ingresa un numero: ".strip()))

def multiplicacion_2(n, cont):
    multif = n * cont
    print(multif)
    cont+= 1
    return cont

contadorf2 = 1
for i in range (1, 11):
    contadorf2=multiplicacion_2(num_5, contadorf2)
    
