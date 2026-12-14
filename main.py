# Proyecto Integrador: VoltGuard EC
# Asignatura: Lógica de Programación (UIDE)
# Autor: Jhonathan Hernán Mecías Rosero

import os
from datetime import datetime

VOLTAJE_NOMINAL = 110.0
CAPACIDAD_BREKER_AMP = 20.0
TARIFA_SUBSIDIADA = 0.04
TARIFA_EXCEDENTE = 0.095


def mostrar_encabezado():
    print("\n" + "=" * 64)
    print("   VOLTGUARD EC | AUDITORÍA ENERGÉTICA Y SEGURIDAD ELÉCTRICA")
    print("=" * 64)


def leer_numero_positivo(mensaje):
    while True:
        dato = input(mensaje).strip()
        try:
            numero = float(dato)
            if numero > 0:
                return numero
            print("  [Error] Debe ingresar un valor mayor a 0.")
        except ValueError:
            print("  [Error] Entrada inválida. Ingrese únicamente valores numéricos.")


def registrar_electrodomesticos():
    lista_equipos = []
    print("\n--- MÓDULO 1: REGISTRO DE ELECTRODOMÉSTICOS ---")

    while True:
        nombre = input("\nNombre del aparato (ej. Refrigeradora, Ducha, Laptop): ").strip()
        if not nombre:
            print("  [Error] El nombre del equipo no puede quedar vacío.")
            continue

        watts = leer_numero_positivo("Potencia del equipo en Watts (W): ")
        horas = leer_numero_positivo("Horas de uso promedio al día (0.1 - 24): ")

        while horas > 24:
            print("  [Error] El uso diario no puede superar las 24 horas.")
            horas = leer_numero_positivo("Horas de uso promedio al día (0.1 - 24): ")

        corriente_amp = watts / VOLTAJE_NOMINAL
        consumo_kwh = (watts * horas * 30) / 1000

        lista_equipos.append({
            "nombre": nombre,
            "watts": watts,
            "horas": horas,
            "amperios": round(corriente_amp, 2),
            "kwh": round(consumo_kwh, 2)
        })

        opcion = input("¿Desea registrar otro electrodoméstico? (s/n): ").strip().lower()
        if opcion != "s":
            break

    return lista_equipos


def evaluar_sistema(equipos, region):
    total_kwh = 0.0
    corriente_simultanea = 0.0
    equipo_critico = equipos[0]

    print("\n" + "-" * 64)
    print(f"{'EQUIPO':<22} | {'POTENCIA':<10} | {'CORRIENTE':<10} | {'CONSUMO/MES':<12}")
    print("-" * 64)

    for eq in equipos:
        total_kwh += eq["kwh"]
        corriente_simultanea += eq["amperios"]
        if eq["kwh"] > equipo_critico["kwh"]:
            equipo_critico = eq

        print(f"{eq['nombre']:<22} | {eq['watts']:<8} W | {eq['amperios']:<8} A | {eq['kwh']:<9} kWh")

    print("-" * 64)

    tope_subsidio = 130.0 if region == "1" else 110.0

    if total_kwh <= tope_subsidio:
        valor_planilla = total_kwh * TARIFA_SUBSIDIADA
        detalle_tarifa = f"Dentro de Tarifa Dignidad (hasta {tope_subsidio} kWh)"
    else:
        kwh_extra = total_kwh - tope_subsidio
        valor_planilla = (tope_subsidio * TARIFA_SUBSIDIADA) + (kwh_extra * TARIFA_EXCEDENTE)
        detalle_tarifa = f"Excede límite de {tope_subsidio} kWh (Tarifa escalonada)"

    if corriente_simultanea > CAPACIDAD_BREKER_AMP:
        estado_red = (
            f"PELIGRO DE SOBRECARGA: Carga simultánea de {round(corriente_simultanea, 2)} A "
            f"supera el breker principal de {CAPACIDAD_BREKER_AMP} A."
        )
    elif corriente_simultanea >= CAPACIDAD_BREKER_AMP * 0.8:
        estado_red = (
            f"PRECAUCIÓN: Carga simultánea al {round((corriente_simultanea/CAPACIDAD_BREKER_AMP)*100)}% "
            f"({round(corriente_simultanea, 2)} A). No encender cargas altas a la vez."
        )
    else:
        estado_red = (
            f"CIRCUITO SEGURO: Demanda simultánea de {round(corriente_simultanea, 2)} A "
            f"dentro del rango nominal."
        )

    porcentaje_critico = round((equipo_critico["kwh"] / total_kwh) * 100, 1)

    return {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_kwh": round(total_kwh, 2),
        "costo_usd": round(valor_planilla, 2),
        "detalle_tarifa": detalle_tarifa,
        "equipo_critico": equipo_critico["nombre"],
        "porcentaje_critico": porcentaje_critico,
        "estado_red": estado_red
    }


def mostrar_diagnostico(diagnostico):
    print("\n=== RESULTADOS DE AUDITORÍA ENERGÉTICA ===")
    print(f"• Consumo Mensual Estimado : {diagnostico['total_kwh']} kWh")
    print(f"• Valor Planilla Proyectada: ${diagnostico['costo_usd']} USD")
    print(f"• Régimen Tarifario        : {diagnostico['detalle_tarifa']}")
    print(f"• Mayor Consumidor         : {diagnostico['equipo_critico']} "
          f"({diagnostico['porcentaje_critico']}% del total)")
    print(f"• Seguridad del Circuito   : {diagnostico['estado_red']}")
    print("=" * 64)


def guardar_registro(diagnostico):
    os.makedirs("datos", exist_ok=True)
    ruta_archivo = os.path.join("datos", "historial_simulaciones.txt")
    with open(ruta_archivo, "a", encoding="utf-8") as f:
        f.write(
            f"[{diagnostico['fecha']}] {diagnostico['total_kwh']} kWh | "
            f"${diagnostico['costo_usd']} USD | Crítico: {diagnostico['equipo_critico']} | "
            f"{diagnostico['estado_red']}\n"
        )
    print("\n[OK] Auditoría almacenada en 'datos/historial_simulaciones.txt'.")


def ejecutar_programa():
    equipos = []
    while True:
        mostrar_encabezado()
        print("1. Registrar electrodomésticos del hogar")
        print("2. Ejecutar auditoría de consumo y seguridad eléctrica")
        print("3. Consultar historial de auditorías")
        print("4. Salir")

        seleccion = input("\nElija una opción [1-4]: ").strip()

        if seleccion == "1":
            equipos = registrar_electrodomesticos()
        elif seleccion == "2":
            if not equipos:
                print("\n[Aviso] Primero debe registrar equipos en la Opción 1.")
                continue
            print("\nRegión tarifaria del suministro:")
            print("1. Sierra / Oriente / Galápagos (Subsidio hasta 130 kWh)")
            print("2. Costa (Subsidio hasta 110 kWh)")
            region = input("Seleccione [1 o 2]: ").strip()
            if region not in ("1", "2"):
                print("\n[Aviso] Región no válida. Se aplicará tarifa Costa (2) por defecto.")
                region = "2"

            diagnostico = evaluar_sistema(equipos, region)
            mostrar_diagnostico(diagnostico)
            guardar_registro(diagnostico)
        elif seleccion == "3":
            ruta_archivo = os.path.join("datos", "historial_simulaciones.txt")
            if os.path.exists(ruta_archivo):
                print("\n--- HISTORIAL DE SIMULACIONES ---")
                with open(ruta_archivo, "r", encoding="utf-8") as f:
                    print(f.read())
            else:
                print("\n[Aviso] No existen registros previos.")
        elif seleccion == "4":
            print("\nFinalizando VoltGuard EC. Hasta pronto.")
            break
        else:
            print("\n[Error] Opción incorrecta. Seleccione entre 1 y 4.")


if __name__ == "__main__":
    ejecutar_programa()
