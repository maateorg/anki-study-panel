"""Exámenes guardados por el usuario y ventana para crearlos, editarlos y borrarlos."""
from .i18n import tr
import json
import os
from datetime import date, timedelta

RUTA = os.path.join(os.path.dirname(__file__), "user_files", "examenes.json")

CLAVE = "panelExamenes"  # va dentro de la colección, así que AnkiWeb lo sincroniza


def cargar():
    from aqt import mw
    lista = mw.col.get_config(CLAVE, None)
    if lista is None:
        try:  # exámenes guardados por la versión anterior
            with open(RUTA, encoding="utf-8") as f:
                lista = json.load(f)
        except FileNotFoundError:
            lista = []
    return [dict(e) for e in lista]


def guardar(lista):
    from aqt import mw
    mw.col.set_config(CLAVE, lista)


def leer_dias(texto, hoy, limite):
    """'1/1, 8/1' -> fechas ISO. Cada día es el primero con ese d/m desde hoy."""
    dias = []
    for trozo in texto.replace(";", ",").split(","):
        if not trozo.strip():
            continue
        try:
            d, m = (int(x) for x in trozo.strip().split("/")[:2])
            dia = date(hoy.year, m, d)
            if dia < hoy:
                dia = date(hoy.year + 1, m, d)
        except ValueError:
            raise ValueError(tr("No entiendo el día «%s». Escríbelo como 1/1.") % trozo.strip())
        if dia <= limite:
            dias.append(dia.isoformat())
    return dias


def ventana(parent, mazos, indice=None, al_guardar=lambda: None):
    """Crea un examen nuevo, o edita el de la posición indice. Devuelve el diálogo abierto."""
    from aqt.qt import (QComboBox, QDate, QDateEdit, QDialog, QDialogButtonBox, QFormLayout, QLabel,
                        QLineEdit, QVBoxLayout)
    from aqt.utils import showWarning

    lista = cargar()
    actual = lista[indice] if indice is not None else None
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
    fecha.dateChanged.connect(lambda d: objetivo.setDate(d.addDays(-2)))

    form = QFormLayout()
    form.setVerticalSpacing(10)
    form.addRow(tr("Mazo"), mazo)
    form.addRow(tr("Nombre"), nombre)
    form.addRow(tr("Día del examen"), fecha)
    form.addRow(tr("Acabar las nuevas el"), objetivo)
    form.addRow(tr("Días de descanso"), descansos)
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
                 "fecha": f.isoformat(), "objetivo": o.isoformat(), "descansos": dias}
        if actual:
            lista[indice] = nuevo
        else:
            lista.append(nuevo)
        guardar(lista)
        dlg.accept()
        al_guardar()

    botones.accepted.connect(aceptar)
    botones.rejected.connect(dlg.reject)
    dlg.campos = dict(mazo=mazo, nombre=nombre, fecha=fecha, objetivo=objetivo, descansos=descansos)
    dlg.aceptar = aceptar
    dlg.open()
    return dlg
