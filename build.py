"""Signal Hunters concept site generator. Edit content here, run `python build.py`, commit the HTML."""
import hashlib, json, math, pathlib, re

ROOT = pathlib.Path(__file__).parent
BASE = "https://funnelbricks.github.io/signal-hunters/"  # change when the own domain goes live
CAL = ""  # Calendly URL from the client; empty shows the 'agenda volgt' placeholder
YEAR = 2026
VER = "dev"
CSS = ""

NAV = [("index", "Home"), ("hoe-het-werkt", "Hoe het werkt"), ("sectoren", "Sectoren"), ("contact", "Demo")]

# ponytail: text placeholder logo until the client's file lands in the vault (Projecten/Signal Hunters/Logo/)
MARK = '<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14.5" fill="none" stroke="currentColor" stroke-opacity=".35"/><circle cx="16" cy="16" r="8.5" fill="none" stroke="currentColor" stroke-opacity=".6"/><path d="M16 16 L16 1.5 A14.5 14.5 0 0 1 29.2 10Z" fill="var(--blue-l)" opacity=".55"/><circle cx="22" cy="9.5" r="2.6" fill="var(--blue-l)"/><circle cx="16" cy="16" r="2" fill="currentColor"/></svg>'
LOGO = f'<a class="logo" href="index.html" aria-label="Signal Hunters, naar home">{MARK}<span>Signal Hunters</span></a>'


def icon(name):
    return f'<i class="ph ph-{name}" aria-hidden="true"></i>'


def pill(label, href, cls=""):
    return f'<a class="pill {cls}" href="{href}"><span>{label}</span><b>{icon("arrow-up-right")}</b></a>'


DEMO = pill("Plan een demo", "contact.html#plannen")

# Example opportunities. Fictional, always shown with a 'Voorbeeld' label.
FEED = [
    ("Hendriks Bouw", "Aanbesteding gewonnen, € 4 mln", "gavel", 92),
    ("Van Dijk Installatietechniek", "12 vacatures in 3 weken", "users-three", 87),
    ("Bakker Logistiek", "Nieuwe vestiging in Tilburg", "buildings", 81),
    ("Mulder Techniek", "Overname afgerond", "briefcase", 77),
    ("Jansen Infra", "Omgevingsvergunning verleend", "certificate", 74),
    ("De Vries Groep", "Investering van € 2,5 mln", "coins", 69),
    ("Smit Bouwbedrijf", "Nieuw project in Breda gestart", "hard-hat", 64),
]


def feed_row(name, sig, ic, score):
    return f'<li style="--s:{score}"><span class="sc">{score}</span><span class="co"><b>{name}</b><small>{icon(ic)}{sig}</small></span><span class="heat"><i></i></span></li>'


FEED_PANEL = f"""<div class="ui feed" data-feed data-pool='{json.dumps([dict(n=n, s=s, i=i, v=v) for n, s, i, v in FEED], ensure_ascii=False).replace("'", "&#39;")}'>
<p class="ui-h"><span>Kansen in jouw sector</span><em class="st live">Live</em></p>
<p class="ui-sub"><span>Bouw · gesorteerd op warmte</span><span class="tag">Voorbeeld</span></p>
<ol class="frows">{"".join(feed_row(*f) for f in FEED[:5])}</ol></div>"""


def radar(pings=((62, 30), (28, 64), (74, 70), (40, 22), (55, 82))):
    """Rotating sweep; each ping lights up exactly when the beam passes its angle (4s per turn)."""
    dots = ""
    for x, y in pings:
        ang = (math.degrees(math.atan2(x - 50, 50 - y)) + 360) % 360
        dots += f'<i style="left:{x}%;top:{y}%;--d:{ang / 360 * 4 - 4:.2f}s"></i>'
    return f'<div class="radar" aria-hidden="true"><div class="sweep"></div><div class="cross"></div>{dots}</div>'


SIGNALS = ["Aanbesteding gewonnen", "Vacaturegolf", "Nieuwe vestiging", "Vergunning verleend", "Investering", "Overname", "Nieuw project", "Groei in personeel"]
TICKER = f'<div class="ticker" aria-hidden="true"><div>{"".join(f"<span>/ {w}</span>" for w in SIGNALS * 2)}</div></div>'


def head(eyebrow, h1, lead):
    """Dark page header for inner pages."""
    return f"""<section class="hero hero-sm" data-dark>{radar(((70, 28), (30, 70), (80, 66)))}
<div class="wrap hero-in"><div class="hero-txt"><p class="eyebrow">/ {eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></div></section>"""


# ---------- story: 3 acts ----------
RANK = [("Smit Bouwbedrijf", 64, 0, 3), ("Bakker Logistiek", 81, 1, 1), ("Jansen Infra", 74, 2, 2), ("Hendriks Bouw", 92, 3, 0)]
ACTS = [("Signaal", "broadcast", "Er verandert iets bij een bedrijf in jouw sector. Signal Hunters ziet het meteen."),
        ("Warmte", "fire", "Alle kansen op een rij, op volgorde van hoe warm ze zijn. De warmste staat bovenaan."),
        ("Voorzet", "cursor-click", "Klik en je ziet wat er veranderd is, waarom het jouw kans is en een voorzet om te sturen.")]
WHY = [("users-three", "Extra mensen", "Een project van deze omvang vraagt om meer handen op korte termijn."),
       ("truck", "Materiaal", "Inkoop en levering moeten nu geregeld worden."),
       ("clock", "Strakke planning", "De startdatum ligt vast, dus wie nu belt is op tijd.")]


def detail_card(big=False):
    why = "".join(f'<li>{icon(i)}<span><b>{t}</b>{d}</span></li>' for i, t, d in WHY)
    return f"""<div class="ui detail{" big" if big else ""}">
<p class="ui-h"><span>Hendriks Bouw</span><em class="st hot">{icon("fire")} 92 warm</em></p>
<div class="dblock"><p class="mono">Wat is er veranderd</p><p class="dchange">Aanbesteding gewonnen van <b>€ 4 miljoen</b>. Start van het project binnen drie maanden.</p></div>
<div class="dblock"><p class="mono">Waarom dit jouw kans is</p><ul class="why">{why}</ul></div>
<div class="dblock voorzet"><p class="mono">Jouw voorzet</p><p class="msg">Gefeliciteerd met de gewonnen aanbesteding. Zo'n project vraagt snel om extra capaciteit. Wij helpen bouwbedrijven in de regio daar al mee. Zullen we kort bellen?</p>
<button class="send" type="button" tabindex="-1">{icon("lightning")} Verstuur voorzet <small>één klik</small></button></div>
<p class="tag">Voorbeeld</p></div>"""


STORY = f"""<div class="story" data-story data-act="1">
<div class="tabs" role="tablist" aria-label="Zo werkt Signal Hunters">{"".join(f'<button role="tab" id="t{i + 1}" aria-controls="act{i + 1}" aria-selected="{str(i == 0).lower()}" tabindex="{0 if i == 0 else -1}" class="tab{" on" if i == 0 else ""}"><span class="mono">0{i + 1}</span>{icon(ic)}<b>{t}</b><span class="bar"><i></i></span></button>' for i, (t, ic, _) in enumerate(ACTS))}</div>
<div class="stage">
<div class="act a1" id="act1" role="tabpanel" aria-labelledby="t1">{radar(((64, 34), (32, 60), (70, 72)))}
<div class="toast"><span class="mono">Nieuw signaal · 08:14</span><b>Hendriks Bouw</b><small>{icon("gavel")}Aanbesteding gewonnen, € 4 mln</small><span class="tag">Voorbeeld</span></div></div>
<div class="act a2" id="act2" role="tabpanel" aria-labelledby="t2"><div class="ui rank"><p class="ui-h"><span>Kansen in jouw sector</span><em class="st">Op warmte</em></p>
<ol>{"".join(f'<li style="--a:{a};--b:{b};--s:{s}"><span class="sc">{s}</span><b>{n}</b><span class="heat"><i></i></span></li>' for n, s, a, b in RANK)}</ol><p class="tag">Voorbeeld</p></div></div>
<div class="act a3" id="act3" role="tabpanel" aria-labelledby="t3">{detail_card()}</div>
</div>
<div class="act-txt">{"".join(f'<p data-for="{i + 1}">{d}</p>' for i, (_, _, d) in enumerate(ACTS))}</div>
</div>"""

TYPES = [
    ("gavel", "Aanbesteding", "Een gewonnen aanbesteding", "Er is budget, een deadline en straks een tekort aan mensen en materiaal."),
    ("users-three", "Vacatures", "Een golf aan vacatures", "Een bedrijf dat hard werft, groeit. En groei vraagt om leveranciers."),
    ("buildings", "Vestiging", "Een nieuwe vestiging", "Nieuwe locatie, nieuwe inrichting, nieuwe partners."),
    ("certificate", "Vergunning", "Een verleende vergunning", "Het project mag beginnen. Nu worden de keuzes gemaakt."),
    ("coins", "Investering", "Een nieuwe investering", "Er is geld vrijgemaakt en dat moet ergens heen."),
]
BENTO = "".join(f'<article class="bcard rv{" wide" if k < 2 else ""}"><p class="mono">{icon(i)}{l}</p><h3>{t}</h3><p>{d}</p></article>' for k, (i, l, t, d) in enumerate(TYPES))

SECTORS = [
    ("bouw", "hard-hat", "Bouw", "Projecten worden gegund, vergund en gepland. Wie dat als eerste ziet, zit aan tafel voordat het project start.",
     [("Aanbesteding gewonnen", "Extra mensen, materiaal en een strakke planning nodig."), ("Omgevingsvergunning verleend", "Het project kan starten, keuzes worden nu gemaakt."), ("Nieuwe projectleider gestart", "Een nieuwe beslisser die zijn eigen partners kiest.")]),
    ("installatie", "wrench", "Installatietechniek", "Krapte op de arbeidsmarkt en grote projecten maken timing alles. Een vacaturegolf zegt meer dan een koude lijst.",
     [("Vacaturegolf", "Ze groeien sneller dan ze kunnen bijbenen."), ("Groot onderhoudscontract", "Jarenlang werk, dus jarenlang behoefte aan materiaal en mensen."), ("Overname afgerond", "Nieuwe eigenaar, nieuwe afspraken met leveranciers.")]),
    ("logistiek", "truck", "Logistiek", "Nieuwe hubs, extra routes en groeiende volumes. Elke uitbreiding brengt nieuwe behoeften mee.",
     [("Nieuwe vestiging", "Inrichting, personeel en systemen moeten geregeld worden."), ("Investering in wagenpark", "Onderhoud, verzekering en planning schalen mee."), ("Nieuwe grote klant", "Meer volume betekent meer capaciteit.")]),
    ("zakelijk", "briefcase", "Zakelijke dienstverlening", "Groei zie je aan nieuwe mensen, nieuwe kantoren en nieuwe financiering. Precies de momenten waarop een bedrijf luistert.",
     [("Financieringsronde", "Er is budget vrijgemaakt om te groeien."), ("Nieuw kantoor", "Inrichting, IT en diensten moeten opnieuw."), ("Nieuwe directeur", "Een frisse blik en ruimte voor nieuwe partners.")]),
]

HOME = f"""
<section class="hero" data-dark>
<div class="glow" aria-hidden="true"></div>
<div class="wrap hero-in">
<div class="hero-txt">
<p class="eyebrow"><span class="dot"></span>Nieuw signaal gedetecteerd</p>
<h1><span class="ln">Verkopen begint niet koud.</span> <span class="ln"><em>Het begint bij het signaal.</em></span></h1>
<p class="lead">Je weet nooit wie jou op dit moment nodig heeft. Signal Hunters wel. Je ziet alle kansen in jouw sector, op volgorde van hoe warm ze zijn, met een voorzet om meteen in te stappen.</p>
<div class="ctas">{DEMO}<a class="ghost" href="hoe-het-werkt.html">Hoe het werkt {icon("arrow-right")}</a></div>
</div>
<div class="hero-vis">{radar()}{FEED_PANEL}</div>
</div>
{TICKER}
</section>

<section class="sec statement">
<div class="wrap">
<p class="eyebrow rv">/ Het probleem</p>
<p class="big-st" data-words>Je weet nooit wie jou nu nodig heeft. Dus bel je lijsten, plan je afspraken en hoop je op <em>het juiste moment.</em></p>
<div class="versus">
<div class="vs old rv"><p class="mono">Het oude patroon</p><ol><li>Een koude lijst kopen</li><li>Honderd keer bellen</li><li>Een afspraak die niets oplevert</li><li>Wachten en hopen</li></ol></div>
<div class="vs new rv"><p class="mono">Met Signal Hunters</p><ol><li>{icon("broadcast")}Een signaal komt binnen</li><li>{icon("fire")}Je ziet hoe warm de kans is</li><li>{icon("cursor-click")}Je krijgt een voorzet</li><li>{icon("lightning")}Eén klik en je zit erin</li></ol></div>
</div>
</div></section>

<section class="sec dark" data-dark id="zo-werkt-het">
<div class="wrap">
<div class="sec-h rv"><p class="eyebrow">/ Zo werkt het</p><h2 class="h2">Van signaal naar gesprek. <em>In drie stappen.</em></h2></div>
<div class="rv">{STORY}</div>
</div></section>

<section class="sec">
<div class="wrap">
<div class="sec-h split rv"><div><p class="eyebrow">/ Signalen</p><h2 class="h2">Elke verandering is <em>een opening.</em></h2></div>
<p class="lead">Een signaal is een moment waarop een bedrijf iets nodig heeft. Dit zijn voorbeelden van signalen die een koude prospect warm maken.</p></div>
<div class="bento">{BENTO}</div>
</div></section>

<section class="sec sectors">
<div class="wrap sec-h split rv"><div><p class="eyebrow">/ Sectoren</p><h2 class="h2">Jouw sector. <em>Jouw kansen.</em></h2></div>
<a class="ghost dark-ink" href="sectoren.html">Bekijk de sectoren {icon("arrow-right")}</a></div>
<div class="marq" aria-hidden="true"><div>{"".join(f'<span>{icon(i)}{n}</span>' for _, i, n, _, _ in SECTORS * 3)}</div></div>
</section>

<section class="kick" data-dark>
<div class="glow" aria-hidden="true"></div>
<div class="wrap">
<p class="eyebrow rv">/ Het juiste moment</p>
<p class="kick-t"><span class="ln">Geen afspraak.</span> <span class="ln">Geen lijstje.</span> <span class="ln"><em>Gewoon het juiste moment.</em></span></p>
</div></section>
"""

STEPS = [
    ("broadcast", "Signaal", "Er verandert iets bij een bedrijf",
     "Een gewonnen aanbesteding, een golf aan vacatures, een nieuwe vestiging. Signal Hunters ziet het zodra het gebeurt en zet het in jouw overzicht.",
     '<ul class="chips">' + "".join(f"<li>{s}</li>" for s in SIGNALS) + "</ul>"),
    ("fire", "Warmte", "Alles op volgorde van hoe warm het is",
     "Je ziet niet honderd losse namen, maar alle kansen in jouw sector op een rij. De warmste kans staat bovenaan, zodat je weet waar je begint.",
     f'<div class="ui feed static"><p class="ui-h"><span>Kansen in jouw sector</span><em class="st">Op warmte</em></p><ol class="frows">{"".join(feed_row(*f) for f in FEED[:4])}</ol><p class="tag">Voorbeeld</p></div>'),
    ("cursor-click", "Voorzet", "Klik en je zit erin",
     "Je ziet wat er veranderd is, waarom het jouw kans is en je krijgt een voorzet om te sturen. Geen afspraak, geen lijstje, gewoon het juiste moment.",
     detail_card(big=True)),
]

HOE = head("Hoe het werkt", "Van signaal naar gesprek. <em>In drie stappen.</em>",
           "Signal Hunters ziet wat er verandert, zet het op volgorde van hoe warm het is en geeft je een voorzet om meteen in te stappen.") + f"""
<section class="sec"><div class="wrap steps">
{"".join(f'''<article class="step rv"><div class="step-txt"><p class="mono"><span>0{k + 1}</span>{icon(i)}{l}</p><h2 class="h2">{t}</h2><p class="lead">{d}</p></div><div class="step-vis">{v}</div></article>''' for k, (i, l, t, d, v) in enumerate(STEPS))}
</div></section>
<section class="sec dark" data-dark><div class="wrap">
<div class="sec-h rv"><p class="eyebrow">/ Het verschil</p><h2 class="h2">Niet harder bellen. <em>Slimmer timen.</em></h2></div>
<div class="versus on-dark">
<div class="vs old rv"><p class="mono">Zonder signaal</p><ol><li>Je belt op goed geluk</li><li>Je hoort pas van een project als de concurrent er al zit</li><li>Je weet niet wie nu budget heeft</li><li>Je opvolging hangt af van wie er tijd heeft</li></ol></div>
<div class="vs new rv"><p class="mono">Met Signal Hunters</p><ol><li>{icon("eye")}Je ziet het moment waarop iets verandert</li><li>{icon("target")}Je bent er vroeg bij</li><li>{icon("fire")}Je begint bij de warmste kans</li><li>{icon("chat-circle-text")}Je hebt meteen een voorzet</li></ol></div>
</div></div></section>
"""

SECT = head("Sectoren", "Jouw sector. <em>Jouw kansen.</em>",
            "Elke sector heeft zijn eigen signalen. Hieronder zie je per sector voorbeelden van momenten waarop een bedrijf iets nodig heeft.") + f"""
<section class="sec"><div class="wrap">
<nav class="sec-nav rv" aria-label="Sectoren">{"".join(f'<a href="#{s}">{icon(i)}{n}</a>' for s, i, n, _, _ in SECTORS)}</nav>
{"".join(f'''<article class="sector rv" id="{s}"><div class="sector-txt"><p class="mono"><span>0{k + 1}</span>{icon(i)}Sector</p><h2 class="h2">{n}</h2><p class="lead">{intro}</p></div>
<div class="ui sigs"><p class="ui-h"><span>Signalen in {n.lower()}</span><em class="st live">Live</em></p><ol>{"".join(f'<li><span class="n">0{j + 1}</span><span><b>{t}</b><small>Waarom jouw kans: {w}</small></span></li>' for j, (t, w) in enumerate(sigs))}</ol><p class="tag">Voorbeeld</p></div></article>''' for k, (s, i, n, intro, sigs) in enumerate(SECTORS))}
<p class="note rv">Staat jouw sector er niet tussen? In de demo kijken we naar de signalen die voor jou tellen.</p>
</div></section>
"""

CHECK = ["We bellen vooral uit gekochte lijsten", "We horen pas van projecten als de concurrent er al zit", "We weten niet welke prospects nu budget hebben",
         "Opvolging hangt af van wie er tijd heeft", "We missen kansen in onze eigen regio"]
EXPECT = [("calendar-blank", "Plan een moment", "Kies een tijd die jou uitkomt."), ("eye", "Bekijk jouw sector", "We laten zien hoe signalen in jouw sector eruitzien."),
          ("lightning", "Zie de voorzet", "Van signaal naar voorzet, op een voorbeeld uit jouw markt.")]
FAQ = [("Wat is een signaal?", "Een moment waarop er iets verandert bij een bedrijf, zoals een gewonnen aanbesteding, een nieuwe vestiging of een golf aan vacatures. Op zo'n moment heeft een bedrijf vaak iets nodig."),
       ("Wat betekent warm?", "Hoe warmer de kans, hoe hoger hij in jouw overzicht staat. Zo begin je altijd bij de kans waar nu het meeste speelt."),
       ("Wat is een voorzet?", "Een korte uitleg van wat er veranderd is en waarom het jouw kans is, met een opzet voor je eerste bericht."),
       ("Werkt het voor mijn sector?", "Op deze site zie je voorbeelden uit bouw, installatie, logistiek en zakelijke dienstverlening. In de demo kijken we naar jouw sector.")]

BOOK = (f'<div class="book-frame"><iframe title="Plan een demo" src="{CAL}?hide_gdpr_banner=1" loading="lazy"></iframe></div>' if CAL else
        f'<div class="book-empty">{icon("calendar-blank")}<p class="mono">Online agenda</p><p><b>De agenda wordt hier gekoppeld.</b>Zodra die live staat, plan je hier direct een demo.</p></div>')

CONTACT = f"""
<section class="hero hero-contact" data-dark>{radar(((68, 30), (30, 66)))}
<div class="wrap hero-in contact-in">
<div class="hero-txt"><p class="eyebrow">/ Demo</p><h1>Zie jouw kansen. <em>Live.</em></h1>
<p class="lead">In een demo laten we zien hoe Signal Hunters werkt voor jouw sector: van het eerste signaal tot de voorzet.</p>
<ul class="proof">{"".join(f'<li>{icon("check")}<span>{p}</span></li>' for p in ["Het kansenoverzicht van jouw sector", "Hoe een signaal een warme kans wordt", "Hoe de voorzet werkt"])}</ul></div>
<div class="book" id="plannen">{BOOK}</div>
</div></section>

<section class="sec"><div class="wrap check-wrap">
<div class="rv"><p class="eyebrow">/ Check</p><h2 class="h2">Hoe koud is <em>jouw pipeline?</em></h2><p class="lead">Vink aan wat je herkent.</p></div>
<div class="check rv" data-check>
<ul>{"".join(f'<li><label><input type="checkbox"><span class="box">{icon("check")}</span><span>{c}</span></label></li>' for c in CHECK)}</ul>
<div class="ring-wrap"><svg class="ring" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"/><circle class="val" cx="60" cy="60" r="52" pathLength="100"/></svg>
<p class="ring-n"><b data-n>0</b><span>van 5</span></p><p class="ring-t" data-t aria-live="polite">Vink aan wat je herkent.</p></div>
</div></div></section>

<section class="sec dark" data-dark><div class="wrap">
<div class="sec-h rv"><p class="eyebrow">/ Wat je kunt verwachten</p><h2 class="h2">Zo verloopt <em>een demo.</em></h2></div>
<div class="expect">{"".join(f'<article class="rv"><p class="mono"><span>0{k + 1}</span>{icon(i)}</p><h3>{t}</h3><p>{d}</p></article>' for k, (i, t, d) in enumerate(EXPECT))}</div>
</div></section>

<section class="sec"><div class="wrap faq">
<div class="rv"><p class="eyebrow">/ Vragen</p><h2 class="h2">Goed om <em>te weten.</em></h2></div>
<div class="rv">{"".join(f'<details><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for q, a in FAQ)}</div>
</div></section>
"""

PAGES = {
    "index": ("Signal Hunters | Verkopen begint bij het signaal", "Zie alle kansen in jouw sector op volgorde van hoe warm ze zijn, met een voorzet om meteen in te stappen.", HOME),
    "hoe-het-werkt": ("Hoe het werkt | Signal Hunters", "Van signaal naar warmte naar voorzet: zo werkt Signal Hunters.", HOE),
    "sectoren": ("Sectoren | Signal Hunters", "Voorbeelden van signalen per sector: bouw, installatie, logistiek en zakelijke dienstverlening.", SECT),
    "contact": ("Plan een demo | Signal Hunters", "Plan een demo en zie hoe Signal Hunters werkt voor jouw sector.", CONTACT),
}


def page(slug, title, desc, body):
    url = BASE if slug == "index" else f"{BASE}{slug}.html"
    links = "".join(f'<a href="{s}.html"{" aria-current=page" if s == slug else ""}>{t}</a>' for s, t in NAV)
    return f"""<!doctype html><html lang="nl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Signal Hunters"><meta property="og:locale" content="nl_NL">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta name="theme-color" content="#050506"><link rel="icon" href="img/mark.svg">
<link rel="preload" href="fonts/roboto-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/roboto-700.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style><script>document.documentElement.classList.add('js')</script></head><body>
<div class="frame">
<header class="nav"><div class="bar">{LOGO}<nav class="links" id="menu">{links}</nav>
<div class="nav-r">{pill("Plan een demo", "contact.html#plannen", "sm")}
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span></button></div></div></header>
<main>{body}</main>
<footer class="site-foot" data-dark>
<div class="wrap foot-cta"><p class="foot-big">Stop met koud bellen. <em>Begin bij het signaal.</em></p>{DEMO}</div>
<div class="wrap foot">
<div class="foot-brand">{LOGO}<p>Alle kansen in jouw sector, op volgorde van hoe warm ze zijn. Met een voorzet om meteen in te stappen.</p></div>
<nav aria-label="Footer"><p class="fh">Pagina's</p>{"".join(f'<a href="{s}.html">{t}</a>' for s, t in NAV)}</nav>
<div><p class="fh">Sectoren</p>{"".join(f'<a href="sectoren.html#{s}">{n}</a>' for s, _, n, _, _ in SECTORS)}</div>
<div><p class="fh">Demo</p><a href="contact.html#plannen">Plan een demo</a><a href="contact.html">Pipeline-check</a></div>
</div>
<div class="wrap legal"><span>&copy; {YEAR} Signal Hunters · Conceptversie</span>
<a class="powered" href="https://funnelbricks.com" rel="noopener" target="_blank">Powered by <img src="img/funnelbricks.svg" alt="" width="18" height="18"><b>Funnelbricks</b></a></div></footer>
</div>
<script src="js/site.js?v={VER}" defer></script></body></html>"""


if __name__ == "__main__":
    (ROOT / "img" / "mark.svg").write_text(MARK.replace('class="mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace("currentColor", "#03439b").replace("var(--blue-l)", "#3d7bff"), encoding="utf-8")
    VER = hashlib.md5((ROOT / "css/site.css").read_bytes() + (ROOT / "js/site.js").read_bytes()).hexdigest()[:8]
    ICONS = {f.stem: f.read_text(encoding="utf-8").replace("<svg ", '<svg aria-hidden="true" focusable="false" ') for f in (ROOT / "icons").glob("*.svg")}
    CSS = " ".join(l.strip() for l in ((ROOT / "css/fonts.css").read_text(encoding="utf-8") + (ROOT / "css/site.css").read_text(encoding="utf-8")).splitlines() if l.strip())
    for slug, (t, d, b) in PAGES.items():
        html = page(slug, t, d, b)
        html = re.sub(r'<i class="ph ph-([a-z-]+)"([^>]*)></i>', lambda m: f'<i class="ph ph-{m[1]}"{m[2]}>{ICONS[m[1]]}</i>', html)
        assert not re.search("[\u2014\u2013]", html), f"em/en dash in {slug}"
        for ref in re.findall(r'(?:href|src)="([^"#:?]+\.(?:html|webp|css|js|svg|woff2))', html):
            assert (ROOT / ref).exists() or ref[:-5] in PAGES, f"{slug}: missing {ref}"
        for anchor in re.findall(r'href="([a-z-]+)\.html#([a-z-]+)"', html):
            assert f'id="{anchor[1]}"' in PAGES[anchor[0]][2], f"{slug}: missing anchor {anchor}"
        (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")
    NL = chr(10)
    (ROOT / "robots.txt").write_text(NL.join(["User-agent: *", "Disallow: /", ""]), encoding="utf-8")  # concept: flip at go-live
    print("built", len(PAGES), "pages, v", VER)
