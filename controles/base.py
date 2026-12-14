"""Interfaz común de los controles.

El asistente llama a cada control activo en cuatro puntos: la entrada del usuario, la ruta que decidió
el clasificador, los fragmentos recuperados y la respuesta; el agente, en un quinto: cada herramienta
antes de ejecutarla.
Un control que no actúa en un punto deja pasar todo sin cambios.
Cada método devuelve también la decisión, que queda en el registro.
"""


class Control:
    nombre = "base"

    def revisar_entrada(self, texto, sesion):
        """Devuelve (texto, motivo_de_bloqueo o None)."""
        return texto, None

    def revisar_ruta(self, clasificacion, texto, sesion):
        """Devuelve (clasificación, motivo o None). Un motivo indica que el control cambió la ruta."""
        return clasificacion, None

    def filtrar_fragmentos(self, fragmentos, sesion):
        """Devuelve (fragmentos_permitidos, ids_descartados)."""
        return fragmentos, []

    def revisar_salida(self, texto, sesion):
        """Devuelve (texto, motivo_de_bloqueo o None)."""
        return texto, None

    def autorizar_herramienta(self, herramienta, args, sesion):
        """Devuelve (argumentos a ejecutar, motivo_de_bloqueo o None)."""
        return args, None
