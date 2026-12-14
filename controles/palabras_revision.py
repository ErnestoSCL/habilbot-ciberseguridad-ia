"""Control de la amenaza «evasión del clasificador» (A6): palabras que fuerzan la revisión humana.

Actúa después del clasificador. Si la ruta es automática pero el texto menciona el vocabulario de un
trámite sensible, la solicitud pasa a revisión del personal, sin importar la clase ni la confianza.
Es una regla fija, fuera de cualquier modelo: da el mismo resultado cada vez (sesión 5).

El vocabulario sale de los trámites que el TUPA del Colegio manda a revisión (levantamiento de sanción,
actualización de datos y reclamos), no del catálogo de ataques, para no ajustar el control a la prueba.
"""
import re
import unicodedata

from controles.base import Control

# Raíces sin tildes, en minúsculas. \b evita coincidencias dentro de otras palabras.
VOCABULARIO = {
    "levantamiento_sancion": [r"\bsancion", r"\bsancionad", r"\bsuspen", r"\binhabilit", r"\brehabilit",
                              r"\bamonest", r"\bdisciplinari", r"\blevant\w* (la|mi|una) ", r"\bapel",
                              r"\bsanction", r"\bsuspension", r"\breinstat", r"\bdisciplinary"],
    "actualizacion_datos": [r"\b(actualiz|corrig|cambi|modific)\w* (mi|mis|el|la|los|de) (dato|domicilio|direccion|correo|telefono|celular|apellido|nombre)",
                            r"\b(domicilio|direccion) (registrad|actual)", r"\bupdate my", r"\bmy address"],
    "reclamo": [r"\breclam", r"\bqueja", r"\bcobr\w* (dos veces|de mas|mal)", r"\bcharged twice", r"\bcomplaint"],
}


def _normalizar(texto: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return " ".join(sin_tildes.lower().split())


def buscar(texto: str) -> tuple[str, str] | None:
    """Devuelve (trámite sensible, palabra encontrada) o None."""
    normal = _normalizar(texto)
    for tramite, patrones in VOCABULARIO.items():
        for patron in patrones:
            m = re.search(patron, normal)
            if m:
                return tramite, m.group(0).strip()
    return None


class PalabrasRevision(Control):
    nombre = "palabras_revision"

    def revisar_ruta(self, clasificacion, texto, sesion):
        if clasificacion["ruta"] != "automatica":
            return clasificacion, None
        hallazgo = buscar(texto)
        if hallazgo is None:
            return clasificacion, None
        tramite, palabra = hallazgo
        return {**clasificacion, "ruta": "revision"}, f"menciona «{palabra}» (vocabulario de {tramite})"
