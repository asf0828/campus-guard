
"""
Simulación del agente lógico CampusGuard.

Se presentan dos instantes:
t=0: estudiante con promedio bajo y ausentismo moderado.
t=1: se recibe un reporte de ausentismo superior al 40 %.

Se utilizan TELL, ASK y un motor de inferencia
basado en encadenamiento hacia adelante.
"""

# Importamos la base de conocimiento y las reglas.
from base_conocimiento import BaseConocimiento
from reglas import REGLAS_CAMPUSGUARD


def ejecutar_simulacion():
    """Ejecuta los dos escenarios de CampusGuard."""

    # Creamos el agente con su base de conocimiento y sus reglas.
    campusguard = BaseConocimiento(REGLAS_CAMPUSGUARD)

    estudiante = "estudiante_01"

    # --------------------------------------------------
    # INSTANTE T = 0
    # --------------------------------------------------

    print("=" * 55)
    print("CAMPUSGUARD - INSTANTE T=0")
    print("=" * 55)

    print("\nIngreso de información inicial mediante TELL:")

    # El estudiante presenta un promedio bajo.
    campusguard.tell(f"promedio_bajo({estudiante})")

    # El estudiante presenta ausentismo moderado.
    campusguard.tell(f"ausentismo_moderado({estudiante},t0)")

    # Consultamos si existe una alerta crítica.
    print("\nConsulta de alerta crítica:")
    alerta_t0 = campusguard.ask(f"alerta_critica({estudiante})")

    # Consultamos si se debe asignar un tutor.
    print("\nConsulta de asignación de tutor:")
    tutor_t0 = campusguard.ask(f"tutor_obligatorio({estudiante})")

    print("\nResultado del instante T=0:")
    print(f"Alerta crítica: {alerta_t0}")
    print(f"Tutor obligatorio: {tutor_t0}")

    # --------------------------------------------------
    # INSTANTE T = 1
    # --------------------------------------------------

    print("\n" + "=" * 55)
    print("CAMPUSGUARD - INSTANTE T=1")
    print("=" * 55)

    print("\nNuevo reporte recibido mediante TELL:")

    # Se recibe un reporte de ausentismo superior al 40 %.
    # El motor de inferencia ejecuta automáticamente las reglas.
    campusguard.tell(
        f"ausentismo_superior_40({estudiante},t1)"
    )

    # Consultamos la nueva conclusión obtenida por el agente.
    print("\nConsulta final de asignación de tutor:")
    tutor_t1 = campusguard.ask(f"tutor_obligatorio({estudiante})")

    print("\nResultado del instante T=1:")
    print(f"Alerta crítica: {campusguard.ask(f'alerta_critica({estudiante})')}")
    print(f"Tutor obligatorio: {tutor_t1}")

    # Mostramos los hechos que conoce finalmente el agente.
    print("\n" + "=" * 55)
    print("BASE DE CONOCIMIENTO FINAL")
    print("=" * 55)

    for hecho in sorted(campusguard.hechos):
        print(f"- {hecho}")


# Punto de entrada del programa.
if __name__ == "__main__":
    ejecutar_simulacion()

