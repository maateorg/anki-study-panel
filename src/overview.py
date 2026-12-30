"""Metrics and actions for the deck screen. Does not depend on the Anki interface."""
from .i18n import dias_semana, tr
import html
from datetime import date, timedelta

from .settings import cargar, colorear, lista
from .exams import es_descanso, nombre_mazo
from .panel import CSS, _bar

DIA = 86400000
MAZO = "(case when c.odid then c.odid else c.did end)"


def _ids(col, did):
    return "(%s)" % ",".join(str(i) for i in col.decks.deck_and_child_ids(did))


def buscar_mazo(nombre):
    """Search for exactly this deck: `*` and `_` are wildcards in Anki searches."""
    for c in '\\"*_':
        nombre = nombre.replace(c, "\\" + c)
    return 'deck:"%s"' % nombre


def refuerzo(col, did):
    """Filtered deck with the cards failed in the last 7 days. Returns its id, or None if there are none."""
    nombre = col.decks.name(did)
    busqueda = buscar_mazo(nombre) + " rated:7:1 -is:suspended"
    if not col.find_cards(busqueda):
        return None
    final = tr("Refuerzo · ") + nombre.split("::")[-1]
    existente = col.decks.id_for_name(final)
    if existente and not col.decks.is_filtered(existente):  # a normal deck already uses the name
        final += " (2)"
        existente = col.decks.id_for_name(final)
    deck = col.sched.get_or_create_filtered_deck(existente or 0)
    deck.name = final
    del deck.config.search_terms[1:]
    deck.config.search_terms[0].search = busqueda
    deck.config.search_terms[0].limit = 60
    deck.config.reschedule = True
    return col.sched.add_or_update_filtered_deck(deck).id


def _rate(col, where, *args):
    ok, n = col.db.first("select coalesce(sum(r.ease>1),0), count() from revlog r join cards c on c.id=r.cid "
                         "where r.ease>0 and " + where, *args)
    return (round(100 * ok / n) if n else None), n


def _line(k, v, cls=""):
    return '<div class="pe-line"><span>%s</span><b class="%s">%s</b></div>' % (k, cls, v)


def fecha_fin(sin_ver, hoy_quedan, limite, hoy, descanso=lambda dia: False):
    """Day the last new card is seen: today's remaining ones, then `limite` a day. None if it never ends."""
    resto, dia = sin_ver - hoy_quedan, hoy
    if resto > 0 and limite <= 0:
        return None
    for _ in range(3650):  # a rest rule covering every weekday must not loop forever
        if resto <= 0:
            return dia
        dia += timedelta(1)
        if not descanso(dia):
            resto -= limite
    return None


def _examen(col, did, hoy):
    """The next saved exam whose deck contains this one, or None."""
    nombre = col.decks.name(did)
    propios = []
    for e in col.get_config("panelExamenes", None) or []:
        raiz = nombre_mazo(col, e)
        if (nombre == raiz or nombre.startswith(raiz + "::")) and e["fecha"] >= hoy.isoformat():
            propios.append(e)
    return min(propios, key=lambda e: e["fecha"]) if propios else None


def _avance(col, did, en, nuevas, hoy):
    """Unseen, seen, finish date at the deck's daily limit and review success."""
    sin_ver, vistas, firmes, total = col.db.first(
        "select coalesce(sum(type=0),0), coalesce(sum(type!=0),0), coalesce(sum(type=2 and ivl>=7),0), count() "
        "from cards c where queue!=-1 and " + en)
    ret, _ = _rate(col, "r.type=1 and r.id>? and " + en, (col.sched.day_cutoff - 30 * 86400) * 1000)
    mazo = col.decks.get(did)
    limite = mazo.get("newLimit")
    if limite is None and not mazo.get("dyn"):
        limite = col.decks.config_dict_for_deck_id(did)["new"]["perDay"]
    examen = _examen(col, did, hoy)
    descanso = (lambda d: es_descanso(examen, d)) if examen else (lambda d: False)
    fin = fecha_fin(sin_ver, nuevas, limite or 0, hoy, descanso)
    cuando = "–" if fin is None else tr("hoy") if fin == hoy else "%d/%d" % (fin.day, fin.month)
    datos = [(sin_ver, tr("por ver")), ("%d/%d" % (vistas, total), tr("vistas")),
             (cuando, tr("acabas a %d al día") % limite if limite else tr("acabas")),
             ("–" if ret is None else "%d%%" % ret, tr("aciertos 30 días"))]
    cuerpo = '<div class="pe-kpis">%s</div>%s' % (
        "".join("<div><b>%s</b><span>%s</span></div>" % d for d in datos), _bar(vistas, firmes, total))
    # only speak up when the current limit does not reach the exam's target day
    if examen and sin_ver > nuevas:
        meta = date.fromisoformat(examen["objetivo"])
        libres = sum(not descanso(hoy + timedelta(i)) for i in range(1, (meta - hoy).days + 1))
        if libres and (fin is None or fin > meta):
            cuerpo += '<div class="pe-note pe-red">%s</div>' % (
                tr("Para acabar el %d/%d necesitas %d al día") % (meta.day, meta.month, -(-(sin_ver - nuevas) // libres)))
    return cuerpo


def render(col, did, nuevas, aprender, repasos):
    ajuste = cargar(col)
    if not ajuste["mazo"]:
        return ""
    ids = _ids(col, did)
    en = "%s in %s" % (MAZO, ids)
    now = (col.sched.day_cutoff - 86400) * 1000
    today = date.fromtimestamp(col.sched.day_cutoff - 86400)
    mes = now - 29 * DIA

    # time left today, using the time actually measured on this deck
    seg = {t: s for t, s in col.db.all(
        "select r.type=0, avg(r.time)/1000.0 from revlog r join cards c on c.id=r.cid "
        "where r.ease>0 and r.id>? and " + en + " group by 1", mes)}
    total = ((repasos + aprender) * (seg.get(0) or 25) + nuevas * 2 * (seg.get(1) or 45)) / 60

    # weak spots: subdecks with the lowest success rate
    debiles = []
    for d in col.decks.all_names_and_ids():
        if str(d.id) not in ids.strip("()").split(","):
            continue
        r, n = _rate(col, "r.id>? and r.type in (1,2) and %s=%d" % (MAZO, d.id), mes)
        if n >= 10:
            partes = d.name.split("::")
            nombre = " · ".join(partes[-2:]) if partes[-1] in lista(ajuste["agrupar"]) else partes[-1]
            debiles.append((r, nombre, n))
    debiles = "".join(_line(html.escape(t), "%d%%" % r, "pe-red" if r < ajuste["umbral"] else "")
                      for r, t, n in sorted(debiles)[:3]) or tr('<div class="pe-sub">Faltan datos todavía.</div>')

    # workload for the next 7 days
    carga = []
    for i in range(7):
        cond = "due<=?" if i == 0 else "due=?"
        n = col.db.scalar("select count() from cards c where queue in (2,3) and " + cond + " and " + en,
                          col.sched.today + i)
        carga.append((today + timedelta(i), n))
    alto = max(1, max(n for _, n in carga))
    barras = "".join('<div><em>%d</em><span style="height:%dpx"></span><small>%s</small></div>'
                     % (n, 4 + 66 * n / alto, tr("Hoy") if d == today else dias_semana()[d.weekday()]) for d, n in carga)

    card = lambda t, c: '<div class="pe-card"><div class="pe-title">%s</div>%s</div>' % (t, c)
    return colorear(CSS + EXTRA, ajuste["color"]) + '<div class="pe">' + (
        tr('<div class="pe-actions"><a href=# onclick="pycmd(\'pe:refuerzo\');return false">Reforzar falladas (7 días)</a>'
        '<a href=# onclick="pycmd(\'pe:explorar\');return false">Ver falladas</a></div>')
        + card(tr("Hoy · %d min") % round(total), _avance(col, did, en, nuevas, today))
        + card(tr("Puntos débiles"), debiles)
                + card(tr("Repasos de los próximos 7 días"), '<div class="pe-bars">%s</div>' % barras)
    ) + "</div>"


EXTRA = """<style>
.pe-actions a:first-child{background:var(--acc);border-color:var(--acc);color:#fff}
.pe-bars{display:flex;align-items:flex-end;justify-content:space-between;height:112px;margin-top:10px}
.pe-bars div{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px}
.pe-bars span{width:28px;border-radius:3px 3px 0 0;background:var(--acc)}
.pe-bars em,.pe-bars small{font-style:normal;font-size:11px;color:var(--mute)}
</style>"""
