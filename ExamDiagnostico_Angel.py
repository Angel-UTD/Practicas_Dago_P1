#Elaborar un codigo que permita leer los datos de un trabajador, nombre, numero de horas trabajadas y sueldo por hora.
Total_N = 0
Total_P = 0
lista = []
R = 0
while R != 1:
    n= input("Ingresa el nombre del trabajador: ")
    h= int(input("Ingresa las horas trabajadas: "))
    hr= float(input("Ingresa el sueldo por hora: "))
    sn= (h * hr)
    
    total_s = 0
    if h == 10:
        total_s = sn * 1.2
        print(total_s)
    elif h == 15:
        total_s = sn * 1.3
        print(total_s)
    elif h == 20:
        total_s = sn * 1.15
        print(total_s)
    elif h >= 25:
        total_s = sn * 1.08
        print(total_s)
    else:
        print(sn)
    Total_P = Total_P + total_s 
    Total_N = Total_N + sn
    R = int(input("Deseas seguir en el programa? presiona 1 para terminar, preciona 0 para seguir "))

    lista.append(n)
    lista.append(h)
    lista.append(sn)

print(lista)
print(Total_P)
print(Total_N)
