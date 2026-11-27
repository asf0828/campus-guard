class BaseConocimiento:
    """
    Base de conocimiento de CampusGuard.
    Almacena hechos y permite realizar inferencias
    mediante reglas de Modus Ponens.
    """

    def __init__(self, reglas):
        # Conjunto donde se almacenan los hechos conocidos.
        self.hechos = set()

        # Lista de reglas que utiliza el motor de inferencia.
        self.reglas = reglas

    def tell(self, hecho):
        """
        TELL: incorpora un nuevo hecho a la base de conocimiento.
        Después de agregarlo, ejecuta el motor de inferencia.
        """
        if hecho not in self.hechos:
            self.hechos.add(hecho)
            print(f"TELL: {hecho}")

            # Comprueba si el nuevo conocimiento permite deducir hechos.
            self.inferir()

    def inferir(self):
        """
        Motor de inferencia por encadenamiento hacia adelante.
        Aplica Modus Ponens hasta que no aparezcan nuevos hechos.
        """
        hubo_cambios = True

        while hubo_cambios:
            hubo_cambios = False

            # Revisa cada regla de la base de conocimiento.
            for regla in self.reglas:

                # Comprueba si todos los antecedentes se cumplen.
                if all(antecedente in self.hechos
                       for antecedente in regla["antecedentes"]):

                    conclusion = regla["conclusion"]

                    # Agrega la conclusión solamente si es nueva.
                    if conclusion not in self.hechos:
                        self.hechos.add(conclusion)
                        print(
                            f"{regla['nombre']}: "
                            f"Se infiere {conclusion}"
                        )

                        # Si la regla trae una explicación, la mostramos
                        # para que cada decisión quede justificada.
                        if regla.get("descripcion"):
                            print(f"    porque: {regla['descripcion']}")
                        hubo_cambios = True

    def ask(self, consulta):
        """
        ASK: consulta si un hecho es conocido
        o si puede deducirse mediante las reglas.
        """
        print(f"\nASK: {consulta}")

        # Ejecuta nuevamente la inferencia antes de responder.
        self.inferir()

        resultado = consulta in self.hechos

        print(f"Resultado: {resultado}")
        return resultado

