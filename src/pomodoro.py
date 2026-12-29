"""Pomodoro timer in the top bar: click to start or pause."""
from .i18n import tr
import time
from datetime import date

CLAVE = "panelPomodoros"


class Reloj:
    """Timer logic without UI. Phases: trabajo (work), corto (short break), largo (long break)."""

    def __init__(self, ahora=time.monotonic):
        self.ahora = ahora
        self.reiniciar()

    def reiniciar(self):
        self.fase, self.fin, self.queda, self.hechos = "trabajo", None, None, 0

    def alternar(self, ajustes):
        if self.fin is None:  # start or resume
            self.fin = self.ahora() + (self.queda or self.duracion(ajustes))
            self.queda = None
        else:  # pause
            self.queda, self.fin = max(1, self.fin - self.ahora()), None

    def duracion(self, ajustes):
        return 60 * ajustes[{"trabajo": "trabajo", "corto": "descanso", "largo": "largo"}[self.fase]]

    def avanzar(self, ajustes):
        """Return the phase that just ended, or None."""
        if self.fin is None or self.ahora() < self.fin:
            return None
        terminada = self.fase
        if terminada == "trabajo":
            self.hechos += 1
            self.fase = "largo" if self.hechos % 4 == 0 else "corto"
            self.fin = self.ahora() + self.duracion(ajustes)  # breaks start on their own
        else:
            self.fase, self.fin = "trabajo", None  # you start the next work block
        return terminada

    def texto(self):
        if self.fin is None and self.queda is None:
            return "Pomodoro"
        s = int(round(self.queda if self.fin is None else max(0, self.fin - self.ahora())))
        nombre = {"trabajo": tr("Foco"), "corto": tr("Descanso"), "largo": tr("Descanso largo")}[self.fase]
        return "%s %02d:%02d%s" % (nombre, s // 60, s % 60, tr(" (pausa)") if self.fin is None else "")


def hoy(col):
    d = col.get_config(CLAVE, None) or {}
    return d.get("n", 0) if d.get("dia") == date.today().isoformat() else 0


def instalar(leer_ajustes):
    from aqt import gui_hooks, mw
    from aqt.qt import QAction, QApplication, QTimer, qconnect
    from aqt.utils import tooltip

    reloj = Reloj()
    tic = QTimer(mw)

    def pintar():
        mw.toolbar.web.eval("(e=>{if(e)e.textContent=%r})(document.getElementById('panel-pomodoro'))" % reloj.texto())

    def alternar():
        if not mw.col:
            return
        reloj.alternar(leer_ajustes(mw.col))
        tic.start(1000) if reloj.fin is not None else tic.stop()
        pintar()

    def parar():
        reloj.reiniciar()
        tic.stop()
        pintar()

    def paso():
        if not mw.col:
            return parar()
        terminada = reloj.avanzar(leer_ajustes(mw.col))
        if terminada:
            QApplication.beep()
            QApplication.alert(mw)
            if terminada == "trabajo":
                mw.col.set_config(CLAVE, {"dia": date.today().isoformat(), "n": hoy(mw.col) + 1})
                tooltip(tr("Bloque terminado (%d hoy). Levántate y descansa.") % hoy(mw.col), period=8000)
            else:
                tooltip(tr("Fin del descanso. Pulsa Pomodoro para el siguiente bloque."), period=8000)
            if reloj.fin is None:
                tic.stop()
        pintar()

    def enlace(links, toolbar):
        links.append(toolbar.create_link("pomodoro", reloj.texto(), alternar,
                                         tip=tr("Clic: empezar o pausar (Ctrl+Mayús+P)"), id="panel-pomodoro"))

    qconnect(tic.timeout, paso)
    gui_hooks.top_toolbar_did_init_links.append(enlace)
    for texto, accion, atajo in ((tr("Pomodoro: empezar o pausar"), alternar, "Ctrl+Shift+P"),
                                 (tr("Pomodoro: reiniciar"), parar, "")):
        a = QAction(texto, mw)
        a.setShortcut(atajo)
        qconnect(a.triggered, accion)
        mw.form.menuTools.addAction(a)
    return reloj
