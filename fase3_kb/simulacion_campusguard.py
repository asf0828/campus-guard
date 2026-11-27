"""
Simulación del agente lógico CampusGuard.

Se presentan dos instantes para un mismo estudiante:

t=0: promedio bajo, ausentismo de alerta (al menos 20 %) y carga completa.
     Solo se dispara R1: hay seguimiento docente, pero no alerta crítica.
t=1: llega el reporte de ausentismo superior al 40 %.
     Se encadenan R2, R3 y R4: alerta crítica, tutor obligatorio y revisión
     de carga. R5 no se dispara porque el estudiante sigue participando en
     la plataforma.

Se utilizan TELL, ASK y un motor de inferencia basado en encadenamiento
hacia adelante. Ejecutar desde la raíz del repositorio:

    python fase3_kb/simulacion_campusguard.py
"""

# Importamos la base de conocimiento y las reglas.
from base_conocimiento import BaseConocimiento
from reglas import REGLAS_CAMPUSGUARD


def ejecutar_simulacion():
    """Ejecuta los dos instantes de CampusGuard y muestra la traza de inferencia."""

    # Creamos el agente con su base de conocimiento y sus reglas.
    campusguard = BaseConocimiento(REGLAS_CAMPUSGUARD)

    # --------------------------------------------------
    # INSTANTE T = 0
    # --------------------------------------------------

    print("=" * 55)
    print("CAMPUSGUARD - INSTANTE T=0")
    print("=" * 55)

    print("\nIngreso de percepciones mediante TELL:")

    # Calificaciones: el promedio acumulado está por debajo de 3,0.
    campusguard.tell("Promedio_Bajo")

    # Asistencia: faltó a 2 de 8 sesiones del mes (25 %).
    # Es ausentismo de alerta, todavía no crítico.
    campusguard.tell("Ausentismo_Alerta")

    # Registro académico: tiene la carga completa matriculada.
    campusguard.tell("Carga_Completa")

    # Consultamos qué acciones están justificadas en este instante.
    print("\nConsultas del agente:")
    seguimiento_t0 = campusguard.ask("Seguimiento_Docente")
    alerta_t0 = campusguard.ask("Alerta_Critica")
    tutor_t0 = campusguard.ask("Tutor_Obligatorio")

    print("\nResultado del instante T=0:")
    print(f"Seguimiento docente: {seguimiento_t0}")
    print(f"Alerta crítica:      {alerta_t0}")
    print(f"Tutor obligatorio:   {tutor_t0}")

    # --------------------------------------------------
    # INSTANTE T = 1
    # --------------------------------------------------

    print("\n" + "=" * 55)
    print("CAMPUSGUARD - INSTANTE T=1")
    print("=" * 55)

    print("\nNuevo reporte recibido mediante TELL:")

    # Asistencia: ahora faltó a 4 de 8 sesiones (50 %), más del 40 %.
    # Al incorporar el hecho, el motor de inferencia encadena las reglas.
    campusguard.tell("Ausentismo_Critico")

    # Consultamos de nuevo las acciones del agente.
    print("\nConsultas del agente:")
    alerta_t1 = campusguard.ask("Alerta_Critica")
    tutor_t1 = campusguard.ask("Tutor_Obligatorio")
    carga_t1 = campusguard.ask("Revisar_Carga")
    bienestar_t1 = campusguard.ask("Notificar_Bienestar")

    print("\nResultado del instante T=1:")
    print(f"Alerta crítica:      {alerta_t1}")
    print(f"Tutor obligatorio:   {tutor_t1}")
    print(f"Revisar carga:       {carga_t1}")
    print(f"Notificar bienestar: {bienestar_t1}  (falta Baja_Participacion_LMS)")

    # Mostramos los hechos que conoce finalmente el agente.
    print("\n" + "=" * 55)
    print("BASE DE CONOCIMIENTO FINAL")
    print("=" * 55)

    for hecho in sorted(campusguard.hechos):
        print(f"- {hecho}")


# Punto de entrada del programa.
if __name__ == "__main__":
    ejecutar_simulacion()
