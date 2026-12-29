"""Metrics and actions for the deck screen. Does not depend on the Anki interface."""
from .i18n import dias_semana, tr
import html
from datetime import date, timedelta

from .settings import cargar, colorear, lista
from .panel import CSS, _fold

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


def render(col, did, nuevas, aprender, repasos):
    ajuste = cargar(col)
    if not ajuste["mazo"]:
        return ""
    ids = _ids(col, did)
    en = "%s in %s" % (MAZO, ids)
    now = (col.sched.day_cutoff - 86400) * 1000
    today = date.fromtimestamp(col.sched.day_cutoff - 86400)
    mes = now - 29 * DIA

    # today's plan, using the time actually measured on this deck
    seg = {t: s for t, s in col.db.all(
        "select r.type=0, avg(r.time)/1000.0 from revlog r join cards c on c.id=r.cid "
        "where r.ease>0 and r.id>? and " + en + " group by 1", mes)}
    s_new, s_rev = seg.get(1) or 45, seg.get(0) or 25
    pasos = [(tr("1. Repasos"), repasos, repasos * s_rev), (tr("2. Aprendiendo"), aprender, aprender * s_rev),
             (tr("3. Nuevas (dos pasos cada una)"), nuevas, nuevas * s_new * 2)]
    total = sum(p[2] for p in pasos) / 60
    plan = "".join(_line(k, "%d · %d min" % (n, -(-s // 60))) for k, n, s in pasos)

    ret, n_ret = _rate(col, "r.type=1 and r.id>? and " + en, mes)
    if ret is not None and n_ret >= 20 and ret < 75:
        consejo = tr("Aciertas pocos repasos. Antes de meter nuevas, usa «Reforzar falladas».")
    elif repasos > 60:
        consejo = tr("Hay muchos repasos acumulados: hazlos primero, en bloques de 25 minutos.")
    elif repasos or aprender:
        consejo = tr("Empieza por los repasos y contesta antes de destapar.")
    else:
        consejo = tr("Repasos al día. Buen momento para nuevas o ejercicios.")

    # card states
    nv, ap, jo, ma = col.db.first(
        "select coalesce(sum(type=0),0), coalesce(sum(type in (1,3)),0), coalesce(sum(type=2 and ivl<7),0), "
        "coalesce(sum(type=2 and ivl>=7),0) from cards c where queue!=-1 and " + en)
    tot = max(1, nv + ap + jo + ma)
    estado = "".join('<span style="width:%.2f%%;background:%s"></span>' % (100 * v / tot, c) for v, c in
                     ((ma, "var(--acc)"), (jo, "var(--soft)"), (ap, "var(--bad)"), (nv, "transparent")))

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
                      for r, t, n in sorted(debiles)[:5]) or tr('<div class="pe-sub">Faltan datos todavía.</div>')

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

    # best time of day (all decks, 90 days)
    franjas = []
    for nombre, a, b in ((tr("Mañana (6–14 h)"), 6, 14), (tr("Tarde (14–21 h)"), 14, 21), (tr("Noche (21–6 h)"), 21, 6)):
        h = "cast(strftime('%H', r.id/1000, 'unixepoch', 'localtime') as integer)"
        cond = "(%s>=%d %s %s<%d)" % (h, a, "and" if a < b else "or", h, b)
        r, n = _rate(col, "r.type=1 and r.id>? and " + cond, now - 89 * DIA)
        if n >= 30:
            franjas.append((r, nombre, n))
    mejor = max(franjas)[1] if franjas else None
    horas = "".join(_line(t + (tr(" (mejor)") if t == mejor else ""), "%d%%" % r) for r, t, n in franjas) \
        or tr('<div class="pe-sub">Faltan datos todavía.</div>')

    hoy_ret, hoy_n = _rate(col, "r.id>? and " + en, now)
    mins = col.db.scalar("select coalesce(sum(r.time),0)/60000.0 from revlog r join cards c on c.id=r.cid "
                         "where r.id>? and " + en, now)

    card = lambda t, c: '<div class="pe-card"><div class="pe-title">%s</div>%s</div>' % (t, c)
    return colorear(CSS + EXTRA, ajuste["color"]) + '<div class="pe">' + (
        tr('<div class="pe-actions"><a href=# onclick="pycmd(\'pe:refuerzo\');return false">Reforzar falladas (7 días)</a>'
        '<a href=# onclick="pycmd(\'pe:explorar\');return false">Ver falladas</a></div>'
        '<div class="pe-card pe-tip">%s</div>') % consejo
        + card(tr("Plan de hoy · %d min") % round(total), plan)
        + _fold(tr("Más detalle"),
        '<div class="pe-grid">'
        + card(tr("Tu rendimiento"), _line(tr("Acierto en repasos (30 días)"), "–" if ret is None else "%d%%" % ret)
               + _line(tr("Respuestas hoy"), hoy_n) + _line(tr("Tiempo hoy"), "%d min" % round(mins))
               + _line(tr("Acierto hoy"), "–" if hoy_ret is None else "%d%%" % hoy_ret))
        + "</div>"
        + card(tr("Dominio del mazo"), tr('<div class="pe-stack">%s</div><div class="pe-sub">%d consolidadas · %d jóvenes · '
               '%d aprendiendo · %d sin ver</div>') % (estado, ma, jo, ap, nv))
        + '<div class="pe-grid">' + card(tr("Puntos débiles"), debiles) + card(tr("Cuándo rindes más"), horas) + "</div>"
        + card(tr("Repasos de los próximos 7 días"), '<div class="pe-bars">%s</div>' % barras))
    ) + "</div>"


EXTRA = """<style>
.pe-actions a:first-child{background:var(--acc);border-color:var(--acc);color:#fff}
.pe-tip{font-size:13px;padding:12px 18px;border-left:3px solid var(--acc)}
.pe-stack{display:flex;height:8px;border-radius:4px;overflow:hidden;background:var(--track);margin-top:12px}
.pe-bars{display:flex;align-items:flex-end;justify-content:space-between;height:112px;margin-top:10px}
.pe-bars div{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px}
.pe-fold>*+*{margin-top:12px}
.pe-bars span{width:28px;border-radius:3px 3px 0 0;background:var(--acc)}
.pe-bars em,.pe-bars small{font-style:normal;font-size:11px;color:var(--mute)}
</style>"""
