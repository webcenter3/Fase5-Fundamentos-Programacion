# Nombre del estudiante: Jorge David Daza Mejía
# Grupo: 213022B_2204
# Programa: Ingeniería Electrónica
# Curso: Fundamentos de Programación (213022)
# Código fuente: autoría propia
#
# Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario y reabastecimiento de artículos


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Determina la cantidad exacta a pedir según el stock actual y el mínimo requerido."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def main():
    # Matriz de inventario: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado USB estándar", 8, 15],
        ["ART-02", "Mouse óptico inalámbrico", 20, 12],
        ["ART-03", "Cable HDMI 2 metros", 5, 10],
        ["ART-04", "Memoria USB 32 GB", 14, 14],
        ["ART-05", "Audífonos con micrófono", 3, 9],
        ["ART-06", "Base refrigerante portátil", 11, 10]
    ]

    print("============================================================")
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("============================================================")
    print(f"{'Código':<10} {'Artículo':<30} {'Stock Act.':<12} {'Stock Mín.':<12} {'A Pedir':<10}")
    print("-" * 76)

    # Recorrer cada fila de la matriz
    for fila in inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        # Llamada a la función que aplica la lógica de negocio
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{codigo:<10} {nombre:<30} {stock_actual:<12} {stock_minimo:<12} {cantidad_pedir:<10}")

    print("============================================================")


if __name__ == "__main__":
    main()