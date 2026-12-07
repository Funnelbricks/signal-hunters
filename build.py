"""Signal Hunters concept site generator. Edit content here, run `python build.py`, commit the HTML.
Look: Harmonic (type, blue, sticky product window, dotted wordmark), Shield (dark HUD, bracket buttons, news bar),
Saronic (announcement bar, slate power block), Profound (hairline grid, centred fading statement, gauge + data table)."""
import hashlib, json, pathlib, re

ROOT = pathlib.Path(__file__).parent
BASE = "https://funnelbricks.github.io/signal-hunters/"  # change when the own domain goes live
CAL = ""  # Calendly URL from the client; empty shows the 'agenda volgt' placeholder
YEAR = 2026
VER = "dev"
CSS = ""

NAV = [("index", "Home"), ("hoe-het-werkt", "Hoe het werkt"), ("sectoren", "Sectoren"), ("contact", "Demo")]
# Logo = monoline vector rebuilt from the client's file by brand/logo.py (strokes follow currentColor).
_svg = lambda f, cls: (ROOT / "img" / f).read_text(encoding="utf-8").replace('xmlns="http://www.w3.org/2000/svg" ', f'class="{cls}" aria-hidden="true" ')
LOGO = f'<a class="logo" href="index.html" aria-label="Signal Hunter, naar home">{_svg("logo.svg", "lockup")}</a>'


def icon(name):
    return f'<i class="ph ph-{name}" aria-hidden="true"></i>'


def btn(label, href, cls="solid"):
    return f'<a class="btn {cls}" href="{href}">{label}{icon("arrow-up-right")}</a>'


DEMO = btn("Plan een demo", "contact.html#plannen")
EX = '<span class="tag">Fictief voorbeeld</span>'

# Example opportunities. Fictional companies, always labelled 'Fictief voorbeeld'. Each case = one signal worked out in full.
CASES = [
    dict(id="verhoef", n="Verhoef & Lamers Bouw", city="'s-Hertogenbosch", sec="Bouw", foto="bouw", v=94, t="08:14", d="€ 4,2 mln",
         s="Aanbesteding gewonnen: renovatie van drie basisscholen",
         change="De gemeente gunt Verhoef & Lamers de renovatie en verduurzaming van drie basisscholen. Het werk start in de meivakantie en moet klaar zijn voor het nieuwe schooljaar.",
         why=[("Extra vakmensen", "Drie locaties tegelijk in veertien weken. Er zijn timmerlieden, installateurs en uitvoerders nodig die nu nog niet op de loonlijst staan."),
              ("Materiaal op tijd", "Kozijnen, isolatie en installaties hebben levertijden. De inkoop wordt de komende weken vastgelegd."),
              ("Vaste deadline", "Na de zomer moeten de leerlingen terug. Uitstel kan niet, dus partners die snel kunnen leveren krijgen voorrang.")],
         voor="Uitzend- en detacheringsbureaus, bouwmaterialen, steigerbouw", wie="Projectleider en inkoper", wanneer="De komende 3 tot 6 weken",
         als="Detacheringsbureau in de bouw",
         msg="Gefeliciteerd met de gunning van de drie scholen. Met oplevering voor het nieuwe schooljaar wordt de planning krap. Wij hebben timmerlieden en uitvoerders die in mei kunnen starten. Zal ik deze week drie profielen sturen?"),
    dict(id="kortveld", n="Kortveld Installatietechniek", city="Apeldoorn", sec="Installatie", foto="installatie", v=89, t="09:02", d="+14 vacatures",
         s="14 vacatures in drie weken, waarvan 6 voor warmtepompmonteurs",
         change="Kortveld plaatst in drie weken veertien vacatures. Tegelijk meldt het bedrijf een raamcontract voor de verduurzaming van 900 huurwoningen in de regio.",
         why=[("Personeel nu nodig", "Zes monteurs vind je niet in een week. Detachering en omscholing zijn direct welkom."),
              ("Meer bussen en gereedschap", "Elke nieuwe monteur heeft een ingerichte bedrijfsbus en gereedschap nodig."),
              ("Inkoop schaalt op", "900 woningen betekent grote volumes warmtepompen en installatiemateriaal.")],
         voor="Technische detachering, opleiders, leasemaatschappijen, groothandels", wie="Operationeel manager en HR", wanneer="Nu, zolang de vacatures openstaan",
         als="Technisch detacheerder",
         msg="Ik zag dat jullie flink werven voor warmtepompmonteurs. Wij hebben ervaren monteurs die binnen twee weken kunnen beginnen. Zal ik drie profielen sturen?"),
    dict(id="brandhorst", n="Brandhorst Logistics", city="Venlo", sec="Logistiek", foto="logistiek", v=86, t="10:47", d="22.000 m²",
         s="Nieuw distributiecentrum van 22.000 m² in Venray",
         change="Brandhorst Logistics neemt een nieuw distributiecentrum van 22.000 m² in gebruik. Het moet in het tweede kwartaal draaien voor een nieuwe webwinkelklant.",
         why=[("Inrichting", "Stellingen, heftrucks, laaddocks en beveiliging moeten er voor de opening staan."),
              ("Personeel", "Een nieuw distributiecentrum draait op tientallen orderpickers en teamleiders."),
              ("Systemen", "Een nieuwe klant vraagt vaak om aanpassingen in software, scanners en netwerk.")],
         voor="Intralogistiek, uitzendbureaus, beveiliging, IT", wie="Facilitair manager en vestigingsmanager", wanneer="Voor de opening in het tweede kwartaal",
         als="Leverancier van magazijninrichting",
         msg="Mooi nieuws over het nieuwe distributiecentrum in Venray. Met een opening in het tweede kwartaal moet de inrichting snel rond zijn. Wij leveren en monteren stellingen binnen acht weken. Zullen we volgende week ter plekke kijken?"),
    dict(id="ruyterwaard", n="De Ruyterwaard Infra", city="Zwolle", sec="Infra", foto="infra", v=79, t="11:30", d="380 woningen",
         s="Vergunning voor het bouwrijp maken van een nieuwe wijk",
         change="De omgevingsvergunning voor het bouwrijp maken van een wijk met 380 woningen is verleend. De Ruyterwaard is de aannemer en begint over zes weken.",
         why=[("Materieel", "Graafmachines, shovels en bouwketen worden voor maanden gehuurd."),
              ("Grond en riolering", "Zand, buizen en putten worden nu besteld."),
              ("Veilig werken", "Verkeersmaatregelen en bouwhekken moeten er vanaf de eerste dag staan.")],
         voor="Materieelverhuur, grond- en rioleringsmateriaal, verkeersbegeleiding", wie="Werkvoorbereider en hoofduitvoerder", wanneer="De komende 6 weken, voor de start",
         als="Verhuurder van grondverzetmaterieel",
         msg="Gefeliciteerd met de vergunning voor de nieuwe wijk. Over zes weken gaat het materieel draaien. Wij kunnen graafmachines en keten op tijd op locatie zetten. Zal ik een voorstel maken?"),
    dict(id="noordkade", n="Noordkade Accountants", city="Groningen", sec="Zakelijk", foto="zakelijk", v=73, t="13:05", d="120 werkplekken",
         s="Fusie met twee kantoren en verhuizing naar een nieuw pand",
         change="Noordkade Accountants fuseert met twee kantoren in de regio en verhuist naar een nieuw pand aan de Oosterhaven met 120 werkplekken.",
         why=[("Inrichting", "Een nieuw kantoor vraagt om meubilair, akoestiek en vergaderruimtes."),
              ("IT en telefonie", "Drie kantoren gaan naar een netwerk, een telefooncentrale en een manier van werken."),
              ("Facilitair", "Schoonmaak, catering en beveiliging worden opnieuw ingekocht.")],
         voor="Kantoorinrichters, IT-dienstverleners, facilitaire bedrijven", wie="Operationeel directeur", wanneer="Tijdens de voorbereiding van de verhuizing",
         als="IT-dienstverlener",
         msg="Ik las over de fusie en de verhuizing naar de Oosterhaven. Drie kantoren in een netwerk samenbrengen is een flinke klus. Wij hebben zulke samenvoegingen vaker gedaan. Zullen we een halfuur over de planning praten?"),
    dict(id="esveld", n="Van Esveld Metaaltechniek", city="Eindhoven", sec="Industrie", foto="industrie", v=68, t="14:21", d="€ 3,1 mln",
         s="Investering in een nieuwe lasersnijlijn en een grotere hal",
         change="Van Esveld investeert € 3,1 miljoen in een nieuwe lasersnijlijn en breidt de productiehal uit met 2.500 m².",
         why=[("Bouw en stroom", "Een grotere hal en zware machines vragen om een zwaardere aansluiting en aanpassingen in de vloer."),
              ("Mensen", "Een extra lijn draait op operators en onderhoudsmonteurs."),
              ("Onderhoud", "Nieuwe machines vragen om service- en onderhoudscontracten.")],
         voor="Elektrotechniek, technische detachering, onderhoudsbedrijven", wie="Technisch directeur", wanneer="Nu, tijdens de voorbereiding van de bouw",
         als="Elektrotechnisch installateur",
         msg="Ik zag dat jullie investeren in een nieuwe laserlijn en de hal uitbreiden. Zo'n lijn vraagt vaak om een zwaardere aansluiting. Wij regelen dat van aanvraag tot oplevering. Zullen we even bellen?"),
]
OPP = CASES  # hero lock, ranking and table read the same examples
HOT = CASES[0]
OPP_JSON = json.dumps([{k: o[k] for k in ('n', 's', 'd', 'v')} for o in OPP], ensure_ascii=False).replace("'", "&#39;")


# ---------- hero: dot field + scanline + target lock (canvas + DOM overlay) ----------
HERO = f"""<section class="hero" data-dark>
<img class="hero-img" src="img/foto-hero.webp" alt="" fetchpriority="high">
<canvas class="field" data-field aria-hidden="true"></canvas>
<div class="lock" data-lock aria-hidden="true"><span class="c tl"></span><span class="c tr"></span><span class="c bl"></span><span class="c br"></span>
<div class="callout"><p class="co-k">Doel <b data-k="id">0417</b><span class="tag">Fictief</span></p><p class="co-n" data-k="n">{OPP[0]["n"]}</p><p class="co-s" data-k="s">{OPP[0]["s"]}</p>
<div class="co-box"><span><small>Signaal</small><b data-k="d">{OPP[0]["d"]}</b></span><span><small>Warmte</small><b data-k="v">{OPP[0]["v"]}</b></span></div></div></div>
<div class="hud" aria-hidden="true"><span>[Scan actief]</span><span data-clock>08:14:00</span><span>Sector: alle</span></div>
<div class="wrap hero-in">
<h1><span>Verkopen begint niet koud.</span> <span class="dim">Het begint bij het signaal.</span></h1>
<div class="hero-side"><p class="mono">[Signal Hunters]</p><p>Je weet nooit wie jou op dit moment nodig heeft. Signal Hunters wel. Alle kansen in jouw sector, op volgorde van hoe warm ze zijn.</p>
<div class="row">{DEMO}{btn("Hoe het werkt", "hoe-het-werkt.html", "line")}</div></div>
</div></section>"""


# ---------- product window (Harmonic style), three views ----------
def win(title, body, cls=""):
    return f'<div class="win {cls}"><p class="win-h"><span class="dots"><i></i><i></i><i></i></span><span>{title}</span><span class="win-s">Live</span></p><div class="win-b">{body}</div></div>'


def view_signal():
    rows = "".join(f'<li class="{"new" if k == 0 else ""}"><span class="t">{o["t"]}</span><span class="nm"><b>{o["n"]}</b><small>{o["s"]}</small></span><span class="st">{"Nieuw" if k == 0 else "Gezien"}</span></li>' for k, o in enumerate(OPP[:5]))
    return f'<p class="wl">Binnengekomen vandaag</p><ol class="wlist sig">{rows}</ol>{EX}'


def view_rank():
    rows = "".join(f'<li style="--v:{o["v"]}"><span class="sc">{o["v"]}</span><span class="nm"><b>{o["n"]}</b><small>{o["sec"]}</small></span><span class="hb"><i></i></span></li>' for o in sorted(OPP, key=lambda o: -o["v"])[:5])
    return f'<p class="wl">Gesorteerd op warmte</p><ol class="wlist rank">{rows}</ol>{EX}'


def view_detail(c=HOT):
    why = "".join(f'<li><span class="n">0{k + 1}</span><span><b>{t}</b> {d}</span></li>' for k, (t, d) in enumerate(c["why"]))
    return f"""<div class="dt-h"><div><p class="wl">{c["n"]} · {c["city"]}</p><p class="dt-n">{c["s"]}</p></div><p class="dt-v"><b>{c["v"]}</b><small>Warmte</small></p></div>
<p class="wl">Waarom dit jouw kans is</p><ol class="why">{why}</ol>
<p class="wl">Jouw voorzet</p><p class="msg">{c["msg"]}</p>
<p class="send"><span>Verstuur voorzet</span><span>1 klik</span></p>{EX}"""


STEPS = [("Signaal", "Er verandert iets bij een bedrijf", "Een gewonnen aanbesteding, een golf aan vacatures, een nieuwe vestiging. Signal Hunters ziet het zodra het gebeurt.", "Signalen / vandaag", view_signal()),
         ("Warmte", "Alles op volgorde van hoe warm het is", "Geen lange lijst met namen, maar alle kansen in jouw sector op een rij. De warmste staat bovenaan.", "Kansen / jouw sector", view_rank()),
         ("Voorzet", "Klik en je zit erin", "Je ziet wat er veranderd is, waarom het jouw kans is en je krijgt een voorzet. Eén klik en je zit erin.", "Kans / " + HOT["n"], view_detail())]

SCROLLY = f"""<div class="scrolly" data-scrolly data-step="1">
<div class="sc-steps">{"".join(f'<article class="sc-step" data-s="{k + 1}"><p class="mono">0{k + 1} / {l}</p><h3>{t}</h3><p>{d}</p><div class="m-only">{win(wt, v)}</div></article>' for k, (l, t, d, wt, v) in enumerate(STEPS))}</div>
<div class="sc-stage" aria-hidden="true">{"".join(win(wt, v, f"v{k + 1}") for k, (_, _, _, wt, v) in enumerate(STEPS))}</div>
</div>"""


# ---------- signal type cards (Shield: graphic top, white foot) ----------
def tile(kind):
    """Small HUD graphic per signal type, pure SVG."""
    g = {
        "tender": '<rect x="70" y="26" width="100" height="134" class="ln"/>' + "".join(f'<line x1="86" x2="{150 - (k % 3) * 18}" y1="{52 + k * 16}" y2="{52 + k * 16}" class="ln"/>' for k in range(5)) + '<circle cx="166" cy="146" r="28" class="ac"/><text x="166" y="150" class="tx" text-anchor="middle">GEGUND</text>',
        "people": "".join(f'<circle cx="{46 + (k % 8) * 21}" cy="{42 + (k // 8) * 26}" r="5" class="{"ac f" if k in (3, 9, 12, 18, 21, 26, 30, 35) else "ln"}"/>' for k in range(40)),
        "site": '<circle cx="120" cy="95" r="64" class="ln"/><circle cx="120" cy="95" r="38" class="ln"/><circle cx="120" cy="95" r="9" class="ac f"/><line x1="36" x2="204" y1="95" y2="95" class="ln"/><line x1="120" x2="120" y1="16" y2="174" class="ln"/><text x="134" y="84" class="tx">NIEUW</text>',
        "permit": '<rect x="60" y="30" width="120" height="130" class="ln"/><path d="M92 104 l20 20 l40 -46" class="ac"/><text x="120" y="60" class="tx" text-anchor="middle">VERLEEND</text>',
        "money": "".join(f'<rect x="{50 + k * 30}" y="{160 - h}" width="18" height="{h}" class="{"ac f" if k == 4 else "ln"}"/>' for k, h in enumerate((30, 46, 40, 70, 124))) + '<line x1="40" x2="200" y1="160" y2="160" class="ln"/>',
    }[kind]
    return f'<svg viewBox="0 0 240 190" aria-hidden="true">{g}</svg>'


TYPES = [
    ("tender", "Aanbesteding", "Een gewonnen aanbesteding", "Er is budget, een deadline en straks een tekort aan mensen en materiaal."),
    ("people", "Vacatures", "Een golf aan vacatures", "Een bedrijf dat hard werft, groeit. En groei vraagt om leveranciers."),
    ("site", "Vestiging", "Een nieuwe vestiging", "Nieuwe locatie, nieuwe inrichting, nieuwe partners."),
    ("permit", "Vergunning", "Een verleende vergunning", "Het project mag beginnen. Nu worden de keuzes gemaakt."),
    ("money", "Investering", "Een nieuwe investering", "Er is geld vrijgemaakt en dat moet ergens heen."),
]
CARDS = "".join(f'<article class="card rv"><div class="card-g"><p class="mono">[0{k + 1}] {l}</p>{tile(i)}</div><div class="card-f"><h3>{t}</h3><p>{d}</p></div></article>' for k, (i, l, t, d) in enumerate(TYPES))


# ---------- gauge + table (Profound) ----------
def gauge(v, label="Warmte", attr=""):
    ticks = "".join(f'<line x1="100" y1="12" x2="100" y2="{20 if k % 5 else 27}" transform="rotate({-120 + k * 6} 100 100)"/>' for k in range(41))
    return f"""<div class="gauge"{attr}><svg viewBox="0 0 200 160" aria-hidden="true"><g class="tk">{ticks}</g>
<path class="arc" d="M37.6 136 A72 72 0 1 1 162.4 136" pathLength="100"/><path class="arc val" d="M37.6 136 A72 72 0 1 1 162.4 136" pathLength="100" style="--v:{v}"/></svg>
<p class="g-n"><b data-g>{v}</b><small>{label}</small></p></div>"""


TABLE = f"""<div class="tbl" role="table" aria-label="Voorbeeld van kansen">
<div class="tr th" role="row"><span role="columnheader">Bedrijf</span><span role="columnheader">Signaal</span><span role="columnheader">Sector</span><span role="columnheader">Tijd</span><span role="columnheader">Warmte</span></div>
{"".join(f'<div class="tr" role="row" style="--v:{o["v"]}"><span role="cell"><b>{o["n"]}</b></span><span role="cell">{o["s"]}</span><span role="cell">{o["sec"]}</span><span role="cell">{o["t"]}</span><span role="cell" class="w"><i></i>{o["v"]}</span></div>' for o in OPP)}
</div>"""

SECTORS = [
    ("bouw", "Bouw", "Projecten worden gegund, vergund en gepland. Wie dat als eerste ziet, zit aan tafel voordat het project start.",
     [("Aanbesteding gewonnen", "Extra mensen, materiaal en een strakke planning nodig."), ("Omgevingsvergunning verleend", "Het project kan starten, keuzes worden nu gemaakt."), ("Nieuwe projectleider gestart", "Een nieuwe beslisser die zijn eigen partners kiest.")]),
    ("installatie", "Installatietechniek", "Krapte op de arbeidsmarkt en grote projecten maken timing alles. Een vacaturegolf zegt meer dan een koude lijst.",
     [("Vacaturegolf", "Ze groeien sneller dan ze kunnen bijbenen."), ("Groot onderhoudscontract", "Jarenlang werk, dus jarenlang behoefte aan materiaal en mensen."), ("Overname afgerond", "Nieuwe eigenaar, nieuwe afspraken met leveranciers.")]),
    ("logistiek", "Logistiek", "Nieuwe hubs, extra routes en groeiende volumes. Elke uitbreiding brengt nieuwe behoeften mee.",
     [("Nieuwe vestiging", "Inrichting, personeel en systemen moeten geregeld worden."), ("Investering in wagenpark", "Onderhoud, verzekering en planning schalen mee."), ("Nieuwe grote klant", "Meer volume betekent meer capaciteit.")]),
    ("zakelijk", "Zakelijke dienstverlening", "Groei zie je aan nieuwe mensen, nieuwe kantoren en nieuwe financiering. Precies de momenten waarop een bedrijf luistert.",
     [("Financieringsronde", "Er is budget vrijgemaakt om te groeien."), ("Nieuw kantoor", "Inrichting, IT en diensten moeten opnieuw."), ("Nieuwe directeur", "Een frisse blik en ruimte voor nieuwe partners.")]),
    ("industrie", "Industrie", "Nieuwe machines, grotere hallen en extra ploegen. Een investering in productie raakt bijna elke leverancier.",
     [("Investering in een nieuwe lijn", "Stroom, vloer, montage en onderhoud moeten geregeld worden."), ("Extra ploeg", "Meer operators en technici nodig, vaak op korte termijn."), ("Nieuwe certificering", "Processen en apparatuur moeten aan nieuwe eisen voldoen.")]),
]
SECTOR_FOTO = {"bouw": "bouw", "installatie": "installatie", "logistiek": "logistiek", "zakelijk": "zakelijk", "industrie": "industrie"}


def case_panel(k, c):
    why = "".join(f'<li><span class="n">0{j + 1}</span><b>{t}</b><span>{d}</span></li>' for j, (t, d) in enumerate(c["why"]))
    meta = "".join(f'<div><p class="wl">{l}</p><p>{v}</p></div>' for l, v in (("Kans voor", c["voor"]), ("Wie benader je", c["wie"]), ("Wanneer", c["wanneer"])))
    return f"""<article class="case" id="case-{c["id"]}" role="tabpanel" aria-labelledby="tab-{c["id"]}"{"" if k == 0 else " hidden"}>
<div class="case-img"><img src="img/foto-{c["foto"]}.webp" alt="" loading="{"eager" if k == 0 else "lazy"}"><p class="case-chips"><span>{c["sec"]}</span><span>{c["city"]}</span><span>Gezien {c["t"]}</span></p>
<p class="case-v"><b>{c["v"]}</b><small>Warmte</small></p></div>
<div class="case-b"><p class="wl">{c["n"]}</p><h3>{c["s"]}</h3>
<div class="case-sec"><p class="wl">Wat is er veranderd</p><p class="case-change">{c["change"]}</p></div>
<div class="case-sec"><p class="wl">Waarom dit jouw kans is</p><ol class="case-why">{why}</ol></div>
<div class="case-meta">{meta}</div>
<div class="case-voorzet"><p class="wl">Jouw voorzet <span>als {c["als"].lower()}</span></p><p class="msg">{c["msg"]}</p><p class="send"><span>Verstuur voorzet</span><span>1 klik</span></p></div>
{EX}</div></article>"""


EXPLORER = f"""<div class="explorer rv" data-explorer>
<div class="ex-list" role="tablist" aria-label="Voorbeelden van kansen" aria-orientation="vertical">
{"".join(f'<button class="ex-item" role="tab" id="tab-{c["id"]}" aria-controls="case-{c["id"]}" aria-selected="{str(k == 0).lower()}" tabindex="{0 if k == 0 else -1}" style="--v:{c["v"]}"><span class="ex-v">{c["v"]}</span><span class="ex-t"><b>{c["n"]}</b><small>{c["sec"]} · {c["s"].split(":")[0]}</small></span><span class="ex-hb"><i></i></span></button>' for k, c in enumerate(CASES))}
</div>
<div class="ex-panels">{"".join(case_panel(k, c) for k, c in enumerate(CASES))}</div>
</div>"""


def sec_head(k, title, side=""):
    return f'<div class="sh rv"><p class="mono">[{k}]</p><h2>{title}</h2>{f"<p class=sh-side>{side}</p>" if side else ""}</div>'


SLATE = f"""<section class="slate" data-dark><img class="slate-img" src="img/foto-slate.webp" alt="" loading="lazy"><div class="wrap">
<p class="mono">[Het juiste moment]</p>
<p class="slate-t"><span>Geen afspraak.</span> <span>Geen lijstje.</span> <span class="hl">Gewoon het juiste moment.</span></p>
<div class="row">{DEMO}</div></div></section>"""

HOME = f"""{HERO}
<section class="statement"><div class="wrap">
<p class="mono rv">[Het probleem]</p>
<p class="st-t" data-words>Verkopen aan bedrijven begint vaak koud. Je weet nooit wie jou op dit moment nodig heeft. Dus bel je lijsten en hoop je op het juiste moment. <span class="hl">Signal Hunters ziet dat moment wel.</span></p>
</div></section>

<section class="blue-sec" data-dark id="voorbeelden"><div class="wrap">
{sec_head("Voorbeelden", "Klik op een kans.", "Zo ziet een signaal eruit in Signal Hunters: wat er veranderd is, waarom het jouw kans is, wie je benadert en welke voorzet je krijgt. Alle bedrijven zijn fictieve voorbeelden.")}
{EXPLORER}
</div></section>

<section class="light" id="zo-werkt-het"><div class="wrap">
{sec_head("Zo werkt het", "Van signaal naar gesprek.", "Drie stappen. Geen koude lijst, geen afspraak die niets oplevert.")}
{SCROLLY}
</div></section>

<section class="white" id="signalen"><div class="wrap">
{sec_head("Signalen", "Elke verandering is een opening.", "Een signaal is een moment waarop een bedrijf iets nodig heeft. Dit zijn voorbeelden van signalen die een koude prospect warm maken.")}
<div class="cards">{CARDS}</div>
</div></section>

<section class="light data" id="warmte"><div class="wrap">
{sec_head("Warmte", "Je ziet meteen waar je begint.", "Elke kans krijgt een warmte. Hoe hoger, hoe meer er nu speelt.")}
<div class="data-grid rv"><div class="panel g-panel"><p class="mono">Warmste kans vandaag</p>{gauge(HOT["v"])}<p class="g-foot"><b>{HOT["n"]}</b> {HOT["d"]}</p>{EX}</div>
<div class="panel"><p class="mono">Kansen in jouw sector</p>{TABLE}{EX}</div></div>
</div></section>

{SLATE}
"""


def head(k, h1, lead, foto="slate"):
    return f"""<section class="hero hero-sm" data-dark><img class="hero-img" src="img/foto-{foto}.webp" alt=""><canvas class="field" data-field aria-hidden="true"></canvas>
<div class="hud" aria-hidden="true"><span>[{k}]</span><span data-clock>08:14:00</span></div>
<div class="wrap hero-in"><h1>{h1}</h1><div class="hero-side"><p>{lead}</p></div></div></section>"""


HOE = head("Hoe het werkt", "<span>Van signaal</span> <span class='dim'>naar gesprek.</span>",
           "Signal Hunters ziet wat er verandert, zet het op volgorde van hoe warm het is en geeft je een voorzet om meteen in te stappen.") + f"""
<section class="light"><div class="wrap">
{"".join(f'''<article class="big-step rv"><p class="bs-n" aria-hidden="true">0{k + 1}</p><div class="bs-t"><p class="mono">[0{k + 1} / {l}]</p><h2>{t}</h2><p>{d}</p></div><div class="bs-w">{win(wt, v)}</div></article>''' for k, (l, t, d, wt, v) in enumerate(STEPS))}
</div></section>
<section class="blue-sec" data-dark><div class="wrap">
{sec_head("Het verschil", "Niet harder bellen. Slimmer timen.")}
<div class="vs rv">
<div class="vs-c"><p class="mono">[Zonder signaal]</p><ol>{"".join(f"<li><span>0{k + 1}</span>{t}</li>" for k, t in enumerate(["Je belt op goed geluk", "Je hoort pas van een project als de concurrent er al zit", "Je weet niet wie nu budget heeft", "Je opvolging hangt af van wie er tijd heeft"]))}</ol></div>
<div class="vs-c on"><p class="mono">[Met Signal Hunters]</p><ol>{"".join(f"<li><span>0{k + 1}</span>{t}</li>" for k, t in enumerate(["Je ziet het moment waarop iets verandert", "Je bent er vroeg bij", "Je begint bij de warmste kans", "Je hebt meteen een voorzet"]))}</ol></div>
</div></div></section>
{SLATE}"""

SECT = head("Sectoren", "<span>Jouw sector.</span> <span class='dim'>Jouw kansen.</span>",
            "Elke sector heeft zijn eigen signalen. Per sector zie je voorbeelden van momenten waarop een bedrijf iets nodig heeft.", "logistiek") + f"""
<section class="light"><div class="wrap">
<nav class="sect-nav rv" aria-label="Sectoren">{"".join(f'<a href="#{s}"><span>0{k + 1}</span>{n}</a>' for k, (s, n, _, _) in enumerate(SECTORS))}</nav>
{"".join(f'''<article class="sector rv" id="{s}"><div class="se-t"><p class="mono">[Sector 0{k + 1}]</p><h2>{n}</h2><p>{intro}</p><img class="se-img" src="img/foto-{SECTOR_FOTO[s]}.webp" alt="" loading="lazy"></div>
<div class="se-l">{win("Signalen / " + n.lower(), '<ol class="wlist sig">' + "".join(f'<li><span class="t">0{j + 1}</span><span class="nm"><b>{t}</b><small>Waarom jouw kans: {w}</small></span><span class="st">Signaal</span></li>' for j, (t, w) in enumerate(sigs)) + "</ol>" + EX)}</div></article>''' for k, (s, n, intro, sigs) in enumerate(SECTORS))}
<p class="note rv">Staat jouw sector er niet tussen? In de demo kijken we naar de signalen die voor jou tellen.</p>
</div></section>
{SLATE}"""

CHECK = ["We bellen vooral uit gekochte lijsten", "We horen pas van projecten als de concurrent er al zit", "We weten niet welke prospects nu budget hebben",
         "Opvolging hangt af van wie er tijd heeft", "We missen kansen in onze eigen regio"]
EXPECT = [("Plan een moment", "Kies een tijd die jou uitkomt."), ("Bekijk jouw sector", "We laten zien hoe signalen in jouw sector eruitzien."),
          ("Zie de voorzet", "Van signaal naar voorzet, op een voorbeeld uit jouw markt.")]
FAQ = [("Wat is een signaal?", "Een moment waarop er iets verandert bij een bedrijf, zoals een gewonnen aanbesteding, een nieuwe vestiging of een golf aan vacatures. Op zo'n moment heeft een bedrijf vaak iets nodig."),
       ("Wat betekent warm?", "Hoe warmer de kans, hoe hoger hij in jouw overzicht staat. Zo begin je altijd bij de kans waar nu het meeste speelt."),
       ("Wat is een voorzet?", "Een korte uitleg van wat er veranderd is en waarom het jouw kans is, met een opzet voor je eerste bericht."),
       ("Werkt het voor mijn sector?", "Op deze site zie je voorbeelden uit bouw, installatie, logistiek, zakelijke dienstverlening en industrie. In de demo kijken we naar jouw sector.")]

BOOK = (f'<iframe title="Plan een demo" src="{CAL}?hide_gdpr_banner=1" loading="lazy"></iframe>' if CAL else
        '<div class="book-empty"><p class="mono">[Online agenda]</p><p class="be-t">De agenda wordt hier gekoppeld.</p><p>Zodra die live staat, plan je hier direct een demo.</p></div>')

CONTACT = head("Demo", "<span>Zie jouw kansen.</span> <span class='dim'>Live.</span>",
               "In een demo laten we zien hoe Signal Hunters werkt voor jouw sector: van het eerste signaal tot de voorzet.", "zakelijk") + f"""
<section class="light"><div class="wrap book-wrap">
<div class="rv"><p class="mono">[In de demo]</p><ol class="proof">{"".join(f"<li><span>0{k + 1}</span>{p}</li>" for k, p in enumerate(["Het kansenoverzicht van jouw sector", "Hoe een signaal een warme kans wordt", "Hoe de voorzet werkt"]))}</ol></div>
<div class="book rv" id="plannen"><span class="c tl"></span><span class="c tr"></span><span class="c bl"></span><span class="c br"></span>{BOOK}</div>
</div></section>

<section class="blue-sec" data-dark id="check"><div class="wrap">
{sec_head("Check", "Hoe koud is jouw pipeline?", "Vink aan wat je herkent.")}
<div class="check rv" data-check><ul>{"".join(f'<li><label><input type="checkbox"><span class="box">{icon("check")}</span><span>{c}</span></label></li>' for c in CHECK)}</ul>
<div class="panel g-panel">{gauge(0, "van de 5", " data-gauge")}<p class="g-foot" data-t aria-live="polite">Vink aan wat je herkent.</p></div></div>
</div></section>

<section class="light"><div class="wrap">
{sec_head("Wat je kunt verwachten", "Zo verloopt een demo.")}
<div class="expect">{"".join(f'<article class="rv"><p class="mono">0{k + 1}</p><h3>{t}</h3><p>{d}</p></article>' for k, (t, d) in enumerate(EXPECT))}</div>
{sec_head("Vragen", "Goed om te weten.")}
<div class="faq rv">{"".join(f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in FAQ)}</div>
</div></section>"""

PAGES = {
    "index": ("Signal Hunters | Verkopen begint bij het signaal", "Zie alle kansen in jouw sector op volgorde van hoe warm ze zijn, met een voorzet om meteen in te stappen.", HOME),
    "hoe-het-werkt": ("Hoe het werkt | Signal Hunters", "Van signaal naar warmte naar voorzet: zo werkt Signal Hunters.", HOE),
    "sectoren": ("Sectoren | Signal Hunters", "Voorbeelden van signalen per sector: bouw, installatie, logistiek, zakelijke dienstverlening en industrie.", SECT),
    "contact": ("Plan een demo | Signal Hunters", "Plan een demo en zie hoe Signal Hunters werkt voor jouw sector.", CONTACT),
}

WORDMARK = '<div class="wrap"><div class="wm" data-wordmark role="img" aria-label="Signal Hunter"><canvas aria-hidden="true"></canvas></div></div>'


# Nav in Harmonic's format: boxed hairline cells, mono caps, one dropdown, light action cell, scramble on hover.
CHEV = '<svg class="n-chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 7.5 6 4l3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>'
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 6h8M6.5 2.5 10 6 6.5 9.5" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>'
PLATFORM = [("hoe-het-werkt.html", "Hoe het werkt", "Van signaal naar warmte naar voorzet"),
            ("index.html#voorbeelden", "Voorbeelden", "Zes signalen, volledig uitgewerkt"),
            ("index.html#signalen", "Signalen", "De momenten waarop een bedrijf iets nodig heeft"),
            ("index.html#warmte", "Warmte", "Zie meteen welke kans het warmst is")]


def NAVBAR(slug):
    cur = lambda s: " aria-current=page" if s == slug else ""
    sc = lambda label: f'<span data-scramble>{label}</span>'
    menu = "".join(f'<li><a class="m-item" href="{h}"><span class="m-title">{t}{ARROW}</span><span class="m-note">{n}</span></a></li>' for h, t, n in PLATFORM)
    rows = "".join(f'<li><a class="n-row n-sub" href="{h}"><span>{t}</span><span class="n-row-note">{n}</span></a></li>' for h, t, n in PLATFORM)
    return f"""<header class="nav" data-opps='{OPP_JSON}'><nav class="n-box" aria-label="Hoofdmenu">{LOGO}
<div class="n-links"><div class="n-item" data-dd><button class="n-cell" type="button" aria-expanded="false" aria-controls="dd-platform">{sc("Platform")}{CHEV}</button>
<div class="n-menu" id="dd-platform" hidden><p class="m-label">Platform</p><ul class="m-list">{menu}</ul></div></div>
<a class="n-cell" href="sectoren.html"{cur("sectoren")}>{sc("Sectoren")}</a><a class="n-cell" href="contact.html#check">{sc("Pipeline-check")}</a></div>
<div class="n-actions"><a class="n-cell" href="contact.html"{cur("contact")}>{sc("Contact")}</a><a class="n-cell n-try" href="contact.html#plannen">{sc("Plan een demo")}</a></div>
<details class="n-phone"><summary class="n-burger"><span class="sr">Menu</span><span class="n-b-ico" aria-hidden="true"><i></i><i></i></span></summary>
<div class="n-scrim" aria-hidden="true"></div><ul class="n-panel"><li><p class="n-p-label">Platform</p><ul>{rows}</ul></li>
<li><a class="n-row" href="sectoren.html">Sectoren</a></li><li><a class="n-row" href="contact.html#check">Pipeline-check</a></li><li><a class="n-row" href="contact.html">Contact</a></li><li><a class="n-row n-try" href="contact.html#plannen">Plan een demo</a></li></ul></details>
</nav></header>"""


def page(slug, title, desc, body):
    url = BASE if slug == "index" else f"{BASE}{slug}.html"
    return f"""<!doctype html><html lang="nl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Signal Hunters"><meta property="og:locale" content="nl_NL">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta name="theme-color" content="#0237b1"><link rel="icon" href="img/mark.svg">
<link rel="preload" href="fonts/roboto-700.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/jbmono-500.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style><script>document.documentElement.classList.add('js')</script></head><body>
{NAVBAR(slug)}
<main>{body}</main>
<footer class="foot">
<div class="wrap foot-top">
<div class="fb"><p class="mono">[Signal Hunters]</p><p>Alle kansen in jouw sector, op volgorde van hoe warm ze zijn. Met een voorzet om meteen in te stappen.</p><div class="row">{btn("Plan een demo", "contact.html#plannen", "line ink")}</div></div>
<nav aria-label="Footer"><p class="fh">Pagina's</p>{"".join(f'<a href="{s}.html">{t}</a>' for s, t in NAV)}</nav>
<div><p class="fh">Sectoren</p>{"".join(f'<a href="sectoren.html#{s}">{n}</a>' for s, n, _, _ in SECTORS)}</div>
</div>
<div class="wrap legal"><span>&copy; {YEAR} Signal Hunters. Conceptversie.</span>
<a class="powered" href="https://funnelbricks.com" rel="noopener" target="_blank">Powered by <img src="img/funnelbricks.svg" alt="" width="16" height="16"><b>Funnelbricks</b></a></div>
{WORDMARK}
</footer>
<script src="js/site.js?v={VER}" defer></script><script src="js/wordmark.js?v={VER}" defer></script><script src="js/wordmark-fx.js?v={VER}" defer></script></body></html>"""


if __name__ == "__main__":
    VER = hashlib.md5((ROOT / "css/site.css").read_bytes() + (ROOT / "js/site.js").read_bytes() + (ROOT / "js/wordmark.js").read_bytes() + (ROOT / "js/wordmark-fx.js").read_bytes()).hexdigest()[:8]
    ICONS = {f.stem: f.read_text(encoding="utf-8").replace("<svg ", '<svg aria-hidden="true" focusable="false" ') for f in (ROOT / "icons").glob("*.svg")}
    CSS = " ".join(l.strip() for l in ((ROOT / "css/fonts.css").read_text(encoding="utf-8") + (ROOT / "css/site.css").read_text(encoding="utf-8")).splitlines() if l.strip())
    for slug, (t, d, b) in PAGES.items():
        html = page(slug, t, d, b)
        html = re.sub(r'<i class="ph ph-([a-z-]+)"([^>]*)></i>', lambda m: f'<i class="ph ph-{m[1]}"{m[2]}>{ICONS[m[1]]}</i>', html)
        assert not re.search("[\u2014\u2013]", html), f"em/en dash in {slug}"
        for ref in re.findall(r'(?:href|src)="([^"#:?]+\.(?:html|webp|css|js|svg|woff2))', html):
            assert (ROOT / ref).exists() or ref[:-5] in PAGES, f"{slug}: missing {ref}"
        for target, anchor in re.findall(r'href="([a-z-]+)\.html#([a-z-]+)"', html):
            assert f'id="{anchor}"' in PAGES[target][2], f"{slug}: missing anchor {target}#{anchor}"
        (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")
    (ROOT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")  # concept: flip at go-live
    print("built", len(PAGES), "pages, v", VER)
