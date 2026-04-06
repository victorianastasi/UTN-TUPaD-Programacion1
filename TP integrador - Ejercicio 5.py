# TP integrador Repetitivas-Condicionales-Secuenciales
# Ejercicio 5  — “Escape Room:"La Arena del Gladiador"

print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
  print("Error: Solo se permiten letras.")
  nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado = 15
daño_enemigo = 12
turno_gladiador = True

print("\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:
  if turno_gladiador:
    print("\n" + nombre, "(HP:", vida_jugador, ") vs Enemigo (HP:", vida_enemigo, ") | Pociones:", pociones)
    print("Elige accion:")
    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar")

    opcion = input("Opcion: ")
    while not opcion.isdigit() or opcion < "1" or opcion > "3":
      print("Error: Ingrese un numero valido.")
      opcion = input("Opcion: ")

    # Ataque pesado
    if opcion == "1":
      daño_final = ataque_pesado

      if vida_enemigo < 20:
        daño_final = ataque_pesado * 1.5
        print(">> ¡Golpe critico!")

      vida_enemigo -= daño_final
      print(f">> ¡Atacaste al enemigo por {daño_final} puntos de daño!")

    # Rafaga veloz
    elif opcion == "2":
      print(">> ¡Inicias una rafaga de golpes!")
      for i in range(3):
        vida_enemigo -= 5
        print("> Golpe conectado por 5 de daño")

    # Curar
    elif opcion == "3":
      if pociones > 0:
        vida_jugador += 30
        pociones -= 1
        print(">> ¡Usaste una pocion y recuperaste 30 HP!")
      else:
        print("¡No quedan pociones!")

    turno_gladiador = False

  # Turno enemigo
  else:
    if vida_enemigo > 0:
      vida_jugador -= daño_enemigo
      print(">> ¡El enemigo contraataca por 12 puntos!")
    turno_gladiador = True

# Resultado final
print("\n=== FIN DEL COMBATE ===")
if vida_jugador > 0:
  print("¡VICTORIA!", nombre, "ha ganado la batalla.")
else:
  print("DERROTA. Has caido en combate.")