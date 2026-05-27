GeneratorExit
# Matriz: [Título, Año de Lanzamiento, Calificación, Género]

videoteca = [
    ["Avatar", 2009, 8.0, "Ciencia ficción"],
    ["Avengers: Endgame", 2019, 8.4, "Acción"],
    ["Encanto", 2021, 7.3, "Animación"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Frozen", 2013, 7.4, "Animación"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
    ["Dune", 2021, 8.1, "Ciencia ficción"]
]

# Función para contar títulos que cumplen los criterios
def contar_titulos(matriz, calificacion_minima, anio_limite):
    contador = 0

    for titulo in matriz:
        # título[1] = Año
        # título[2] = Calificación

        if titulo[2] >= calificacion_minima and titulo[1] >= anio_limite:
            contador += 1

    return contador


# Valores establecidos
calificacion_minima = 8
anio_limite = 2020

# Llamado de la función
resultado = contar_titulos(videoteca, calificacion_minima, anio_limite)

# Mostrar resultado
print("Cantidad de títulos que cumplen los criterios:", resultado)
