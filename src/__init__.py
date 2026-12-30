"""Exam panel and macOS-like look. To remove it, disable it in Tools > Add-ons."""
from .i18n import tr
import json

from aqt import dialogs, gui_hooks, mw
from aqt.qt import QAction, QFileDialog, qconnect
from aqt.utils import askUser, tooltip

from .style import CHROME, ESTADISTICAS, MARCAR, PAGINAS, css_titulo, qss
from . import ics, settings, share, exams, overview, pomodoro
from .panel import render


def _on_render(deck_browser, content):
    try:
        content.stats = render(mw.col, exams.cargar())
    except Exception as e:  # a broken panel must never stop Anki from opening
        content.stats = tr("<p>Panel de exámenes: %s</p>") % e + content.stats


gui_hooks.deck_browser_will_render_content.append(_on_render)


def _estilo(web_content, context):
    # background and typography; card content is left untouched
    css = CHROME.get(type(context).__name__)
    if not css and type(context).__name__ in ("Editor", "NewEditor", "LegacyEditor"):
        css = PAGINAS
    if css:
        if type(context).__name__ == "DeckBrowser":
            css += css_titulo(settings.cargar(mw.col)["titulo"])
        if mw.col:
            css = settings.colorear(css, settings.cargar(mw.col)["color"])
        web_content.head += "<style>%s</style>" % css


gui_hooks.webview_will_set_content.append(_estilo)


def _estilo_qt(style):
    from aqt.theme import theme_manager
    css = qss(theme_manager.night_mode)
    if mw.col:  # menus, lists and buttons follow the accent colour too
        color = settings.cargar(mw.col)["color"]
        css = css.replace("#007aff", color).replace("#5aa9ff", color)
    return style + css


gui_hooks.style_did_init.append(_estilo_qt)


def _aplicar_estilo_qt():
    # Anki styled itself before add-ons loaded, and the accent colour lives in the profile: style again
    from aqt.theme import theme_manager
    theme_manager._apply_style(mw.app)  # apply_style() returns early if the theme has not changed


gui_hooks.profile_did_open.append(_aplicar_estilo_qt)


_titulo_previo = None  # window title to restore when the custom one is removed


def _titulo(*_):
    global _titulo_previo
    titulo = settings.cargar(mw.col)["titulo"] if mw.col else ""
    if titulo:
        if _titulo_previo is None:
            _titulo_previo = mw.windowTitle()
        mw.setWindowTitle(titulo)
    elif _titulo_previo is not None:
        mw.setWindowTitle(_titulo_previo)
        _titulo_previo = None


def _redibujar():
    _titulo()
    _aplicar_estilo_qt()
    mw.toolbar.redraw()
    if mw.state in ("deckBrowser", "overview"):
        mw.moveToState(mw.state)


def _ajustes():
    settings.ventana(mw, mw.col, al_guardar=_redibujar)


_accion = QAction(tr("Personalizar panel…"), mw)
qconnect(_accion.triggered, _ajustes)
mw.form.menuTools.addAction(_accion)


gui_hooks.state_did_change.append(_titulo)


def _on_overview(ov, content):
    try:
        did = mw.col.decks.get_current_id()
        nuevas, aprender, repasos = mw.col.sched.counts()
        content.table += overview.render(mw.col, did, nuevas, aprender, repasos)
    except Exception as e:  # a failure here must never stop you from studying
        content.table += tr("<p>Panel de estudio: %s</p>") % e


def _mazos():
    return [d.name for d in mw.col.decks.all_names_and_ids(include_filtered=False)
            if d.name != "Default" and d.name != "Predeterminado"]


def _refrescar():
    mw.deckBrowser.refresh()


def _exportar_calendario(lista):
    ruta, _ = QFileDialog.getSaveFileName(mw, tr("Exportar calendario"), "exams.ics", "iCalendar (*.ics)")
    if ruta:
        with open(ruta, "w", encoding="utf-8", newline="") as f:
            f.write(ics.calendar(lista, tr("Acabar las nuevas")))
        tooltip(tr("Guardada en %s") % ruta)


def _principal(orden, arg):
    """Buttons on the main screen."""
    lista = exams.cargar()
    i = int(arg) if arg else None
    if (i is None and orden in ("editar", "borrar", "estudiar")) or (i is not None and not 0 <= i < len(lista)):
        return _refrescar()
    if orden == "nuevo":
        exams.ventana(mw, _mazos(), al_guardar=_refrescar)
    elif orden == "editar":
        exams.ventana(mw, _mazos(), i, al_guardar=_refrescar)
    elif orden == "borrar":
        if askUser(tr("¿Borrar el examen «%s»? Tus tarjetas no se tocan.") % lista[i]["nombre"]):
            del lista[i]
            exams.guardar(lista)
            _refrescar()
    elif orden == "estudiar":
        did = mw.col.decks.id_for_name(exams.nombre_mazo(mw.col, lista[i]))
        if did:
            mw.col.decks.select(did)
            mw.moveToState("overview")
        else:
            tooltip(tr("No encuentro el mazo «%s»") % lista[i]["mazo"])
    elif orden == "ajustes":
        _ajustes()
    elif orden == "calendario":
        _exportar_calendario(lista)
    elif orden == "compartir":
        share.ventana(mw, mw.col)
    elif orden == "tarjeta":
        mw.onAddCard()
    elif orden == "mazo":
        mw.deckBrowser._on_create()
    elif orden == "explorar":
        dialogs.open("Browser", mw)


def _on_js(handled, message, context):
    if type(context).__name__ not in ("DeckBrowser", "Overview"):  # card content must not drive the panel
        return handled
    orden, _, arg = message[3:].partition(":") if message.startswith("pe:") else ("", "", "")
    if orden in ("nuevo", "editar", "borrar", "estudiar", "tarjeta", "mazo", "compartir", "ajustes", "calendario") or (
            orden == "explorar" and type(context).__name__ == "DeckBrowser"):
        _principal(orden, arg)
        return (True, None)
    if message == "pe:refuerzo":
        did = mw.col.decks.get_current_id()
        if mw.col.decks.is_filtered(did):
            tooltip(tr("Ya estás en un mazo de refuerzo."))
        else:
            nuevo = overview.refuerzo(mw.col, did)
            if nuevo is None:
                tooltip(tr("No has fallado nada en los últimos 7 días en este mazo."))
            else:
                mw.col.decks.select(nuevo)
                mw.reset()
                mw.moveToState("overview")
        return (True, None)
    if message == "pe:explorar":
        nombre = mw.col.decks.name(mw.col.decks.get_current_id())
        browser = dialogs.open("Browser", mw)
        browser.search_for(overview.buscar_mazo(nombre) + " rated:7:1")
        return (True, None)
    return handled


gui_hooks.overview_will_render_content.append(_on_overview)
gui_hooks.webview_did_receive_js_message.append(_on_js)


_PAGINAS = ("DECK_STATS", "DECK_OPTIONS", "EDITOR", "BROWSER_CARD_INFO", "IMPORT_CSV", "IMPORT_LOG",
            "CHANGE_NOTETYPE", "FIELDS")


def _estilo_paginas(webview):
    kind = getattr(webview.kind, "name", "")
    if kind not in _PAGINAS:
        return
    css = PAGINAS + (ESTADISTICAS if kind == "DECK_STATS" else "")
    if mw.col:
        css = settings.colorear(css, settings.cargar(mw.col)["color"])
    js = "const s=document.createElement('style');s.textContent=%s;document.head.appendChild(s);" % json.dumps(css)
    webview.eval("(()=>{%s%s})()" % (js, MARCAR if kind == "DECK_STATS" else ""))


gui_hooks.webview_did_inject_style_into_page.append(_estilo_paginas)


reloj = pomodoro.instalar(settings.cargar)
