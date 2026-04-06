sueldo1 = int(input("Ingrese el sueldo 1: "))
sueldo2 = int(input("Ingrese el sueldo 2: "))
sueldo3 = int(input("Ingrese el sueldo 3: "))

desc1 = int(input("Ingrese el porcentaje de descuento 1: "))
desc2 = int(input("Ingrese el porcentaje de descuento 2: "))
desc3 = int(input("Ingrese el porcentaje de descuento 3: "))

neto1 = sueldo1 - (sueldo1 * desc1 / 100)
neto2 = sueldo2 - (sueldo1 * desc2 / 100)
neto3 = sueldo3 - (sueldo1 * desc3 / 100)

print("El sueldo neto 1 es de $", neto1)