# VoltGuard EC: Auditoría de Consumo Eléctrico y Prevención de Sobrecargas Residenciales

- **Nombre del proyecto:** VoltGuard EC (Integración de las 4 Unidades: El impacto de las nuevas tecnologías en la sociedad)
- **Integrantes:** Jhonathan Hernán Mecías Rosero, Pamela Guerrero Farinango
- **Fecha:** 13 de diciembre de 2026
- **Asignatura:** Lógica de Programación
- **Presentación del proyecto (Canva):** [Ver presentación en Canva](https://canva.link/gftod1kddpxlx7t)

## Objetivo del sistema
Desarrollar una solución informática estructurada en Python que permita a los hogares ecuatorianos calcular su proyección de consumo mensual en kilovatios-hora (kWh), estimar el valor de su planilla eléctrica según bandas tarifarias regionales (Tarifa Dignidad vs. tarifa estándar) y detectar riesgos de sobrecarga simultánea en circuitos residenciales de 110V.

## Descripción de funcionalidades
1. **Registro y validación de cargas domésticas:** Captura el nombre, potencia nominal (Watts) y horas diarias de uso de múltiples electrodomésticos, aplicando controles contra entradas inválidas o fuera de rango.
2. **Cálculo tarifario regional:** Aplica reglas condicionales para diferenciar el límite de subsidio de la Tarifa Dignidad (130 kWh en Sierra/Oriente/Galápagos y 110 kWh en Costa) frente al cobro escalonado por excedente.
3. **Identificación de patrones críticos de consumo:** Calcula el porcentaje de incidencia de cada aparato sobre la factura total para detectar qué equipo dispara el gasto mensual.
4. **Simulación de seguridad térmica en brekers:** Determina la corriente total ($I = P / V$) para alertar si el encendido simultáneo supera la capacidad estándar de 20 Amperios.
5. **Trazabilidad mediante persistencia de datos:** Registra cada auditoría con fecha y hora en un archivo de texto local (`datos/historial_simulaciones.txt`) para consultas posteriores.
