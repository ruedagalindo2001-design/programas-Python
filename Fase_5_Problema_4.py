#Nombre:Yolber Emilio Rueda Galindo
#Grupo: 522
#Programa: Ingeniería electrónica
#Centro: UDR Cubara 

def mostrar_catalogo(catalogo):
  print("\n--- CATÁLOGO ACTUAL DE LA VIDEOTECA ---")
  print(f"{'TÍTULO':<28} {'AÑO':<8} {'CALIF.':<10} {'GÉNERO'}")
  print("-" * 62)

  for pelicula in catalogo:
    
    print(
        f"{pelicula[0]:<28} {pelicula[1]:<8} {pelicula[2]:<10} {pelicula[3]}"
    )

  print("-" * 62)

def contar_titulos(catalogo, umbral_calificacion, anio_limite):
  contador = 0

  for pelicula in catalogo:
    anio = pelicula[1]
    calificacion = pelicula[2]

    if calificacion >= umbral_calificacion and anio >= anio_limite:
      contador += 1
  return contador


def main():

  videoteca = [
      ["Duna: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
      ["Oppenheimer", 2023, 8.6, "Drama"],
      ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
      ["El Padrino", 1972, 9.2, "Crimen"],
      ["Spider-Man: Across", 2023, 8.7, "Animación"],
      ["Matrix", 1999, 8.7, "Acción"],
      ["Intensamente 2", 2024, 7.9, "Animación"],
      ["Avatar: El Camino del Agua", 2022, 7.6, "Aventura"],
  ]

  print("=== SISTEMA DE ANÁLISIS DE VIDEOTECA DIGITAL ===")
  mostrar_catalogo(videoteca)


  while True:
    try:
      umbral = float(
          input("\nIngrese el umbral mínimo de calificación (1.0 a 10.0): ")
      )
      if 1.0 <= umbral <= 10.0:
        break
      else:
        print("Error: La calificación debe estar entre 1.0 y 10.0.")
    except ValueError:
      print("Error: Ingrese un número válido (use punto para decimales).")


  while True:
    try:
      anio_limite = int(
          input("Ingrese el año límite de lanzamiento (ej. 2022): ")
      )
      if 1900 <= anio_limite <= 2026:
        break
      else:
        print("Error: Ingrese un año válido entre 1900 y 2026.")
    except ValueError:
      print("Error: Ingrese un número entero válido para el año.")

  total_encontrados = contar_titulos(videoteca, umbral, anio_limite)

  print("\n=== RESULTADO DEL ANÁLISIS ===")
  print(f"Criterios -> Calificación >= {umbral} y Año >= {anio_limite}")
  print(
      "Total de títulos que cumplen con ambos criterios:"
      f" {total_encontrados}"
  )


if __name__ == "__main__":
  main()