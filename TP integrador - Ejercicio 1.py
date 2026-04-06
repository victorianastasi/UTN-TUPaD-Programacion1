# TP integrador Repetitivas-Condicionales-Secuenciales
# Ejercicio 1 - “Caja del Kiosco” 

# nombre del cliente
nombre = input("Ingrese su nombre (solo letras): ")
while not nombre.isalpha():
  nombre = input("Debe ingresar solo letras.\nVuelva a ingresar su nombre: ")

# cantidad de productos a comprar
cantidad = input("Ingrese la cantidad de productos (debe ser un número entero): ")
# Validar que sea número
while not cantidad.isdigit():
  cantidad = input("Debe ingresar un número entero.\nVuelva a ingresar la cantidad: ")

cantidad = int(cantidad)

# Validar que sea mayor a 0
while cantidad <= 0:
  cantidad = int(input("Debe ser mayor a 0.\nVuelva a ingresar la cantidad: "))
cantidad = int(cantidad)

total_sin_descuento = 0
total_con_descuento = 0

# Por cada producto:
for i in range(1, cantidad + 1):
  precio = input(f"Producto {i} - ¿Cuál es el precio? ")
  while not precio.isdigit():
    precio = input("Debe ingresar un número entero.\nVuelva a ingresar el precio: ")
    
  precio = int(precio)
  total_sin_descuento += precio

  descuento = input("¿Tiene descuento (S/N)?: ").lower()

  while descuento != "s" and descuento != "n":
    descuento = input("Debe ingresar S o N.\nVuelva a ingresar (S/N): ").lower()

  if descuento == "s":
    precio_con_desc = precio * 0.9
  else:
    precio_con_desc = precio

  total_con_descuento += precio_con_desc

# Se muestra:
ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")