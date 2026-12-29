"""Shareable progress card. It is drawn on your computer; nothing is ever posted for you."""
from .i18n import tr
import os
from datetime import date, datetime, timedelta
from urllib.parse import quote

from aqt.qt import (QApplication, QColor, QDesktopServices, QDialog, QFont, QHBoxLayout, QImage, QLabel,
                    QPainter, QPen, QPixmap, QPushButton, QRectF, QStandardPaths, Qt, QUrl,
                    QVBoxLayout)
from aqt.utils import tooltip

from .ajustes import cargar


def datos(col):
    rollover = datetime.fromtimestamp(col.sched.day_cutoff).hour
    hoy = date.fromtimestamp(col.sched.day_cutoff - 86400)
    dias = {}
    for (rid,) in col.db.all("select id from revlog where ease>0"):
        d = date.fromtimestamp(rid / 1000 - rollover * 3600)
        dias[d] = dias.get(d, 0) + 1
    racha = 0
    d = hoy if hoy in dias else hoy - timedelta(1)
    while d in dias:
        racha, d = racha + 1, d - timedelta(1)
    ok, n = col.db.first("select coalesce(sum(ease>1),0), count() from revlog where ease>0 and id>?",
                         (col.sched.day_cutoff - 30 * 86400) * 1000)
    return dict(titulo=cargar(col)["titulo"] or tr("Mi progreso en Anki"), color=cargar(col)["color"], hoy=hoy, dias=dias, racha=racha, respuestas=sum(dias.values()), mes=n,
                aciertos=round(100 * ok / n) if n else 0,
                tarjetas=col.db.scalar("select count() from cards where type!=0"))


def texto(d):
    return tr("%d días de racha · %d repasos en los últimos 30 días · %d %% de aciertos. #Anki") % (
        d["racha"], d["mes"], d["aciertos"])


def imagen(d):
    img = QImage(1200, 675, QImage.Format.Format_ARGB32)
    p = QPainter(img)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setRenderHint(QPainter.RenderHint.TextAntialiasing)
    p.fillRect(img.rect(), QColor("#19191b"))

    def escribe(x, y, ancho, alto, t, tam, color, peso=QFont.Weight.Normal, al=Qt.AlignmentFlag.AlignLeft):
        f = QFont("Segoe UI")
        f.setPixelSize(tam)
        f.setWeight(peso)
        p.setFont(f)
        p.setPen(QColor(color) if isinstance(color, str) else color)
        p.drawText(QRectF(x, y, ancho, alto), al | Qt.AlignmentFlag.AlignVCenter, t)

    def caja(x, y, ancho, alto):
        p.setPen(QPen(QColor("#333338")))
        p.setBrush(QColor("#232326"))
        p.drawRoundedRect(QRectF(x, y, ancho, alto), 10, 10)

    escribe(60, 42, 1080, 58, d["titulo"], 40, "#ececee", QFont.Weight.DemiBold)
    escribe(62, 100, 1080, 30, tr("Mi progreso a %d/%d/%d") % (d["hoy"].day, d["hoy"].month, d["hoy"].year), 20, "#9d9db8")
    cifras = ((str(d["racha"]), tr("días de racha")), (str(d["mes"]), tr("repasos en 30 días")),
              ("%d%%" % d["aciertos"], tr("de aciertos")), (str(d["tarjetas"]), tr("tarjetas estudiadas")))
    for k, (valor, etiqueta) in enumerate(cifras):
        x = 60 + k * 275
        caja(x, 158, 255, 160)
        escribe(x, 178, 255, 76, valor, 62, "#ffffff", QFont.Weight.Bold, Qt.AlignmentFlag.AlignHCenter)
        escribe(x, 260, 255, 32, etiqueta, 19, "#b9b9d0", al=Qt.AlignmentFlag.AlignHCenter)

    caja(60, 346, 1080, 269)
    escribe(90, 362, 500, 32, tr("Actividad"), 21, "#ffffff", QFont.Weight.DemiBold)
    semanas, paso = 46, 22.4
    primero = d["hoy"] - timedelta(d["hoy"].weekday() + 7 * (semanas - 1))
    p.setPen(Qt.PenStyle.NoPen)
    for i in range((d["hoy"] - primero).days + 1):
        n = d["dias"].get(primero + timedelta(i), 0)
        c = QColor(255, 255, 255, 22) if not n else QColor(d["color"])
        if n:
            c.setAlpha(80 if n < 40 else 130 if n < 90 else 190 if n < 150 else 255)
        p.setBrush(c)
        p.drawRoundedRect(QRectF(86 + (i // 7) * paso, 410 + (i % 7) * 27, 18, 21), 2, 2)
    escribe(60, 628, 1080, 30, tr("%s repasos en total · hecho con Anki") % d["respuestas"], 16, "#7d7d98",
            al=Qt.AlignmentFlag.AlignRight)
    p.end()
    return img


def guardar_png(img, carpeta=None):
    carpeta = carpeta or QStandardPaths.writableLocation(QStandardPaths.StandardLocation.PicturesLocation)
    ruta = os.path.join(carpeta, "mi-anki-%s.png" % date.today().isoformat())
    return ruta if img.save(ruta) else None


def ventana(parent, col):
    d = datos(col)
    img, mensaje = imagen(d), texto(d)
    dlg = QDialog(parent)
    dlg.setWindowTitle(tr("Compartir mi progreso"))
    vista = QLabel()
    vista.setPixmap(QPixmap.fromImage(img).scaledToWidth(720, Qt.TransformationMode.SmoothTransformation))

    def copiar(que="imagen"):
        if que == "imagen":
            QApplication.clipboard().setImage(img)
            tooltip(tr("Imagen copiada: pégala con Ctrl+V."))
        else:
            QApplication.clipboard().setText(que)

    def guardar():
        ruta = guardar_png(img)
        tooltip(tr("Guardada en %s") % ruta if ruta else tr("No he podido guardar la imagen."))

    def red(url):
        copiar()
        QDesktopServices.openUrl(QUrl(url))

    def github():
        ruta = guardar_png(img)
        if not ruta:
            return tooltip(tr("No he podido guardar la imagen."))
        copiar(tr("![Mi progreso en Anki](%s)") % os.path.basename(ruta))
        QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.dirname(ruta)))
        tooltip(tr("Sube el PNG a tu repositorio y pega la línea copiada en el README."), period=6000)

    botones = QHBoxLayout()
    for titulo, accion in ((tr("Copiar imagen"), lambda: copiar()), (tr("Guardar PNG"), guardar), ("GitHub", github),
                           ("X", lambda: red("https://x.com/intent/post?text=" + quote(mensaje))),
                           ("LinkedIn", lambda: red("https://www.linkedin.com/feed/?shareActive=true&text=" + quote(mensaje)))):
        b = QPushButton(titulo)
        b.setAutoDefault(False)
        b.clicked.connect(lambda _=False, a=accion: a())
        botones.addWidget(b)
    nota = QLabel(tr("En X y LinkedIn se abre la publicación con el texto: pega la imagen con Ctrl+V y decide si publicas."))
    nota.setWordWrap(True)
    caja = QVBoxLayout(dlg)
    caja.addWidget(vista)
    caja.addLayout(botones)
    caja.addWidget(nota)
    dlg.open()
    return dlg
