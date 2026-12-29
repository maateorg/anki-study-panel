"""Builds the HTML of the exam panel. Does not depend on the Anki interface."""
from .i18n import tr
import html
import re
from datetime import date, timedelta

from .settings import cargar, colorear, lista
from .exams import es_descanso, nombre_mazo
from .forecast import daily_load, predicted_recall
from .stats import answers_per_day, best_streak, current_streak
from .stats import today as anki_today

def _decks(col, root):
    return [(d.id, d.name) for d in col.decks.all_names_and_ids()
            if d.name == root or d.name.startswith(root + "::")]


def _in(ids):
    return "(%s)" % ",".join(str(i) for i in ids) if ids else "(0)"


DID = "(case when odid then odid else did end)"


def _natural(text):
    """Sort key that puts topic 2 before topic 10."""
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", text)]


def _bar(seen, solid, total):
    if not total:
        return ""
    return ('<div class="pe-bar"><span class="pe-seen" style="width:%.1f%%"></span>'
            '<span class="pe-solid" style="width:%.1f%%"></span></div>'
            % (100 * seen / total, 100 * solid / total))


def _counts(col, ids):
    return col.db.first(
        "select count(), coalesce(sum(type!=0),0), coalesce(sum(type=2 and ivl>=7),0) "
        "from cards where queue!=-1 and " + DID + " in " + _in(ids))


def _acierto(col, where, *args):
    ok, n = col.db.first("select coalesce(sum(r.ease>1),0), count() from revlog r join cards c on c.id=r.cid "
                         "where r.ease>0 and " + where, *args)
    return (round(100 * ok / n) if n else None), n


def _resumen(col, start_ms, today, mazos, sufijos):
    n, ms = col.db.first("select count(), coalesce(sum(time),0) from revlog where id>? and ease>0", start_ms)
    mes = start_ms - 29 * 86400000
    seg = col.db.scalar("select avg(time)/1000.0 from revlog where id>? and ease>0", mes) or 30
    tree = col.sched.deck_due_tree()
    # an exam's «(si sobra tiempo)» and «(últimos días)» decks are optional: they do not count
    quedan = sum(d.new_count + d.learn_count + d.review_count for d in tree.children
                 if not any(d.name.startswith(m + " (") and d.name.endswith("(%s)" % s) for m in mazos for s in sufijos))
    manana = col.db.scalar("select count() from cards where queue in (2,3) and due=?", col.sched.today + 1)
    hoy, _ = _acierto(col, "r.id>?", start_ms)
    antes, _ = _acierto(col, "r.id>? and r.id<=?", mes, start_ms)
    ref = tr("sin referencia") if antes is None else tr("media de 30 días: %d%%") % antes
    racha = current_streak(answers_per_day(col), today)
    datos = ((tr("Pendiente hoy"), "%d min" % round(quedan * seg / 60), tr("%d tarjetas, sin contar opcionales") % quedan),
             (tr("Estudiado hoy"), "%d min" % round(ms / 60000), tr("%d respuestas") % n),
             (tr("Aciertos hoy"), "–" if hoy is None else "%d%%" % hoy, ref),
             (tr("Racha"), "%d %s" % (racha, tr("día") if racha == 1 else tr("días")), tr("mañana vencen %d") % manana))
    return '<div class="pe-top">%s</div>' % "".join(
        '<span title="%s">%s <b>%s</b></span>' % (detail, label, value) for label, value, detail in datos)


def _boton(orden, texto, clase=""):
    return '<a href=# class="%s" onclick="pycmd(\'pe:%s\');return false">%s</a>' % (clase, orden, texto)


def _fold(title, content):
    return '<details class="pe-fold"><summary>%s</summary>%s</details>' % (title, content)


def _acciones(i, detail=""):
    """Study button, and a fold with the details and the rarely used buttons."""
    manage = '<div class="pe-mini pe-manage">%s%s</div>' % (
        _boton("editar:%d" % i, tr("Editar")), _boton("borrar:%d" % i, tr("Borrar")))
    return ('<div class="pe-mini">%s</div>' % _boton("estudiar:%d" % i, tr("Estudiar"))
            + (detail + manage if not detail else detail.replace("</details>", manage + "</details>")))


def _forecast(col, today, start_ms, ids, root, exam, days, goal):
    """Predicted recall on exam day and the review load until then."""
    when = start_ms + ((exam - today).days * 86400 + 6 * 3600) * 1000  # that morning
    recall, n = predicted_recall(col, _in(ids), when)
    if recall is None:
        text = tr("Activa FSRS en las opciones del mazo para predecir cuánto recordarás.")
    else:
        text = tr("Recuerdo estimado el día del examen si dejas de repasar hoy: %d%% (%d tarjetas)") % (recall, n)
        worst = None
        for did, deck in _decks(col, root):
            r, k = predicted_recall(col, "(%d)" % did, when)
            if deck != root and k >= 10 and (worst is None or r < worst[0]):
                worst = (r, " · ".join(deck.split("::")[1:]))
        if worst:
            text += "<br>" + tr("El que más se te olvidará: %s (%d%%)") % (html.escape(worst[1]), worst[0])
    load = daily_load(col, _in(ids), days, today, exam, goal)
    peak_day, peak = max(load, key=lambda x: x[1])
    if peak:
        average = sum(n for _, n in load) / len(load)
        bars = "".join('<i style="height:%dpx" title="%d/%d: %d"></i>' % (2 + 34 * n / peak, d.day, d.month, n) for d, n in load)
        text += '<div class="pe-load">%s</div>' % bars
        text += tr("Carga estimada: %d respuestas al día; máximo %d el %d/%d") % (round(average), peak, peak_day.day, peak_day.month)
        if peak > 1.5 * average and peak - average >= 20:
            text += '<br><span class="pe-red">%s</span>' % tr("Ese día se dispara: adelanta trabajo o quita descansos.")
    return '<div class="pe-note">%s</div>' % text


def _exam(col, today, start_ms, i, e, prediccion=True):
    name, root = e["nombre"], e["mazo"]
    exam, target = date.fromisoformat(e["fecha"]), date.fromisoformat(e["objetivo"])
    ids = [i for i, _ in _decks(col, root)]
    if not ids or today > exam:
        motivo = tr("Este examen ya pasó") if ids else tr("No encuentro el mazo «%s»") % html.escape(root)
        return ('<div class="pe-card"><div class="pe-title">%s</div><div class="pe-sub">%s</div>%s</div>'
                % (html.escape(name), motivo, _acciones(i)))
    total, seen, solid = _counts(col, ids)
    pending = total - seen
    done = col.db.scalar(
        "select count() from (select r.cid, min(r.id) m from revlog r join cards c on c.id=r.cid "
        "where (case when c.odid then c.odid else c.did end) in %s group by r.cid) where m>=?" % _in(ids), start_ms)
    days = [today + timedelta(n) for n in range((target - today).days + 1)]
    days = [d for d in days if not es_descanso(e, d)]
    if not days:
        days = [today]
    goal = 0 if es_descanso(e, today) else -(-(pending + done) // max(1, len(days)))
    due = col.db.scalar(
        "select count() from cards where did in %s and (queue in (2,3) and due<=? "
        "or queue=1 and due<?)" % _in(ids), col.sched.today, col.sched.day_cutoff)
    ok, n = col.db.first(
        "select coalesce(sum(r.ease>1),0), count() from revlog r join cards c on c.id=r.cid "
        "where (case when c.odid then c.odid else c.did end) in %s and r.type=1 and r.id>?" % _in(ids), start_ms - 29 * 86400000)
    left = (exam - today).days
    if es_descanso(e, today):
        state = tr("Hoy toca descanso")
    elif done >= goal or not pending:
        state = tr("Objetivo de nuevas cumplido")
    else:
        state = ""  # the line below already says how many are left
    seg = col.db.scalar("select avg(r.time)/1000.0 from revlog r join cards c on c.id=r.cid where r.ease>0 and r.id>? "
                        "and (case when c.odid then c.odid else c.did end) in %s" % _in(ids), start_ms - 29 * 86400000) or 40
    minutos = round((max(0, goal - done) * 2 + due) * seg / 60)
    flojo = None
    for did, deck in _decks(col, root):
        r, k = _acierto(col, "r.id>? and r.type in (1,2) and (case when c.odid then c.odid else c.did end)=%d" % did,
                        start_ms - 29 * 86400000)
        if k >= 10 and (flojo is None or r < flojo[0]):
            flojo = (r, " · ".join(deck.split("::")[-2:]))
    extra = tr("Hoy te quedan unos %d min") % minutos
    if flojo:
        extra += tr("<br>Más flojo: %s (%d%%)") % (html.escape(flojo[1]), flojo[0])
    detail = tr("""<div class="pe-kpis"><div><b>%d/%d</b><span>nuevas hoy</span></div><div><b>%d</b><span>repasos pendientes</span></div>
<div><b>%d</b><span>sin ver</span></div><div><b>%s</b><span>aciertos 30 días</span></div></div>
<div class="pe-sub">%d%% visto · %d%% consolidado</div><div class="pe-note">%s</div>%s""") % (
        done, goal, due, pending, ("%d%%" % round(100 * ok / n)) if n else "–",
        100 * seen // max(1, total), 100 * solid // max(1, total), extra,
        _forecast(col, today, start_ms, ids, root, exam, days, -(-pending // max(1, len(days)))) if prediccion else "")
    todo = tr("%d nuevas · %d repasos · %d min") % (max(0, goal - done), due, minutos)
    card = tr("""<div class="pe-card">
<div class="pe-head"><div><div class="pe-title">%s</div><div class="pe-sub">Examen el %d/%d · %s</div></div>
<div class="pe-days"><b>%d</b><span>%s</span></div></div>
<div class="pe-todo">%s</div>%s%s</div>""") % (
        html.escape(name), exam.day, exam.month, state, left, tr("día") if left == 1 else tr("días"),
        todo, _bar(seen, solid, total), _acciones(i, _fold(tr("Más detalle"), detail)))
    return card.replace(" · </div>", "</div>")  # no state to show: drop the separator


def _topics(col, root, title, umbral, agrupar):
    groups = {}
    for did, name in _decks(col, root):
        parts = name.split("::")[1:]
        if not parts:
            continue
        if parts[-1] in agrupar:
            parts = parts[:-1]
        if parts:
            groups.setdefault(parts[-1], []).append(did)
    rows = []
    for topic in sorted(groups, key=lambda t: (not t.startswith("Tema 0"), _natural(t))):
        total, seen, solid = _counts(col, groups[topic])
        if total:
            r, k = _acierto(col, "r.type in (1,2) and (case when c.odid then c.odid else c.did end) in %s"
                            % _in(groups[topic]))
            rows.append('<div class="pe-row"><span>%s</span>%s<em>%d/%d</em><em class="%s">%s</em></div>'
                        % (html.escape(topic), _bar(seen, solid, total), seen, total,
                           "pe-bad" if k >= 10 and r < umbral else "", "%d%%" % r if k >= 10 else "–"))
    if not rows:
        return ""
    return (tr('<div class="pe-card"><div class="pe-title">%s</div><div class="pe-sub">vistas · aciertos en repasos</div>%s</div>')
            % (title, "".join(rows)))


def _heat(col, today):
    days = answers_per_day(col)
    if not days:
        return ""
    first = today - timedelta(today.weekday() + 7 * 38)
    cells = []
    for i in range((today - first).days + 1):
        d = first + timedelta(i)
        n = days.get(d, 0)
        level = 0 if not n else 1 if n < 40 else 2 if n < 90 else 3 if n < 150 else 4
        cells.append('<i class="h%d" title="%d/%d/%d: %d"></i>' % (level, d.day, d.month, d.year, n))
    cur, best = current_streak(days, today), best_streak(days)
    foot = "".join("<div><b>%s</b><span>%s</span></div>" % x for x in (
        (cur, tr("racha actual")), (best, tr("mejor racha")), (round(sum(days.values()) / len(days)), tr("media por día estudiado")),
        ("%d%%" % round(100 * len(days) / ((today - min(days)).days + 1)), tr("días estudiados"))))
    return (tr('<div class="pe-card"><div class="pe-title">Actividad</div><div class="pe-heat">%s</div>'
            '<div class="pe-kpis pe-foot">%s</div></div>') % ("".join(cells), foot))


CSS = """<style>
.pe{--card:#fff;--line:#e3e3e6;--ink:#1d1d1f;--mute:#6e6e73;--track:#e9e9ec;--acc:#2f6fdb;--soft:#a9c2ee;--bad:#b3483f;
 width:780px;max-width:96vw;box-sizing:border-box;margin:14px auto;text-align:left;display:flex;flex-direction:column;gap:12px;color:var(--ink);
 font-family:"Segoe UI Variable Text","Segoe UI",sans-serif;-webkit-font-smoothing:antialiased;font-variant-numeric:tabular-nums}
.nightMode .pe,.night-mode .pe{--card:#232326;--line:#333338;--ink:#ececee;--mute:#98989f;--track:#35353a;--acc:#5b8def;--soft:#3a5288;--bad:#e0776d}
.pe-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:12px}
.pe-card{box-sizing:border-box;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px}
.pe-head{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
.pe-title{font-size:14px;font-weight:600}
.pe-sub{font-size:12px;color:var(--mute);margin-top:4px}
.pe-note{font-size:12px;line-height:1.6;margin-top:10px;padding-top:10px;border-top:1px solid var(--line)}
.pe-days{text-align:right;line-height:1}.pe-days b{font-size:28px;font-weight:600}.pe-days span{display:block;font-size:11px;color:var(--mute);margin-top:2px}
.pe-sum{display:grid;grid-template-columns:repeat(4,1fr);padding:14px 0}
.pe-sum div{padding:0 18px;border-left:1px solid var(--line)}.pe-sum div:first-child{border:0}
.pe-sum span,.pe-sum small{display:block;font-size:11px;color:var(--mute)}.pe-sum b{display:block;font-size:24px;font-weight:600;margin:2px 0}
.pe-kpis{display:grid;grid-template-columns:repeat(4,1fr);margin:14px 0 12px}
.pe-kpis div{padding:0 8px;border-left:1px solid var(--line)}.pe-kpis div:first-child{padding-left:0;border:0}
.pe-kpis b{display:block;font-size:18px;font-weight:600}.pe-kpis span{display:block;font-size:11px;color:var(--mute);line-height:1.25}
.pe-load{display:flex;align-items:flex-end;gap:2px;height:36px;margin:8px 0 4px}
.pe-load i{flex:1;max-width:14px;background:var(--acc);border-radius:2px 2px 0 0}
.pe-bar{position:relative;height:5px;border-radius:3px;background:var(--track);overflow:hidden}
.pe-bar span{position:absolute;left:0;top:0;bottom:0}
.pe-seen{background:var(--soft)}.pe-solid{background:var(--acc)}
.pe-row{display:grid;grid-template-columns:240px 1fr 62px 40px;align-items:center;gap:12px;font-size:13px;padding:7px 0;border-top:1px solid var(--line)}
.pe-sub+.pe-row{margin-top:8px}
.pe-row em{font-style:normal;text-align:right;color:var(--mute);font-size:12px}.pe-row em.pe-bad{color:var(--bad);font-weight:600}
.pe-line{display:flex;justify-content:space-between;font-size:13px;padding:7px 0;border-top:1px solid var(--line)}
.pe-title+.pe-line{margin-top:8px}.pe-line b{font-weight:600}
.pe-red{color:var(--bad)}.pe-blue,.pe-green{color:var(--ink)}
.pe-heat{display:grid;grid-template-rows:repeat(7,11px);grid-auto-flow:column;grid-auto-columns:11px;gap:3px;margin-top:12px;justify-content:center}
.pe-heat i{border-radius:2px;background:var(--track)}
.pe-heat i.h1{background:var(--acc);opacity:.3}.pe-heat i.h2{background:var(--acc);opacity:.5}.pe-heat i.h3{background:var(--acc);opacity:.75}.pe-heat i.h4{background:var(--acc)}
.pe-foot{margin:14px 0 0;text-align:center}
.pe-actions{display:flex;justify-content:center;flex-wrap:wrap;gap:8px}
.pe-actions a,.pe-mini a{background:var(--card);border:1px solid var(--line);border-radius:7px;padding:6px 14px;font-size:12px;font-weight:600;color:var(--ink);text-decoration:none}
.pe-actions a:hover,.pe-mini a:hover{border-color:var(--acc)}
.pe-actions a.pe-main,.pe-mini a:first-child{background:var(--acc);border-color:var(--acc);color:#fff}
.pe-mini{display:flex;gap:8px;margin-top:14px}
.pe-mini a:last-child{margin-left:auto;border-color:transparent;background:transparent;color:var(--mute)}
.pe-top{display:flex;justify-content:center;flex-wrap:wrap;gap:24px;font-size:12px;color:var(--mute)}
.pe-top b{color:var(--ink);font-weight:600}
.pe-todo{font-size:16px;font-weight:600;margin:14px 0 10px}
.pe-fold summary{cursor:pointer;font-size:12px;color:var(--mute);margin-top:12px;list-style:none;text-align:center}
.pe-fold summary:hover{color:var(--ink)}
.pe>.pe-fold>*+*{margin-top:12px}
.pe-mini a:only-child{flex:1;text-align:center;margin:0;background:var(--acc);border-color:var(--acc);color:#fff}
.pe-mini.pe-manage a:first-child{background:var(--card);border-color:var(--line);color:var(--ink)}
</style>"""


def render(col, examenes):
    a = cargar(col)
    start_ms = (col.sched.day_cutoff - 86400) * 1000
    today = anki_today(col)
    examenes = [dict(e, mazo=nombre_mazo(col, e)) for e in examenes]  # follow renamed decks
    orden = sorted(range(len(examenes)), key=lambda i: examenes[i]["fecha"])
    exams = "".join(_exam(col, today, start_ms, i, examenes[i], a["prediccion"]) for i in orden)
    barra = ('<div class="pe-actions">' + _boton("nuevo", tr("Añadir examen"))
             + (_boton("calendario", tr("Exportar calendario")) if examenes else "")
             + _boton("compartir", tr("Compartir")) + _boton("ajustes", tr("Personalizar")) + "</div>")
    temas = "".join(_topics(col, m, html.escape(m) + tr(" por temas"), a["umbral"], lista(a["agrupar"]))
                    for m in dict.fromkeys(examenes[i]["mazo"] for i in orden))
    extras = (_heat(col, today) if a["actividad"] else "") + (temas if a["temas"] else "")
    partes = [_resumen(col, start_ms, today, [e["mazo"] for e in examenes], lista(a["opcionales"])) if a["resumen"] else "",
              '<div class="pe-grid">' + exams + "</div>" if exams and a["examenes"] else "",
              _fold(tr("Estadísticas y opciones"), extras + barra)]
    return colorear(CSS, a["color"]) + '<div class="pe">' + "".join(partes) + "</div>"
