# Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 4 - Videoteca digital

# Matriz de datos de la videoteca digital
# Título, año de lanzamiento, calificación y género

videoteca = [
    ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ["Dune", 2021, 8.0, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Encanto", 2021, 7.5, "Animación"],
    ["Soul", 2020, 8.0, "Animación"],
    ["Joker", 2019, 8.4, "Drama"],
    ["The Batman", 2022, 7.8, "Acción"]
]

# Definición de los criterios de selección
CALIFICACION_MINIMA = 8.0
ANIO_LIMITE = 2020

# Función para contar los títulos que cumplen los criterios
def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0

    # Recorrer cada título de la matriz
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]

        # Verificar el cumplimiento de ambas condiciones
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador = contador + 1

    # Retornar la cantidad de títulos contabilizados
    return contador

# Llamar a la función
total = contar_titulos(
    videoteca, CALIFICACION_MINIMA, ANIO_LIMITE
)

# Mostrar el resultado final
print("Total de títulos que cumplen con ambos criterios:", total)
