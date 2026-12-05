def monitorear_ina219():
    voltios = 24.0
    chequeo_baterias = True
    lecturas = 0

    while chequeo_baterias and lecturas < 10:
        if voltios > 30:
            print("PELIGRO: Sobretension extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21:
            print("Proteccion: Desconexion de carga por descarga")
            voltios += 1.0
        elif 21 <= voltios <= 27.5:
            print("Proteccion: Sistema operativo en flotacion")
            voltios += 0.2
        else:
            print("Proteccion: Disipador termico activado")
            voltios -= 1.5

        lecturas += 1

    print("Monitoreo finalizado.")


def mapear_registros_sdm630():
    registros_sdm630 = {
        "voltaje_L1": {
            "registro": "0x00",
            "phase": "L1",
            "data_format": "Float32",
            "alarm_threshold": None
        },
        "corriente_L1": {
            "registro": "0x06",
            "phase": "L1",
            "data_format": "Float32",
            "alarm_threshold": None
        },
        "frecuencia": {
            "registro": "0x46",
            "phase": "Sistema",
            "data_format": "Float32",
            "alarm_threshold": 52.0
        }
    }

    print("MAPEO DE REGISTROS - SENSOR SDM630")
    print("----------------------------------")

    for variable, datos in registros_sdm630.items():
        print("Variable:", variable)
        print("Registro:", datos["registro"])
        print("Fase:", datos["phase"])
        print("Formato:", datos["data_format"])
        print("Umbral de alarma:", datos["alarm_threshold"])
        print("----------------------------------")

    print("Verificacion del mapeo finalizada.")


def controlar_autoclave():
    temperatura = 100
    sistema_activo = True

    for ciclo in range(20):
        if temperatura > 130:
            print("ALERTA CRÍTICA: Parada de emergencia")
            sistema_activo = False
            break
        elif temperatura < 115:
            print("Estado: Calentando autoclave")
            temperatura += 2
        elif 115 <= temperatura <= 121:
            print("Estado: Fase estable de esterilización")
        else:
            print("Estado: Enfriamiento activo")
            temperatura -= 3

        print("Temperatura actual:", temperatura)


def consultar_modbus_tuf():
    modbus_tuf = {
        "0x01": {
            "unit": "m3/h",
            "multiplier": 0.1,
            "modbus_type": "Holding"
        },
        "0x03": {
            "unit": "m/s",
            "multiplier": 0.01,
            "modbus_type": "Input"
        },
        "0x09": {
            "unit": "m3",
            "multiplier": 1.0,
            "modbus_type": "Holding"
        }
    }

    max_consultas = 3
    consulta = 0

    while consulta < max_consultas:
        direccion = input(
            "\nIngrese la dirección hexadecimal del registro "
            "(0x01, 0x03 o 0x09): "
        ).strip().lower()

        registro = modbus_tuf.get(direccion)

        if registro is not None:
            print("\n--- REGISTRO ENCONTRADO ---")
            print(f"Dirección: {direccion}")
            print(f"Unidad: {registro.get('unit')}")
            print(f"Multiplicador: {registro.get('multiplier')}")
            print(f"Tipo Modbus: {registro.get('modbus_type')}")
        else:
            print("\nRegistro no encontrado.")
            print("Verifique la dirección ingresada.")

        consulta += 1

    print("\nFin de las consultas.")


if __name__ == "__main__":
    print("=== MÓDULO 1: SENSOR INA219 ===")
    monitorear_ina219()
    print("\n=== MÓDULO 2: SENSOR SDM630 ===")
    mapear_registros_sdm630()
    print("\n=== MÓDULO 3: CONTROL DE AUTOCLAVE ===")
    controlar_autoclave()
    print("\n=== MÓDULO 4: CONSULTA MODBUS TUF ===")
    consultar_modbus_tuf()