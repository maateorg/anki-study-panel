"""The user's saved exams and the dialog to create, edit and delete them."""
from .i18n import dias_semana, tr
import json
import os
from datetime import date, timedelta

RUTA = os.path.join(os.path.dirname(__file__), "user_files", "examenes.json")

CLAVE = "panelExamenes"  # stored in the collection, so AnkiWeb syncs it


def cargar():
    from aqt import mw
    lista = mw.col.get_config(CLAVE, None)
    if lista is None:
        try:  # exams saved by the previous version
            with open(RUTA, encoding="utf-8") as f:
                lista = json.load(f)
        except FileNotFoundError:
            lista = []
    return [dict(e) for e in lista]


def guardar(lista):
    from aqt import mw
    mw.col.set_config(CLAVE, lista)


def _proximo(hoy, mes, dia):
    """Next date with that day and month. Looks ahead far enough to find a 29 February."""
    for year in range(hoy.year, hoy.year + 5):
        try:
            fecha = date(year, mes, dia)
        except ValueError:
            continue
        if fecha >= hoy:
            return fecha
    raise ValueError("no such date")


def nombre_mazo(col, examen):
    """Current name of the exam's deck: exams remember the deck id, so renaming it is safe."""
    did = examen.get("did")
    return (col.decks.name_if_exists(did) if did else None) or examen["mazo"]


def es_descanso(examen, dia):
    """Rest day, either by date or because of its weekday (0 = Monday)."""
    return dia.isoformat() in examen["descansos"] or dia.weekday() in examen.get("semana", [])


def leer_dias(texto, hoy, limite):
    """'1/1, 8/1' -> ISO dates. Each one is the next day with that day/month, from today on."""
    dias = []
    for trozo in texto.replace(";", ",").split(","):
        if not trozo.strip():
            continue
        try:
            d, m = (int(x) for x in trozo.strip().split("/")[:2])
            dia = _proximo(hoy, m, d)
        except ValueError:
            raise ValueError(tr("No entiendo el día «%s». Escríbelo como 1/1.") % trozo.strip()) from None
        if dia <= limite:
            dias.append(dia.isoformat())
    return dias


def ventana(parent, mazos, indice=None, al_guardar=lambda: None):
    """Create an exam, or edit the one at position `indice`. Returns the open dialog."""
    from aqt.qt import (QCheckBox, QHBoxLayout, QComboBox, QDate, QDateEdit, QDialog, QDialogButtonBox, QFormLayout, QLabel,
                        QLineEdit, QVBoxLayout)
    from aqt import mw
    from aqt.utils import showWarning

    lista = cargar()
    actual = lista[indice] if indice is not None else None
    if actual:
        actual["mazo"] = nombre_mazo(mw.col, actual)
    hoy = date.today()
    q = lambda d: QDate(d.year, d.month, d.day)

    dlg = QDialog(parent)
    dlg.setWindowTitle(tr("Editar examen") if actual else tr("Añadir examen"))
    dlg.setMinimumWidth(420)
    mazo = QComboBox()
    mazo.addItems(mazos)
    nombre = QLineEdit(actual["nombre"] if actual else "")
    nombre.setPlaceholderText(tr("Si lo dejas vacío, el nombre del mazo"))
    fecha, objetivo = QDateEdit(), QDateEdit()
    for w in (fecha, objetivo):
        w.setCalendarPopup(True)
        w.setDisplayFormat("dd/MM/yyyy")
    descansos = QLineEdit()
    descansos.setPlaceholderText(tr("Opcional, por ejemplo: 1/1, 6/1"))
    f0 = date.fromisoformat(actual["fecha"]) if actual else hoy + timedelta(14)
    fecha.setDate(q(f0))
    objetivo.setDate(q(date.fromisoformat(actual["objetivo"]) if actual else f0 - timedelta(2)))
    if actual:
        if actual["mazo"] in mazos:
            mazo.setCurrentText(actual["mazo"])
        descansos.setText(", ".join("%d/%d" % (date.fromisoformat(d).day, date.fromisoformat(d).month)
                                    for d in actual["descansos"] if d >= hoy.isoformat()))
    semana = [QCheckBox(d) for d in dias_semana()]
    fila = QHBoxLayout()
    for i, casilla in enumerate(semana):
        casilla.setChecked(bool(actual) and i in actual.get("semana", []))
        fila.addWidget(casilla)
    fila.addStretch()
    fecha.dateChanged.connect(lambda d: objetivo.setDate(d.addDays(-2)))

    form = QFormLayout()
    form.setVerticalSpacing(10)
    form.addRow(tr("Mazo"), mazo)
    form.addRow(tr("Nombre"), nombre)
    form.addRow(tr("Día del examen"), fecha)
    form.addRow(tr("Acabar las nuevas el"), objetivo)
    form.addRow(tr("Días de descanso"), descansos)
    form.addRow(tr("Descansar cada"), fila)
    botones = QDialogButtonBox()
    botones.addButton(tr("Guardar"), QDialogButtonBox.ButtonRole.AcceptRole)
    botones.addButton(tr("Cancelar"), QDialogButtonBox.ButtonRole.RejectRole)
    nota = QLabel(tr("El objetivo diario de tarjetas nuevas se calcula solo."))
    caja = QVBoxLayout(dlg)
    caja.addLayout(form)
    caja.addWidget(nota)
    caja.addWidget(botones)

    def aceptar():
        f, o = fecha.date().toPyDate(), objetivo.date().toPyDate()
        if not mazo.currentText():
            return showWarning(tr("Primero crea un mazo."), parent=dlg)
        if o > f:
            return showWarning(tr("El día para acabar las nuevas no puede ser posterior al examen."), parent=dlg)
        try:
            dias = leer_dias(descansos.text(), hoy, f)
        except ValueError as e:
            return showWarning(str(e), parent=dlg)
        nuevo = {"nombre": nombre.text().strip() or mazo.currentText(), "mazo": mazo.currentText(),
                 "did": mw.col.decks.id_for_name(mazo.currentText()),
                 "fecha": f.isoformat(), "objetivo": o.isoformat(), "descansos": dias,
                 "semana": [i for i, casilla in enumerate(semana) if casilla.isChecked()]}
        if actual:
            lista[indice] = nuevo
        else:
            lista.append(nuevo)
        guardar(lista)
        dlg.accept()
        al_guardar()

    botones.accepted.connect(aceptar)
    botones.rejected.connect(dlg.reject)
    dlg.campos = dict(mazo=mazo, nombre=nombre, fecha=fecha, objetivo=objetivo, descansos=descansos, semana=semana)
    dlg.aceptar = aceptar
    dlg.open()
    return dlg
