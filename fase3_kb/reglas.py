"""
Reglas de inferencia del sistema CampusGuard.

Estas reglas representan las políticas de alerta temprana y acompañamiento
pedagógico. Cada regla es una cláusula definida: si todos sus antecedentes son
hechos conocidos, su conclusión pasa a ser un hecho (Modus Ponens).

Proposiciones base (percepciones). Salen de los sensores del agente (registros
de asistencia, calificaciones y participación en la plataforma) y se relacionan
con el estado (r, a, c, t, b) del modelo de búsqueda:

    Promedio_Bajo           Promedio acumulado menor a 3,0 (aporta al riesgo r).
    Ausentismo_Alerta       Faltó al menos al 20 % de las sesiones del mes (a >= 2 de 8).
    Ausentismo_Critico      Faltó a más del 40 % de las sesiones del mes (a >= 4 de 8).
    Carga_Completa          Tiene matriculada la carga académica completa (c = 4).
    Baja_Participacion_LMS  Casi no ingresa ni entrega actividades en la plataforma.

Ausentismo_Alerta significa "al menos 20 %" y no "entre 20 % y 40 %". La base de
conocimiento es monótona: lo que se supo en un instante sigue siendo verdad en
los siguientes. Con esta definición, un estudiante con ausentismo crítico también
tiene ausentismo de alerta, y la base nunca queda en contradicción.

Las reglas que llevan a una alerta exigen dos señales a la vez, para que un dato
aislado no dispare una alerta de alta prioridad. Una sola señal de riesgo solo
produce seguimiento.
"""

REGLAS_CAMPUSGUARD = [
    # Regla 1: alerta temprana leve.
    # Con promedio bajo y ausentismo de alerta, el docente contacta al
    # estudiante (acción SEGUIMIENTO). No es todavía una alerta crítica.
    {
        "nombre": "R1",
        "antecedentes": ["Promedio_Bajo", "Ausentismo_Alerta"],
        "conclusion": "Seguimiento_Docente",
        "descripcion": "promedio bajo con ausentismo de alerta: el docente contacta al estudiante",
    },
    # Regla 2: alerta crítica.
    # La combinación de promedio bajo y ausentismo superior al 40 % es la
    # señal más fuerte de riesgo de abandono.
    {
        "nombre": "R2",
        "antecedentes": ["Promedio_Bajo", "Ausentismo_Critico"],
        "conclusion": "Alerta_Critica",
        "descripcion": "promedio bajo con ausentismo mayor al 40 %: riesgo alto de abandono",
    },
    # Regla 3: acompañamiento obligatorio.
    # Toda alerta crítica exige asignar un tutor pedagógico (acción TUTORIA).
    {
        "nombre": "R3",
        "antecedentes": ["Alerta_Critica"],
        "conclusion": "Tutor_Obligatorio",
        "descripcion": "toda alerta crítica exige un tutor pedagógico",
    },
    # Regla 4: revisión de carga.
    # Si hay alerta crítica y el estudiante lleva la carga completa, se evalúa
    # aplazar una asignatura (acción AJUSTE_CARGA).
    {
        "nombre": "R4",
        "antecedentes": ["Alerta_Critica", "Carga_Completa"],
        "conclusion": "Revisar_Carga",
        "descripcion": "con alerta crítica y carga completa se evalúa aplazar una asignatura",
    },
    # Regla 5: remisión a bienestar.
    # Si el estudiante deja de asistir y además se desconecta de la plataforma,
    # la causa probablemente no es académica y el caso pasa a bienestar
    # universitario (acción BIENESTAR).
    {
        "nombre": "R5",
        "antecedentes": ["Ausentismo_Critico", "Baja_Participacion_LMS"],
        "conclusion": "Notificar_Bienestar",
        "descripcion": "ausentismo crítico y desconexión de la plataforma: posible causa no académica",
    },
]
