# TP integrador Repetitivas-Condicionales-Secuenciales
# Ejercicio 4  — “Escape Room: La Bóveda”

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
bloqueado = False

agente = input("Nombre del agente: ")
while not agente.isalpha():
  agente = input("Error. Ingrese solo letras: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado:
  print("\n--- ESTADO ---")
  print("Agente:", agente)
  print("Energia:", energia)
  print("Tiempo:", tiempo)
  print("Cerraduras abiertas:", cerraduras_abiertas)
  print("Alarma:", alarma)
  print("Codigo parcial:", codigo_parcial)

  print("\n1. Forzar cerradura")
  print("2. Hackear panel")
  print("3. Descansar")

  opcion = input("Opcion: ")
  while not opcion.isdigit() or opcion < "1" or opcion > "3":
    opcion = input("Error. Ingrese opcion 1-3: ")

  # Opcion 1: Forzar
  if opcion == "1":
    energia -= 20
    tiempo -= 2
    forzar_seguidas += 1

    if forzar_seguidas == 3:
      alarma = True
      print("La cerradura se trabo por forzar 3 veces seguidas")
    else:
      if energia < 40:
        riesgo = input("Riesgo de alarma. Elija numero 1-3: ")
        while not riesgo.isdigit() or riesgo < "1" or riesgo > "3":
          riesgo = input("Error. Elija numero 1-3: ")

        if riesgo == "3":
          alarma = True
          print("Se activo la alarma")

      if not alarma:
        cerraduras_abiertas += 1
        print("Abriste una cerradura")

  # Opcion 2: Hackear
  elif opcion == "2":
    energia -= 10
    tiempo -= 3
    forzar_seguidas = 0

    for paso in range(1, 5):
      codigo_parcial += "A"
      print("Hackeando paso", paso, "- Codigo:", codigo_parcial)

    if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
      cerraduras_abiertas += 1
      print("Hackeo exitoso: se abrio una cerradura")

  # Opcion 3: Descansar
  elif opcion == "3":
    tiempo -= 1
    forzar_seguidas = 0

    energia += 15
    if energia > 100:
      energia = 100

    if alarma:
      energia -= 10
      print("La alarma consume energia extra")

  # Regla de bloqueo
  if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
    bloqueado = True

# Final del juego
print("\n--- RESULTADO ---")

if cerraduras_abiertas == 3:
  print("VICTORIA:", agente, "abrio la boveda")
elif bloqueado:
  print("DERROTA: la boveda se bloqueo por alarma")
else:
  print("DERROTA: sin energia o sin tiempo")