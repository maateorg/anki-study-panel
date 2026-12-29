"""Panel preferences, stored in the collection so that AnkiWeb syncs them."""
from .i18n import IDIOMAS, tr

CLAVE = "panelAjustes"
COLORES = [("Azul", "#5b8def"), ("Verde", "#3f9e6e"), ("Violeta", "#8b72d9"), ("Naranja", "#c9772f"),
           ("Rosa", "#c65b84"), ("Gris", "#7d7f87")]
BLOQUES = [("resumen", "Resumen de hoy"), ("examenes", "Exámenes"), ("actividad", "Actividad (mapa de calor)"),
           ("temas", "Avance por temas"), ("mazo", "Métricas al entrar en un mazo"), ("prediccion", "Predicción del examen")]
PREDETERMINADOS = dict(idioma="auto", titulo="", color="#5b8def", trabajo=25, descanso=5, largo=15, umbral=70, opcionales="si sobra tiempo, últimos días, extra",
                       agrupar="Teoría, Demostraciones", **{k: True for k, _ in BLOQUES})


def cargar(col):
    return dict(PREDETERMINADOS, **(col.get_config(CLAVE, None) or {}))


def lista(texto):
    """'a, b' -> ['a', 'b']"""
    return [parte.strip() for parte in texto.split(",") if parte.strip()]


def colorear(css, color):
    """Replace the accent colour in an already built style sheet."""
    css = css.replace("--soft:#a9c2ee", "--soft:color-mix(in srgb,%s 55%%,#fff)" % color)
    css = css.replace("--soft:#3a5288", "--soft:color-mix(in srgb,%s 55%%,#232326)" % color)
    for azul in ("#2f6fdb", "#5b8def"):
        css = css.replace(azul, color)
    return css


def ventana(parent, col, al_guardar=lambda: None):
    from aqt.qt import (QCheckBox, QColor, QColorDialog, QComboBox, QDialog, QDialogButtonBox, QFormLayout,
                        QHBoxLayout, QLineEdit, QPushButton, QSpinBox, QVBoxLayout)

    actual = cargar(col)
    dlg = QDialog(parent)
    dlg.setWindowTitle(tr("Personalizar panel"))
    dlg.setMinimumWidth(420)
    titulo = QLineEdit(actual["titulo"])
    titulo.setPlaceholderText(tr("Opcional: aparece arriba de tus mazos"))
    color = QComboBox()
    for nombre, valor in COLORES:
        color.addItem(tr(nombre), valor)

    def elegir(valor):
        i = color.findData(valor)
        if i < 0:
            color.addItem(tr("Personalizado ") + valor, valor)
            i = color.count() - 1
        color.setCurrentIndex(i)

    def otro():
        c = QColorDialog.getColor(QColor(color.currentData()), dlg)
        if c.isValid():
            elegir(c.name())

    elegir(actual["color"])
    mas = QPushButton(tr("Otro…"))
    mas.setAutoDefault(False)
    mas.clicked.connect(lambda _=False: otro())
    fila = QHBoxLayout()
    fila.addWidget(color, 1)
    fila.addWidget(mas)
    tiempos = {}
    for clave in ("trabajo", "descanso", "largo"):
        tiempos[clave] = QSpinBox()
        tiempos[clave].setRange(1, 180)
        tiempos[clave].setSuffix(" min")
        tiempos[clave].setValue(actual[clave])
    umbral = QSpinBox()
    umbral.setRange(0, 100)
    umbral.setSuffix(" %")
    umbral.setValue(actual["umbral"])
    idioma = QComboBox()
    for codigo, nombre in IDIOMAS:
        idioma.addItem(tr(nombre) if codigo == "auto" else nombre, codigo)
    idioma.setCurrentIndex(max(0, idioma.findData(actual["idioma"])))
    opcionales = QLineEdit(actual["opcionales"])
    agrupar = QLineEdit(actual["agrupar"])
    marcas = {}
    form = QFormLayout()
    form.setVerticalSpacing(10)
    form.addRow(tr("Título"), titulo)
    form.addRow(tr("Idioma"), idioma)
    form.addRow(tr("Color"), fila)
    form.addRow(tr("Pomodoro: bloque de estudio"), tiempos["trabajo"])
    form.addRow(tr("Pomodoro: descanso corto"), tiempos["descanso"])
    form.addRow(tr("Pomodoro: descanso largo (cada 4)"), tiempos["largo"])
    form.addRow(tr("Marcar en rojo por debajo de"), umbral)
    form.addRow(tr("Sufijos de mazos opcionales"), opcionales)
    form.addRow(tr("Submazos que se agrupan con su tema"), agrupar)
    for k, (clave, texto) in enumerate(BLOQUES):
        marcas[clave] = QCheckBox(tr(texto))
        marcas[clave].setChecked(actual[clave])
        form.addRow(tr("Mostrar") if k == 0 else "", marcas[clave])
    botones = QDialogButtonBox()
    botones.addButton(tr("Guardar"), QDialogButtonBox.ButtonRole.AcceptRole)
    botones.addButton(tr("Cancelar"), QDialogButtonBox.ButtonRole.RejectRole)
    caja = QVBoxLayout(dlg)
    caja.addLayout(form)
    caja.addWidget(botones)

    def aceptar():
        nuevo = dict(idioma=idioma.currentData(), titulo=titulo.text().strip(), color=color.currentData(), **{k: w.value() for k, w in tiempos.items()},
                     umbral=umbral.value(), opcionales=opcionales.text().strip(), agrupar=agrupar.text().strip(), **{k: m.isChecked() for k, m in marcas.items()})
        col.set_config(CLAVE, nuevo)
        dlg.accept()
        al_guardar()

    botones.accepted.connect(aceptar)
    botones.rejected.connect(dlg.reject)
    dlg.campos = dict(idioma=idioma, titulo=titulo, color=color, elegir=elegir, opcionales=opcionales, agrupar=agrupar, **marcas)
    dlg.aceptar = aceptar
    dlg.open()
    return dlg
