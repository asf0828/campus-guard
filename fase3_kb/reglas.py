
"""
Reglas de inferencia del sistema CampusGuard.

Estas reglas representan las políticas de alerta temprana
y acompañamiento pedagógico de la UMNG.
"""

REGLAS_CAMPUSGUARD = [

    # Regla 1:
    # Si el estudiante tiene promedio bajo y su ausentismo
    # supera el 40 %, se identifica riesgo académico alto.
    {
        "nombre": "R1",
        "antecedentes": [
            "promedio_bajo(estudiante_01)",
            "ausentismo_superior_40(estudiante_01,t1)"
        ],
        "conclusion": "riesgo_academico_alto(estudiante_01)"
    },

    # Regla 2:
    # Si se identifica riesgo académico alto,
    # se activa una alerta crítica.
    {
        "nombre": "R2",
        "antecedentes": [
            "riesgo_academico_alto(estudiante_01)"
        ],
        "conclusion": "alerta_critica(estudiante_01)"
    },

    # Regla 3:
    # Si se activa una alerta crítica,
    # se asigna obligatoriamente un tutor pedagógico.
    {
        "nombre": "R3",
        "antecedentes": [
            "alerta_critica(estudiante_01)"
        ],
        "conclusion": "tutor_obligatorio(estudiante_01)"
    }
]

