"""Módulo optimizado de control angular para servomotores industriales."""

ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000
LIMITE_MAXIMO_GRADOS = 180
LIMITE_MINIMO_GRADOS = 0


def procesar_coordenadas_servo(angulos: list[float]) -> list[int]:
    """Convierte lecturas flotantes a enteros y valida límites físicos."""
    angulos_validados = [
        int(angulo)
        for angulo in angulos
        if LIMITE_MINIMO_GRADOS <= angulo <= LIMITE_MAXIMO_GRADOS
    ]
    if len(angulos_validados) != len(angulos):
        print("ALERTA TÉCNICA: Ángulo fuera de rango físico (0° - 180°).")
    return angulos_validados


if __name__ == "__main__":
    resultado = procesar_coordenadas_servo(ANGULOS_EJE_ROBOT)
    print(f"Coordenadas procesadas: {len(resultado)} muestras válidas.")
