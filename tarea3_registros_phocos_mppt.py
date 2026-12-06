"""Módulo de consulta segura de registros para controlador Phocos MPPT."""

MPPT_PHOCOS = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def consultar_registro(direccion: str) -> dict | None:
    """Recupera de forma segura la metadata de un registro hexadecimal."""
    return MPPT_PHOCOS.get(direccion.strip())


def iniciar_interfaz_consulta() -> None:
    """Ejecuta la interfaz de consulta con límite de intentos."""
    intentos_maximos = 3
    print("=== CONSULTA SEGURA DE REGISTROS PHOCOS MPPT ===")
    print("Registros disponibles: 0x10, 0x11, 0x15\n")

    for intento in range(1, intentos_maximos + 1):
        direccion = input(f"[Intento {intento}/{intentos_maximos}] Dirección: ")
        info = consultar_registro(direccion)

        if info is not None:
            print(f"\n[ÉXITO] Registro {direccion.strip()}:")
            print(f" * Fuente Hardware : {info.get('hardware_source')}")
            print(f" * Límite Seguro   : {info.get('max_safe_value')}")
            print(f" * Bandera Sistema : {info.get('system_flag')}\n")
            return

        print(f"[ERROR CONTROLADO] Dirección '{direccion}' no mapeada.\n")

    print("[BLOQUEO] Límite máximo de consultas alcanzado.")


if __name__ == "__main__":
    iniciar_interfaz_consulta()
