# TP integrador Repetitivas-Condicionales-Secuenciales
# Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)” 

# turnos disponibles
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = "0"

# operador
operador = input("Ingrese nombre del operador: ")
while not operador.isalpha():
  operador = input("Error. Ingrese solo letras: ")

# Menú repetitivo hasta salir
while opcion != "5":
  print("\n--- MENU ---")
  print("1. Reservar turno")
  print("2. Cancelar turno")
  print("3. Ver agenda del día")
  print("4. Ver resumen general")
  print("5. Cerrar sistema")

  opcion = input("Opcion: ")

  while not opcion.isdigit() or opcion < "1" or opcion > "5":
    opcion = input("Error. Ingrese opcion válida (1-5): ")

  # Reservar
  if opcion == "1":
    dia = input("Dia (1=Lunes, 2=Martes): ")
    while not dia.isdigit() or (dia != "1" and dia != "2"):
      dia = input("Error. Dia (1=Lunes, 2=Martes): ")

    paciente = input("Nombre del paciente: ")
    while not paciente.isalpha():
      paciente = input("Error. Ingrese solo letras: ")

    if dia == "1":
      if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
        print("Ese paciente ya tiene turno en Lunes")
      else:
        turno = 0
        if lunes1 == "":
          lunes1 = paciente
          turno = 1
        elif lunes2 == "":
          lunes2 = paciente
          turno = 2
        elif lunes3 == "":
          lunes3 = paciente
          turno = 3
        elif lunes4 == "":
          lunes4 = paciente
          turno = 4

        if turno != 0:
          print(f"Turno reservado en Lunes - turno {turno}")
        else:
          print("No hay cupos en Lunes")


    else:
      if paciente == martes1 or paciente == martes2 or paciente == martes3:
        print("Ese paciente ya tiene turno en Martes")
      else:
        turno = 0
        if martes1 == "":
          martes1 = paciente
          turno = 1
        elif martes2 == "":
          martes2 = paciente
          turno = 2
        elif martes3 == "":
          martes3 = paciente
          turno = 3

        if turno != 0:
          print(f"Turno reservado en Martes - turno {turno}")
        else:
          print("No hay cupos en Martes")

  # Cancelar
  elif opcion == "2":
    dia = input("Dia (1=Lunes, 2=Martes): ")
    while not dia.isdigit() or (dia != "1" and dia != "2"):
      dia = input("Error. Dia (1=Lunes, 2=Martes): ")

    paciente = input("Nombre del paciente a cancelar: ")
    while not paciente.isalpha():
      paciente = input("Error. Ingrese solo letras: ")

    encontrado = False

    if dia == "1":
      if lunes1 == paciente:
        lunes1 = ""
        encontrado = True
      elif lunes2 == paciente:
        lunes2 = ""
        encontrado = True
      elif lunes3 == paciente:
        lunes3 = ""
        encontrado = True
      elif lunes4 == paciente:
        lunes4 = ""
        encontrado = True
    else:
      if martes1 == paciente:
        martes1 = ""
        encontrado = True
      elif martes2 == paciente:
        martes2 = ""
        encontrado = True
      elif martes3 == paciente:
        martes3 = ""
        encontrado = True

    if encontrado:
      print("Turno cancelado")
    else:
      print("Paciente no encontrado")

  # Ver agenda del día
  elif opcion == "3":
    dia = input("Dia (1=Lunes, 2=Martes): ")
    while not dia.isdigit() or (dia != "1" and dia != "2"):
      dia = input("Error. Dia (1=Lunes, 2=Martes): ")

    if dia == "1":
      print("Agenda Lunes")
      print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
      print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
      print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
      print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
    else:
      print("Agenda Martes")
      print("Turno 1:", martes1 if martes1 != "" else "(libre)")
      print("Turno 2:", martes2 if martes2 != "" else "(libre)")
      print("Turno 3:", martes3 if martes3 != "" else "(libre)")

  # Resumen general
  elif opcion == "4":
    ocupados_lunes = 0
    ocupados_martes = 0

    if lunes1 != "":
      ocupados_lunes += 1
    if lunes2 != "":
      ocupados_lunes += 1
    if lunes3 != "":
      ocupados_lunes += 1
    if lunes4 != "":
      ocupados_lunes += 1

    if martes1 != "":
      ocupados_martes += 1
    if martes2 != "":
      ocupados_martes += 1
    if martes3 != "":
      ocupados_martes += 1

    libres_lunes = 4 - ocupados_lunes
    libres_martes = 3 - ocupados_martes

    print("Lunes -> Ocupados:", ocupados_lunes, "Libres:", libres_lunes)
    print("Martes -> Ocupados:", ocupados_martes, "Libres:", libres_martes)

    if ocupados_lunes > ocupados_martes:
      print("Dia con mas turnos: Lunes")
    elif ocupados_martes > ocupados_lunes:
      print("Dia con mas turnos: Martes")
    else:
      print("Hay empate entre ambos dias")

print("Sistema cerrado por", operador)