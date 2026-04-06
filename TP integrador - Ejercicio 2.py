# TP integrador Repetitivas-Condicionales-Secuenciales
# Ejercicio 2  — “Acceso al Campus y Menú Seguro”

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

# LOGIN (máximo 3 intentos)
while intentos < 3:
  print(f"\nIntento {intentos + 1}/3")
  usuario = input("Usuario: ")
  clave = input("Clave: ")

  if usuario == usuario_correcto and clave == clave_correcta:
    print("Acceso concedido.")
    acceso = True
    break
  else:
    print("Error: credenciales inválidas.")
    intentos += 1

# Si falla 3 veces
if not acceso:
  print("Cuenta bloqueada.")
else:
  opcion = ""
  # menu-opciones
  while opcion != "4":
    print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
    opcion = input("Elija una opción: ").strip()

    while not opcion.isdigit():
      opcion = input("Vuelva a intentarlo, ingrese un número válido.\nOpción: ").strip()

    while int(opcion) < 1 or int(opcion) > 4:
      opcion = input("Error: opción fuera de rango.\nOpción: ").strip()
      while not opcion.isdigit():
        opcion = input("Error: ingrese un número válido.\nOpción: ").strip()

    if opcion == "1":
      print("Inscripto")
    elif opcion == "2":
      nueva_clave = input("Nueva clave: ")
      #longitud
      while len(nueva_clave) < 6:
        nueva_clave = input("Error: mínimo 6 caracteres.\nVuelva a ingresar una clave nueva: ")
      #nueva_clave == confirmar
      confirmar = input("Confirmar clave: ")
      while nueva_clave != confirmar:
        print("Error: las claves no coinciden.")
        confirmar = input("Vuelva a confirmar clave: ")

      clave_correcta = nueva_clave
      print("Clave cambiada correctamente.")
    elif opcion == "3":
      print("¡Siga así!")
    elif opcion == "4":
      print("Saliendo del sistema...")
    

        
