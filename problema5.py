trabajadores = [
    ["Ana", 8, 8, 9, 8, 8],
    ["Carlos", 10, 9, 8, 9, 8],
    ["Laura", 7, 8, 7, 8, 7],
    ["Pedro", 9, 9, 9, 9, 9]
]

def clasificar_jornada(total_horas):
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

print("REPORTE SEMANAL DE HORAS TRABAJADAS\n")

for trabajador in trabajadores:
    nombre = trabajador[0]
    total_horas = sum(trabajador[1:])
    clasificacion = clasificar_jornada(total_horas)

    print(f"Nombre: {nombre}")
    print(f"Total horas: {total_horas}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 30)
