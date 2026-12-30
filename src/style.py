"""macOS-like look for the Anki screens (card content is not affected)."""
FONT = 'font-family:-apple-system,"SF Pro Text",Inter,"Segoe UI Variable Text","Segoe UI",sans-serif!important;-webkit-font-smoothing:antialiased;'
PAGE = """
body{%s background:#f5f5f7!important;color:#1d1d1f}
body.nightMode,body.night-mode{background:#1e1e1e!important;color:#f5f5f7}
""" % FONT
DECKS = PAGE + """
center>table:first-of-type{width:780px;max-width:96vw;box-sizing:border-box;margin-top:14px;border-collapse:separate;border-spacing:0;background:#fff;border:.5px solid rgba(0,0,0,.08);
 border-radius:12px;padding:6px 8px;box-shadow:0 1px 2px rgba(0,0,0,.05),0 8px 24px rgba(0,0,0,.05)}
.nightMode center>table:first-of-type{background:#2c2c2e;border-color:rgba(255,255,255,.1)}
tr.deck td{padding:5px 8px;font-size:13px;border:0!important}
tr.deck:hover td{background:rgba(0,122,255,.10)}
tr.deck td:first-child{border-radius:6px 0 0 6px}tr.deck td:last-child{border-radius:0 6px 6px 0}
tr.top-level-drag-row td{height:2px!important;padding:0!important;border:0!important}
th{font-size:11px;font-weight:600;color:#86868b;border:0!important}
a.deck{font-size:13px}
.new-count{color:#007aff!important}.learn-count{color:#ff3b30!important}.review-count{color:#34c759!important}.zero-count{color:#c7c7cc!important}
"""
OVERVIEW = PAGE + """
h3{font-weight:600;font-size:22px;letter-spacing:-.02em}
#study{background:#007aff!important;color:#fff!important;border:0!important;border-radius:8px!important;padding:7px 28px!important;box-shadow:0 1px 2px rgba(0,0,0,.2)}
"""
TOOLBAR = """
body{%s}
body,body.fancy,body.flat,body.isMac{background:#f5f5f7!important;border:0!important;box-shadow:none!important}
body.nightMode,body.night-mode{background:#1e1e1e!important}
#header,#outer,.header,.tdcenter,.bottom-bar{background:transparent!important;border:0!important;box-shadow:none!important}
.toolbar{background:rgba(120,120,128,.12)!important;border:0!important;border-radius:9px!important;padding:2px!important;box-shadow:none!important;display:inline-flex;gap:2px}
.hitem{border-radius:7px!important;padding:3px 14px!important;font-size:13px;font-weight:500;text-decoration:none}
.nightMode .hitem{color:#f5f5f7!important}.nightMode .hitem:hover{background:#48484a!important;color:#fff!important}
.hitem:hover{background:#fff;color:#1d1d1f;box-shadow:0 1px 3px rgba(0,0,0,.15);text-decoration:none}
""" % FONT
BOTTOM = """
body{%s}
body,body.fancy,body.flat,body.isMac{background:#f5f5f7!important;border:0!important;box-shadow:none!important}
body.nightMode,body.night-mode{background:#1e1e1e!important}
#header,#outer,.header,.tdcenter,.bottom-bar{background:transparent!important;border:0!important;box-shadow:none!important}
.nightMode button{background:#2c2c2e!important;color:#f5f5f7!important;border-color:rgba(255,255,255,.12)!important}
button{border-radius:7px!important;border:.5px solid rgba(0,0,0,.15)!important;font-size:13px!important;padding:4px 14px!important;box-shadow:0 1px 1.5px rgba(0,0,0,.1)!important}
""" % FONT
CHROME = {"DeckBrowser": DECKS, "Overview": OVERVIEW, "TopToolbar": TOOLBAR,
          "DeckBrowserBottomBar": BOTTOM, "OverviewBottomBar": BOTTOM, "BottomBar": BOTTOM}

REVIEWER = """
body.card{%s background-color:#f5f5f7!important}
body.card.nightMode,body.card.night_mode{background-color:#1e1e1e!important}
#qa{max-width:900px;margin:0 auto}
#qa img{border-radius:10px}
""" % FONT
CHROME["Reviewer"] = REVIEWER
CHROME["ReviewerBottomBar"] = BOTTOM


def qss(oscuro):
    """Windows, menus and dialogs (the parts of the app that are not web views)."""
    c = dict(bg="#19191b", card="#232326", ink="#ececee", line="#333338", hover="#2f2f33") if oscuro else \
        dict(bg="#f5f5f7", card="#ffffff", ink="#1d1d1f", line="#d2d2d7", hover="#e8e8ed")
    return """
QWidget { font-family: "Segoe UI Variable Text", "Segoe UI"; }
QMainWindow, QDialog { background: %(bg)s; }
QTabWidget > QStackedWidget > QWidget { background: %(bg)s; }
QGroupBox { border: 1px solid %(line)s; border-radius: 9px; margin-top: 16px; padding: 10px 6px 6px; }
QGroupBox::title { subcontrol-origin: margin; left: 8px; padding: 0 4px; color: %(ink)s; }
QCheckBox, QRadioButton { spacing: 8px; padding: 2px 0; }
QToolTip { background: %(card)s; color: %(ink)s; border: 1px solid %(line)s; padding: 4px 8px; }
QMenuBar { background: %(bg)s; color: %(ink)s; padding: 2px 6px; }
QMenuBar::item { padding: 4px 10px; border-radius: 6px; background: transparent; }
QMenuBar::item:selected { background: %(hover)s; }
QMenu { background: %(card)s; color: %(ink)s; border: 1px solid %(line)s; border-radius: 8px; padding: 5px; }
QMenu::item { padding: 5px 22px; border-radius: 5px; }
QMenu::item:selected { background: #007aff; color: white; }
QMenu::separator { height: 1px; background: %(line)s; margin: 5px 8px; }
QPushButton { background: %(card)s; color: %(ink)s; border: 1px solid %(line)s; border-radius: 7px; padding: 5px 16px; }
QPushButton:hover { background: %(hover)s; }
QPushButton:default { border-color: #007aff; }
QLineEdit, QPlainTextEdit, QTextEdit, QSpinBox, QDoubleSpinBox, QComboBox {
  background: %(card)s; color: %(ink)s; border: 1px solid %(line)s; border-radius: 7px; padding: 4px 8px; selection-background-color: #007aff; }
QLineEdit:focus, QSpinBox:focus, QComboBox:focus { border: 2px solid #5aa9ff; }
QTreeView, QTableView, QListView { background: %(card)s; color: %(ink)s; border: 1px solid %(line)s; border-radius: 8px; }
QTreeView::item, QListView::item { padding: 3px; }
QTreeView::item:selected, QTableView::item:selected, QListView::item:selected { background: #007aff; color: white; }
QHeaderView::section { background: %(bg)s; color: %(ink)s; border: 0; border-bottom: 1px solid %(line)s; padding: 5px 8px; }
QTabWidget::pane { border: 1px solid %(line)s; border-radius: 8px; }
QTabBar::tab { padding: 5px 14px; border-radius: 6px; margin: 2px; color: %(ink)s; }
QTabBar::tab:selected { background: %(card)s; border: 1px solid %(line)s; }
QScrollBar:vertical { background: transparent; width: 9px; }
QScrollBar:horizontal { background: transparent; height: 9px; }
QScrollBar::handle { background: #b4b4ba; border-radius: 4px; min-height: 30px; min-width: 30px; }
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page { background: none; border: 0; }
""" % c

def css_titulo(titulo):
    texto = titulo.replace("\\", "").replace('"', "'").replace("<", "").replace("\n", " ")
    return 'body::before{content:"%s";display:block;text-align:center}' % texto if texto else ""

# main and deck screen details: flat background, no effects
FONDO = "body.nightMode,body.night-mode{background:#19191b!important}"
PRINCIPAL = """
body::before{font-size:22px;font-weight:600;letter-spacing:-.01em;margin:22px 0 4px}
center>table:first-of-type{box-shadow:none;margin-bottom:0}
.nightMode center>table:first-of-type{background:#232326;border:1px solid #333338}
.new-count{color:#5b8def!important}.learn-count,.review-count{color:inherit!important}.zero-count{color:#6e6e73!important}
"""
MAZO = """
h3{font-size:24px;font-weight:600;margin-top:24px}
.new-count{color:#5b8def!important}.learn-count,.review-count{color:inherit!important}
#study{background:#2f6fdb!important;border-radius:8px!important;padding:9px 36px!important;box-shadow:none!important}
"""
CHROME["DeckBrowser"] += PRINCIPAL
CHROME["Overview"] += MAZO
for _k in ("DeckBrowser", "Overview", "TopToolbar", "DeckBrowserBottomBar", "OverviewBottomBar", "BottomBar",
           "ReviewerBottomBar"):
    CHROME[_k] += FONDO
CHROME["Reviewer"] += "body.card.nightMode,body.card.night_mode{background-color:#19191b!important}"

# The review screen is left as Anki ships it: styling the card broke image redraws
del CHROME["Reviewer"]

# Anki's own web pages (statistics, deck options, editor...): same surfaces and accent as the panel
PAGINAS = """
:root{--pe-acc:#5b8def;--canvas:#f5f5f7!important;--canvas-elevated:#ffffff!important;--canvas-inset:#ffffff!important;
 --canvas-overlay:#ffffff!important;--border:#d2d2d7!important;--border-subtle:#e3e3e6!important;--border-focus:#5b8def!important}
:root.night-mode{--canvas:#19191b!important;--canvas-elevated:#232326!important;--canvas-inset:#1f1f22!important;
 --canvas-overlay:#2a2a2e!important;--border:#333338!important;--border-subtle:#333338!important}
body{font-family:"Segoe UI Variable Text","Segoe UI",sans-serif!important;background:var(--canvas)!important}
"""

ESTADISTICAS = """
.range-box{background:var(--canvas)!important;border-bottom:1px solid var(--border)!important;box-shadow:none!important;opacity:1!important}
.range-box label{display:inline-block;padding:3px 12px;border-radius:999px;color:var(--fg-subtle);cursor:pointer;font-size:13px}
.range-box label:hover{color:var(--fg)}
.range-box label:has(input:checked),.graph label:has(input[type=radio]:checked){background:var(--pe-acc);color:#fff}
.graph label:has(input[type=radio]){display:inline-block;padding:2px 10px;border-radius:999px;cursor:pointer;font-size:12px}
.range-box input[type=radio],.graph input[type=radio]{position:absolute;opacity:0;width:1px}
.range-box input[type=text]{border-radius:7px!important;border:1px solid var(--border)!important;background:var(--canvas-elevated)!important}
.container{box-shadow:none!important;border:1px solid var(--border)!important;border-radius:10px!important;background:var(--canvas-elevated)!important;padding:14px 18px!important}
.container h1{font-size:14px!important;font-weight:600!important;border:0!important;margin-bottom:4px!important}
.subtitle{color:var(--fg-subtle);font-size:12px}
svg g.pe-mono rect{fill:var(--pe-acc)!important}
svg g.counts path,svg g.bars rect,svg g[class^=bars] rect{filter:saturate(.7)}
svg g.pe-mono rect{filter:none}
.area{fill:var(--pe-acc)!important;fill-opacity:.12!important}
"""

# bars in a single hue carry no meaning in their colour, so they take the accent; red-to-green ones keep theirs
MARCAR = """
const mark=()=>document.querySelectorAll('svg g.bars').forEach(g=>{
 const c=[...g.querySelectorAll('rect')].map(r=>(r.getAttribute('fill')||'').match(/\\d+/g)).filter(Boolean);
 if(c.length) g.classList.toggle('pe-mono',c.every(([r,v])=>+r<=+v));});
new MutationObserver(mark).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['fill']});mark();
"""
