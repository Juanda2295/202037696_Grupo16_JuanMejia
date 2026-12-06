"""Módulo de monitoreo y protección jerárquica de baterías (Sensor INA219)."""

import random
import time

VOLTAJE_CRITICO_MAX = 30.0
VOLTAJE_DESCARGA_MIN = 21.0
VOLTAJE_FLOTACION_MAX = 27.5


def obtener_lectura_ina219() -> float:
    """Simula la lectura del bus de voltaje del sensor INA219 vía I2C."""
    return round(random.uniform(19.0, 31.0), 2)


def abrir_circuito_principal() -> None:
    """Dispara el fusible o relé principal por sobretensión crítica."""
    print(" -> ACCIÓN HARDWARE: Fusible principal abierto.")


def activar_corte_baja() -> None:
    """Desconecta cargas no prioritarias por descarga profunda."""
    print(" -> ACCIÓN HARDWARE: Corte de baja tensión activado.")


def establecer_modo_flotacion() -> None:
    """Mantiene el banco de baterías en operación nominal segura."""
    print(" -> ESTADO HARDWARE: Operación nominal en flotación.")


def activar_disipador_termico() -> None:
    """Enciende el sistema de enfriamiento por saturación térmica."""
    print(" -> ACCIÓN HARDWARE: Disipador térmico activado.")


def ejecutar_monitoreo(ciclos_maximos: int = 5) -> None:
    """Ejecuta el lazo de control jerárquico sobre el banco de baterías."""
    chequeo_baterias = True
    iteracion = 0
    print("=== INICIANDO MONITOREO DE BATERÍAS (INA219) ===")

    while chequeo_baterias and iteracion < ciclos_maximos:
        iteracion += 1
        voltios = obtener_lectura_ina219()
        print(f"\n[Muestra {iteracion} | INA219]: {voltios:.2f} V")

        if voltios > VOLTAJE_CRITICO_MAX:
            print(" -> PELIGRO: Sobretensión extrema detectada.")
            abrir_circuito_principal()
            chequeo_baterias = False
        elif voltios < VOLTAJE_DESCARGA_MIN:
            print(" -> ALERTA: Descarga profunda detectada.")
            activar_corte_baja()
        elif VOLTAJE_DESCARGA_MIN <= voltios <= VOLTAJE_FLOTACION_MAX:
            establecer_modo_flotacion()
        else:
            print(" -> ALERTA: Banco saturado por sobretemperatura.")
            activar_disipador_termico()

        time.sleep(0.5)


if __name__ == "__main__":
    ejecutar_monitoreo()
