"""Panel de exámenes y aspecto tipo macOS. Para quitarlo: desactívalo en Herramientas > Complementos."""
from .i18n import tr
import json

from aqt import dialogs, gui_hooks, mw
from aqt.qt import QAction, qconnect
from aqt.utils import askUser, getText, tooltip

from .estilo import CHROME, ESTADISTICAS, css_titulo, qss
from . import ajustes, compartir, examenes, overview, pomodoro
from .panel import render


def _on_render(deck_browser, content):
    try:
        content.stats = render(mw.col, examenes.cargar())
    except Exception as e:  # un fallo del panel nunca debe impedir abrir Anki
        content.stats = tr("<p>Panel de exámenes: %s</p>") % e + content.stats


gui_hooks.deck_browser_will_render_content.append(_on_render)


def _estilo(web_content, context):
    # fondo y tipografía; el contenido de las tarjetas no cambia
    css = CHROME.get(type(context).__name__)
    if css:
        if type(context).__name__ == "DeckBrowser":
            css += css_titulo(ajustes.cargar(mw.col)["titulo"])
        if mw.col:
            css = ajustes.colorear(css, ajustes.cargar(mw.col)["color"])
        web_content.head += "<style>%s</style>" % css


gui_hooks.webview_will_set_content.append(_estilo)


def _estilo_qt(style):
    from aqt.theme import theme_manager
    return style + qss(theme_manager.night_mode)


gui_hooks.style_did_init.append(_estilo_qt)


def _titulo(*_):
    titulo = ajustes.cargar(mw.col)["titulo"] if mw.col else ""
    if titulo:
        mw.setWindowTitle(titulo)


def _redibujar():
    _titulo()
    mw.toolbar.redraw()
    if mw.state in ("deckBrowser", "overview"):
        mw.moveToState(mw.state)


def _ajustes():
    ajustes.ventana(mw, mw.col, al_guardar=_redibujar)


_accion = QAction(tr("Personalizar panel…"), mw)
qconnect(_accion.triggered, _ajustes)
mw.form.menuTools.addAction(_accion)


gui_hooks.state_did_change.append(_titulo)


def _on_overview(ov, content):
    try:
        did = mw.col.decks.get_current_id()
        nuevas, aprender, repasos = mw.col.sched.counts()
        content.table += overview.render(mw.col, did, nuevas, aprender, repasos)
    except Exception as e:  # un fallo aquí nunca debe impedir estudiar
        content.table += tr("<p>Panel de estudio: %s</p>") % e


def _mazos():
    return [d.name for d in mw.col.decks.all_names_and_ids(include_filtered=False)
            if d.name != "Default" and d.name != "Predeterminado"]


def _refrescar():
    mw.deckBrowser.refresh()


def _principal(orden, arg):
    """Botones de la pantalla principal."""
    lista = examenes.cargar()
    i = int(arg) if arg else None
    if i is not None and not 0 <= i < len(lista):
        return _refrescar()
    if orden == "nuevo":
        examenes.ventana(mw, _mazos(), al_guardar=_refrescar)
    elif orden == "editar":
        examenes.ventana(mw, _mazos(), i, al_guardar=_refrescar)
    elif orden == "borrar":
        if askUser(tr("¿Borrar el examen «%s»? Tus tarjetas no se tocan.") % lista[i]["nombre"]):
            del lista[i]
            examenes.guardar(lista)
            _refrescar()
    elif orden == "estudiar":
        did = mw.col.decks.id_for_name(lista[i]["mazo"])
        if did:
            mw.col.decks.select(did)
            mw.moveToState("overview")
    elif orden == "ajustes":
        _ajustes()
    elif orden == "compartir":
        compartir.ventana(mw, mw.col)
    elif orden == "tarjeta":
        mw.onAddCard()
    elif orden == "mazo":
        mw.deckBrowser._on_create()
    elif orden == "explorar":
        dialogs.open("Browser", mw)


def _on_js(handled, message, context):
    orden, _, arg = message[3:].partition(":") if message.startswith("pe:") else ("", "", "")
    if orden in ("nuevo", "editar", "borrar", "estudiar", "tarjeta", "mazo", "compartir", "ajustes") or (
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
        browser.search_for('deck:"%s" rated:7:1' % nombre.replace('"', '\\"'))
        return (True, None)
    return handled


gui_hooks.overview_will_render_content.append(_on_overview)
gui_hooks.webview_did_receive_js_message.append(_on_js)


def _estilo_estadisticas(webview):
    if getattr(webview.kind, "name", "") == "DECK_STATS":
        webview.eval("(()=>{const s=document.createElement('style');s.textContent=%s;document.head.appendChild(s)})()"
                     % json.dumps(ESTADISTICAS))


gui_hooks.webview_did_inject_style_into_page.append(_estilo_estadisticas)


reloj = pomodoro.instalar(ajustes.cargar)
