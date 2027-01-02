#!/usr/bin/env python3
"""Baut die Webseite: python3 build.py
docs/    fertige Webseite für basementlabs.eu (Adressen beginnen mit /)
preview/ dieselben Seiten in einer Datei, zum Ansehen vor dem Veröffentlichen"""
import base64, math, pathlib, re, shutil
S = pathlib.Path(__file__).parent; R = S.parent
import sys; sys.path.insert(0, str(S)); import details as D

DARK = """--bg:#11131c;--ink:#f2f3f8;--soft:#aeb3c6;--line:#ffffff24;--sky:#141a33;--earth:#08090e;--wall:#2743c6;--wall2:#1d35a4;--link:#9db2ff;
--nib:#1d212c;--fuel:#12301f;--loef:#4a2620;--news:#24364a;--card:#24262e;--cardink:#f4f4f7;--cardsoft:#a5a8b6;--screen:#101116;--key:#5a5d68;--keys:#2b2d35;--slate:#aac1d4;--loscreen:#2a1a1c;--locard:#3a2729"""
LIGHT = "--slate:#496480;--loscreen:#fff1e6;--locard:#fffdfb"

def css(font, preview=False):
    c = (S/'style.css').read_text().replace('FONT', font)
    c = c.replace('--cardsoft:#5b6076;', '--cardsoft:#5b6076;' + LIGHT + ';')
    if preview:
        d = '@media(prefers-color-scheme:dark){:root:not([data-theme=light]){%s}}\n:root[data-theme=dark]{color-scheme:dark;%s}\n:root[data-theme=light]{color-scheme:light}' % (DARK, DARK)
    else:
        d = '@media(prefers-color-scheme:dark){:root{%s}}' % DARK
    return c.replace('/*DARK*/', d)

# ---------- Bilder aus den Apps, nachgebaut mit erfundenen Beispieldaten ----------
def ring(r, share, a, b, i):
    u = 2*math.pi*r
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<g fill="none" stroke-width="9" transform="rotate(-90 50 50)"><circle cx="50" cy="50" r="{r}" stroke="{b}" opacity=".22"/>'
            f'<circle cx="50" cy="50" r="{r}" stroke="url(#{i})" stroke-linecap="round" stroke-dasharray="{u*share:.1f} {u:.1f}"/></g>')

def shot(app, n):
    if app == 'nib':
        rows = ''.join('<div class="kr">' + ''.join(f'<i>{k}</i>' for k in r) + '</div>' for r in ('qwertzuiopü', 'asdfghjklöä'))
        rows += '<div class="kr"><i class="w">⇧</i>' + ''.join(f'<i>{k}</i>' for k in 'yxcvbnm') + '<i class="w">⌫</i></div>'
        rows += '<div class="kr"><i class="w">123</i><i class="w">☺</i><i class="sp"></i><i class="w" style="max-width:70px;flex:3">↵</i></div>'
        return ('<div class="sc kb" data-nib><div class="chat"><div class="t">Nachricht</div>'
          '<div class="field" aria-live="polite">hast du morgen zeit fürs kino? ich hab karten für den neun film</div>'
          '<p class="m" style="margin-top:10px">Zum Ausprobieren: Tipp auf Korrigieren.</p></div>'
          '<div class="keys"><div class="bar"><button type="button" aria-label="KI-Menü" tabindex="-1">✦</button><button type="button" data-fix>Korrigieren</button><button type="button" data-tr>Übersetzen</button></div><div aria-hidden="true">'
          + rows + '</div></div></div>')
    if app == 'fuel-and-load':
        days = [('Mo', 34, 0), ('Di', 52, 0), ('Mi', 3, 0), ('Do', 44, 0), ('Fr', 32, 1), ('Sa', 68, 1), ('So', 3, 0)]
        wk = ''.join(f'<div><u class="{"p" if p else ""}" style="height:{h}px"></u>{d}</div>' for d, h, p in days)
        svg = '<svg viewBox="0 0 100 100" role="img" aria-label="Drei Ringe für Readiness, Schlaf und Last">' + ring(44, .78, '#8df26a', '#22c04e', f'g{n}') + ring(32, .84, '#b45cf0', '#6a4fd0', f'v{n}') + ring(20, .55, '#35c3f5', '#0a78ff', f'b{n}') + '</svg>'
        return ('<div class="sc"><div class="t">Heute</div><div class="c ringrow">' + svg +
          '<dl><div><dt><b style="background:#2fc553"></b>Readiness</dt><dd>78</dd></div><div><dt><b style="background:#8a55dc"></b>Schlaf</dt><dd>84</dd></div><div><dt><b style="background:#1690fa"></b>Last</dt><dd>55</dd></div></dl></div>'
          '<div class="c"><div class="row"><b>Lockere Ausfahrt</b><span class="m">1 h</span></div><div class="row" style="margin-top:10px"><span class="m">Gegessen</span><span><b>1.473</b> <span class="m">/ 2.500 kcal</span></span></div><div class="mt"><u style="width:59%"></u></div></div>'
          '<div class="c"><div class="row"><b>Woche</b><span class="m">Belastung <b style="color:var(--cardink)">182</b> / 320</span></div><div class="wk">' + wk + '</div></div>'
          '<div class="c"><b>Erholung</b><div class="row" style="margin-top:8px"><span><span class="m">HRV</span><br><b>62</b> ms</span><span><span class="m">Ruhepuls</span><br><b>49</b> bpm</span><span><span class="m">Schlaf</span><br><b>7:24</b> h</span></div></div></div>')
    if app == 'loeffelchen':
        import random; rnd = random.Random(4)
        noodles = ''.join(f'<ellipse cx="{160+rnd.uniform(-16,16):.0f}" cy="{74+rnd.uniform(-10,10):.0f}" rx="{rnd.uniform(24,50):.0f}" ry="{rnd.uniform(14,34):.0f}" transform="rotate({rnd.uniform(-60,60):.0f} 160 74)"/>' for _ in range(16))
        dish = ('<svg class="dish" viewBox="0 0 320 150" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Ein Teller Spaghetti"><rect width="320" height="150" fill="#7a3b2e"/><path d="M0 0h320v40L0 96z" fill="#8c4737"/>'
          '<ellipse cx="164" cy="86" rx="112" ry="70" fill="#4a1f1a" opacity=".5"/><ellipse cx="160" cy="76" rx="110" ry="70" fill="#fffaf2"/><ellipse cx="160" cy="76" rx="82" ry="51" fill="#efe2d0"/>'
          f'<g fill="none" stroke="#c98a2b" stroke-width="6">{noodles}</g><g fill="none" stroke="#f3c666" stroke-width="4">{noodles}</g>'
          '<path d="M128 66c4-22 30-26 46-18 20 2 28 18 18 30-8 14-30 16-44 10-14 0-24-10-20-22z" fill="#b8331f"/><path d="M138 62c6-12 24-14 34-8" stroke="#e2603f" stroke-width="7" stroke-linecap="round" fill="none"/>'
          '<path d="M158 58c2-16 18-20 26-16 0 12-10 20-26 16zM156 60c-14 2-22-6-22-14 12-2 20 4 22 14z" fill="#3f8f43"/></svg>')
        items = [('Spaghetti', 1), ('Rinderhack', 1), ('Zwiebel', 0), ('Karotte', 0), ('Passierte Tomaten', 0)]
        return ('<div class="sc lo"><div class="t">Was kochen wir?</div><div class="c">' + dish + '<div><span class="m">Vorschlag für Freitag, 19:00</span><div style="font-weight:700;font-size:18px;margin:2px 0 12px">Spaghetti Bolognese</div>'
          '<div class="row" data-ask><button type="button" class="yes" data-yes>Ja, gerne</button><button type="button" class="alt" data-alt>Etwas anderes</button></div></div></div>'
          '<div class="c"><div><b>Einkaufsliste</b>' + ''.join(f'<label><input type="checkbox" id="e{n}{i}"{" checked" if c else ""}><span>{t}</span></label>' for i, (t, c) in enumerate(items)) + '</div></div></div>')
    pic = lambda a, b, c, d: f'<svg class="pic" viewBox="0 0 320 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="320" height="150" fill="{a}"/><circle cx="226" cy="44" r="22" fill="{b}"/><path d="M0 96c60-40 110-30 170 0s110 24 150-6v60H0z" fill="{c}"/><path d="M0 124c70-30 130-14 190 2s90 8 130-4v28H0z" fill="{d}"/></svg>'
    return ('<div class="sc nd"><div class="t">NewsDeck <em>Heute</em></div><div class="pills"><span>Alle</span><span>Politik</span><span>Wissen</span></div>'
      '<div class="c">' + pic('#a9c8dd', '#fff3d0', '#5d86a3', '#2f4f6d') + '<div><span class="src">Morgenblatt</span><h4>Neue Nachtzüge verbinden vier Hauptstädte</h4><p class="m">Die Züge fahren ab Sommer. Karten gibt es schon im Frühjahr.</p>'
      '<div class="also"><span class="src">Stadtkurier</span><br><b>Im Schlafwagen quer durch Europa</b></div><p class="m" style="margin-top:9px"><b style="color:var(--slate)">2 neu</b> · Vor 41 Min. · 3 Quellen</p></div></div>'
      '<div class="c">' + pic('#f0c995', '#fff6e2', '#b9764a', '#6d4130') + '<div><span class="src">Wissen heute</span><h4>Orchidee leuchtet in der Dämmerung</h4><p class="m">Damit lockt sie offenbar Nachtfalter an.</p></div></div></div>')

phone = lambda a, n: f'<div class="shot"><div class="ph">{shot(a, n)}</div></div>'

# ---------- Texte ----------
APPS = {
 'nib': dict(name='NIB Keyboard', areas=D.NIB, cls='nib', icon='nib.png', short='Eine iPhone-Tastatur, die Wörter vorschlägt, Tippfehler behebt und auf Wunsch ganze Texte korrigiert, verbessert und übersetzt.',
  feats=[('Tippen und wischen', 'Wortvorschläge, Autokorrektur und das nächste Wort entstehen auf deinem iPhone. Wischen statt Tippen geht auch.'),
   ('Zwei Sprachen zugleich', 'Deutsch, Englisch, Französisch, Spanisch und Italienisch. Zwei davon können gleichzeitig aktiv sein, ohne Umschalten.'),
   ('Korrigieren, verbessern, übersetzen', 'Du tippst auf eine Taste über den Buchstaben, und der Text im Feld wird ersetzt. Mit Rückgängig kommst du zum Original zurück.'),
   ('Du wählst die KI', 'Claude, ChatGPT, Gemini oder ein anderer kompatibler Dienst mit deinem eigenen API-Schlüssel. Oder Apple direkt auf dem Gerät, wo dein iPhone das kann.'),
   ('Lernt deine Wörter', 'Die Tastatur merkt sich, was du oft schreibst. Das bleibt bei dir, auf dem iPhone und in deiner iCloud. Du kannst das Lernen ausschalten und alles löschen.'),
   ('Emoji und Cursor', 'Emoji findest du über die Suche. Halte die Leertaste gedrückt, um den Cursor zu bewegen; eine Lupe zeigt dir die Stelle.')],
  data=['Zum Tippen braucht NIB Keyboard kein Internet, und der Entwickler bekommt nichts von dem, was du schreibst.', 'Text verlässt dein iPhone nur, wenn du eine KI-Funktion mit einem Online-Anbieter startest. Dann geht er direkt an den Anbieter, den du gewählt hast. In Feldern für Passwörter, Codes und Kartennummern sind diese Funktionen gesperrt.'],
  facts=[('Gerät', 'iPhone'), ('System', 'ab iOS 17'), ('Tastatursprachen', 'Deutsch, Englisch, Französisch, Spanisch, Italienisch')],
  note='NIB Keyboard ist ein unabhängiges Projekt und nicht mit Apple, Anthropic, OpenAI oder Google verbunden. Die KI-Anbieter rechnen ihre Dienste selbst mit dir ab.', legal=True),
 'fuel-and-load': dict(name='Fuel & Load', areas=D.FUEL, cls='fuel', icon='fuel-and-load.png', short='Training, Erholung und Ernährung auf einen Blick, mit Widgets. Gebaut für dein Konto bei Intervals.icu.',
  feats=D.FUEL_TOP,
  data=['Die App zeigt nur Daten aus deinem eigenen Konto. Der Entwickler erhält aus ihr nichts.', 'Daten fließen nur zwischen deinem Gerät und den Diensten, die du selbst verbindest. An eine KI geht erst etwas, wenn du darauf tippst.'],
  facts=[('Geräte', 'iPhone und iPad, mit Widgets'), ('System', 'ab iOS 17'), ('Sprachen', 'Deutsch und Englisch'), ('Voraussetzung', 'Konto bei Intervals.icu')],
  note='Fuel & Load ist ein unabhängiges Projekt und nicht mit Intervals.icu, Garmin oder Apple verbunden.', legal=True),
 'loeffelchen': dict(name='Löffelchen', cls='loef', icon='loeffelchen.png', short='Zu zweit entscheiden, was es zu essen gibt. Einer schlägt ein Gericht vor, der andere sagt Ja oder hat eine bessere Idee.',
  feats=[('Vorschlagen und zusagen', 'Gericht, Tag und Uhrzeit auswählen und abschicken. Beantworten lässt sich der Vorschlag direkt aus der Mitteilung.'),
   ('Eine Einkaufsliste für beide', 'Sie entsteht aus dem Rezept. Beide haken ab, ergänzen und teilen auf, wer was besorgt.'),
   ('Rezepte von überall', '20 Klassiker sind dabei. Weitere kommen aus der Online-Suche, von einem Link oder vom Foto einer Kochbuchseite.'),
   ('Mengen, die passen', 'Für eine bis zwölf Personen. Zutaten und Einkaufsliste rechnen mit.'),
   ('Umentscheiden', 'Ein vereinbartes Essen lässt sich verschieben oder absagen. Der andere bekommt Bescheid und stimmt neu zu.'),
   ('Bald kochen', 'Lieblingsgerichte und Gerichte für demnächst markiert ihr gemeinsam und schlagt sie direkt aus der Liste vor.'),
   ('Offen für eigene Rezepte', 'Schreib eigene Rezepte oder ändere vorhandene. Mit eigenem Foto, das der andere auch sieht.'),
   ('Kochtagebuch', 'Gekochtes landet von selbst im Tagebuch, mit Notiz und Bewertung. So seht ihr, wann es etwas zuletzt gab.'),
   ('Kalender und kurze Nachrichten', 'Der Termin kommt mit einem Tipp in den Kalender, samt Einkaufsliste. Für alles andere gibt es einen kleinen Chat.')],
  data=['Vorschläge, Rezepte und Listen liegen in iCloud und werden nur mit der Person geteilt, die du einlädst.', 'Fotos von Kochbuchseiten liest dein Gerät selbst. Für die Online-Suche fragt die App die Rezeptdatenbank TheMealDB.'],
  facts=[('Geräte', 'iPhone und iPad'), ('System', 'ab iOS 18'), ('Sprachen', 'Deutsch, Englisch, Französisch, Spanisch, Italienisch'), ('Zum Teilen', 'iCloud bei beiden')], note='', legal=False),
 'newsdeck': dict(name='NewsDeck', areas=D.NEWS, cls='news', icon='newsdeck.svg', short='Ein RSS-Reader, der Berichte über dasselbe Ereignis auf einer Karte sammelt, statt sie dir einzeln vorzulegen.',
  feats=[('Eine Karte pro Ereignis', 'Berichten mehrere Quellen über dasselbe, siehst du eine Karte mit allen Berichten und einer kurzen Zusammenfassung.'),
   ('Sag, was dich interessiert', '„Mehr über Wissenschaft, weniger Promis“: Deine Themen schreibst du als normalen Satz, und die Reihenfolge richtet sich danach.'),
   ('Karten, Zeitung oder Liste', 'Drei Ansichten für dieselben Nachrichten: Karten, eine Zeitung mit Aufmacher oder jeder Artikel der Reihe nach.'),
   ('Quellen finden', 'Such nach einer Zeitung, einem Thema oder einer Adresse. Eine vorhandene Liste übernimmst du als OPML-Datei.'),
   ('Gelesen ist gelesen', 'Was du gelesen hast, kommt nicht wieder. Eine Karte taucht erst auf, wenn es neue Berichte gibt.'),
   ('iPhone und iPad im Gleichstand', 'Quellen, Gelesenes und Gemerktes gleicht iCloud ab. Das iPad hat eine eigene Ansicht mit Seitenleiste.')],
  data=['Zusammenfassen und Sortieren übernimmt normalerweise das Sprachmodell von Apple auf deinem Gerät. Dafür brauchst du ein Gerät mit Apple Intelligence.', 'Auf Wunsch nimmst du stattdessen Claude, ChatGPT, Gemini oder einen anderen kompatiblen Dienst mit eigenem API-Schlüssel. Dann gehen Überschriften und kurze Texte der Artikel direkt dorthin.'],
  facts=[('Geräte', 'iPhone und iPad'), ('System', 'ab iOS 26'), ('Sprachen', 'Deutsch und Englisch')], note='', legal=False),
}
def extra(k):
    if k == 'fuel-and-load':
        tabs = ''.join(f'<li><b>{t}</b><span><strong>{q}</strong> {x}</span></li>' for t, q, x in D.FUEL_TABS)
        bars = ''.join(f'<div class="gb"><span>{t}</span><b>{s}{v if v < 1000 else str(v)[0]+"."+str(v)[1:]}</b><i><u style="left:{o/2740*100:.1f}%;width:{v/2740*100:.1f}%" class="{"minus" if s == "−" else ""}"></u></i></div>' for t, v, o, s in D.FUEL_GOAL)
        return ('<section class="sec"><div class="in"><h2>Fünf Tabs, fünf Fragen</h2><p class="lead">Fuel & Load verbindet Training, Erholung und Ernährung, denn das eine erklärt das andere. Jeder Tab beantwortet eine Frage.</p><ul class="tabs">'.replace('&', '&amp;') + tabs + '</ul></div></section>'
          '<section class="sec fuel"><div class="in two"><div><h2>Dein Ziel geht mit dem Training mit</h2><p class="lead">An einem harten Tag brauchst du mehr als an einem Ruhetag. Die App rechnet das aus und zeigt dir den Rechenweg.</p></div>'
          '<div class="c goal"><div class="row"><b>Kalorienziel für heute</b><span class="sum">2.440</span></div>' + bars + '<p class="m">Beispielwerte</p></div></div></section>')
    if k == 'newsdeck':
        flow = ''.join(f'<li><h3>{t}</h3><p>{x}</p></li>' for t, x in D.NEWS_FLOW)
        return ('<section class="sec news"><div class="in"><h2>So wird aus vielen Berichten eine Karte</h2><ol class="flow">' + flow + '</ol></div></section>'
          '<section class="sec week"><div class="in two"><div>' + D.SOON + '<h2>Der Wochenrückblick</h2><p class="lead">Die letzten sieben Tage als Magazin. Auf dem Titel steht die größte Geschichte der Woche mit einem Foto über den ganzen Bildschirm.</p>'
          '<p class="lead">Danach kommt je Ressort ein Kapitel mit bis zu fünf Geschichten, etwa Politik, Wirtschaft, Sport und Wissen. Über jeder Überschrift steht, von wann bis wann darüber berichtet wurde.</p><p class="state">Wird gerade erprobt und ist noch nicht in der allgemeinen Version.</p></div>'
          '<div class="shot"><div class="ph"><div class="sc mag"><svg viewBox="0 0 294 622" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="mg" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#f2a65e"/><stop offset=".5" stop-color="#b65a4a"/><stop offset="1" stop-color="#2a1f35"/></linearGradient></defs><rect width="294" height="622" fill="url(#mg)"/><circle cx="205" cy="178" r="42" fill="#ffe3b0"/><path d="M0 292 70 214l52 56 44-38 60 74 68-52v360H0z" fill="#6d3a4c"/><path d="M0 352c80-50 170-40 294 6v264H0z" fill="#3b2540"/></svg>'
          '<div class="mt1">Die Woche</div><div class="mt2"><small>Mo bis Mi, 21. bis 23. Dez.</small><div>Neue Nachtzüge verbinden vier Hauptstädte</div><span>Politik</span><span>Wirtschaft</span><span>Sport</span><span>Wissen</span></div></div></div></div></div></section>')
    return ''

def areas(a):
    if not a.get('areas'): return ''
    n = len(a['areas']) > 4
    return ('<section class="sec"><div class="in"><h2>' + ('Alles im Detail' if n else 'Mehr im Detail') + '</h2><p class="lead">Tipp auf einen Bereich, um ihn aufzuklappen.</p><div class="acc">' +
      ''.join(f'<details{" open" if i == 0 else ""}><summary><span><b>{t}</b><span>{x}</span></span></summary><dl>' + ''.join(f'<div><dt>{h}</dt><dd>{y}</dd></div>' for h, y in l) + '</dl></details>' for i, (t, x, l) in enumerate(a['areas'])) + '</div></div></section>')

KONTAKT = '<p>Henry Milleville<br>Klettenberggürtel 56a<br>50939 Köln<br>Deutschland<br>E-Mail: <a href="mailto:info@basementlabs.eu">info@basementlabs.eu</a></p>'
SITE_DS = ('<h1>Datenschutz</h1><p>Diese Seite verwendet keine Cookies und keine Analyse, und sie lädt nichts von fremden Servern nach.</p><p>Sie liegt bei GitHub Pages. GitHub verarbeitet zum Ausliefern technische Daten wie deine IP-Adresse.</p>'
  '<h2>Verantwortlich</h2>' + KONTAKT + '<h2>Datenschutz der Apps</h2><ul><li><a href="/nib/datenschutz.html">NIB Keyboard</a></li><li><a href="/fuel-and-load/datenschutz.html">Fuel &amp; Load</a></li><li>Löffelchen und NewsDeck: Die Erklärungen stehen hier, bevor die Apps erscheinen.</li></ul>')
IMPR = '<h1>Impressum</h1><h2>Angaben gemäß § 5 DDG</h2>' + KONTAKT + '<h2>Hinweis</h2><p>Namen und Marken anderer Anbieter gehören ihren Inhabern. Die Apps von Basement Labs sind unabhängige Projekte.</p>'
STATE = '<p class="state">In Entwicklung, noch nicht im App Store</p>'
e = lambda t: t.replace('&', '&amp;')

# ---------- Bausteine ----------
GRASS = '<svg class="grass" viewBox="0 0 1200 14" preserveAspectRatio="none" aria-hidden="true"><rect y="8" width="1200" height="6" fill="#4d8b4b"/></svg>'
HOUSE = ('<svg class="house" viewBox="0 0 190 92" aria-hidden="true"><path d="M8 40 84 0h36l62 40z" fill="#8d3b34"/><path d="M120 0l62 40h-34L104 0z" fill="#74302b"/><rect x="22" y="40" width="146" height="52" fill="#fbf3e6"/><rect x="22" y="40" width="146" height="7" fill="#d9cbb6"/>'
  '<rect x="40" y="56" width="26" height="24" fill="#ffd97a"/><path d="M53 56v24M40 68h26" stroke="#8a6a4a" stroke-width="2.5"/><rect x="82" y="54" width="24" height="38" fill="#3d5a50"/><circle cx="101" cy="74" r="2" fill="#ffd97a"/><rect x="124" y="56" width="26" height="24" fill="#ffd97a"/><path d="M137 56v24M124 68h26" stroke="#8a6a4a" stroke-width="2.5"/></svg>')
steps = ''.join(f'<path d="M{1010+i*38} {470-i*47}h{230-i*38}v14H{1010+i*38}z" fill="#8ea2ff"/><path d="M{1010+i*38} {484-i*47}h{230-i*38}v33H{1010+i*38}z" fill="#1b32a0"/>' for i in range(11))
ART = ('<svg class="pipe" viewBox="0 0 960 90" aria-hidden="true"><path d="M0 30h930q22 0 22 22v36" fill="none" stroke="#1b32a0" stroke-width="16"/><path d="M0 26h930" stroke="#7f95ff" stroke-width="3"/><g fill="#1b32a0"><rect x="250" y="18" width="14" height="25"/><rect x="560" y="18" width="14" height="25"/><rect x="840" y="18" width="14" height="25"/></g></svg>'
  '<svg class="lamp" viewBox="0 0 560 620" aria-hidden="true"><path d="M280 96 50 620h460z" fill="#fff" opacity=".1"/><path d="M280 96 150 620h260z" fill="#fff" opacity=".1"/>'
  '<path d="M280 0v62" stroke="#0e1c66" stroke-width="5"/><path d="M240 98q4-42 40-42t40 42z" fill="#ff6b4a"/><path d="M286 56q31 4 34 42h-20q0-30-14-42z" fill="#d94a2c"/><ellipse cx="280" cy="99" rx="26" ry="9" fill="#fff4c9"/></svg>'
  f'<svg class="stairs" viewBox="1010 0 230 517" aria-hidden="true">{steps}</svg>')
shelf = lambda inner: f'<div class="shelf">{inner}</div>'

def home():
    icons = shelf(''.join(f'<a href="/{k}/" aria-label="{e(a["name"])}"><img src="/assets/{a["icon"]}" alt="" width="132" height="132"></a>' for k, a in APPS.items()))
    names = shelf(''.join(f'<span>{e(a["name"])}</span>' for a in APPS.values()))
    h = ('<div class="yard">' + HOUSE + GRASS + '</div><div class="earth"></div><section class="room">' + ART +
      '<div class="in"><h1>Basement Labs</h1><p>Eine Tastatur fürs iPhone und drei Apps für iPhone und iPad. Ohne Werbung, ohne Tracking, ohne eigenen Server.</p><div class="bench">' + icons + '</div></div>'
      '<div class="top3"></div><div class="front" aria-hidden="true"><div class="in">' + names + '</div></div></section>')
    for i, (k, a) in enumerate(APPS.items()):
        h += (f'<section class="app {a["cls"]}"><div class="in"><div class="tx"><img src="/assets/{a["icon"]}" alt="" width="76" height="76"><h2>{e(a["name"])}</h2><p>{a["short"]}</p>'
              f'<a class="btn" href="/{k}/">{e(a["name"])} ansehen</a>{STATE}</div>{phone(k, "h"+str(i))}</div></section>')
    return h

def app(k):
    a = APPS[k]
    ds = f'<a href="/{k}/datenschutz.html">Datenschutzerklärung für {e(a["name"])}</a>' if a['legal'] else 'Die ausführliche Datenschutzerklärung steht hier, bevor die App erscheint.'
    return (f'<section class="app hero {a["cls"]}"><div class="in"><div class="tx"><img src="/assets/{a["icon"]}" alt="" width="76" height="76"><h1>{e(a["name"])}</h1><p>{a["short"]}</p>{STATE}</div>{phone(k, "a")}</div></section>'
      + ('<section class="sec"><div class="in"><h2>' + ('Das Wichtigste' if a.get('areas') else 'Was die App kann') + '</h2><div class="fs">' + ''.join(f'<div><h3>{t}</h3><p>{x}</p></div>' for t, x in a['feats']) + '</div></div></section>' if a['feats'] else '') + extra(k) + areas(a) +
      '<section class="sec data"><div class="in"><h2>Was mit deinen Daten passiert</h2><div>' + ''.join(f'<p>{x}</p>' for x in a['data']) + f'<p>{ds}</p></div></div></section>'
      '<section class="sec"><div class="in"><h2>Gut zu wissen</h2><dl class="facts">' + ''.join(f'<div><dt>{t}</dt><dd>{x}</dd></div>' for t, x in a['facts']) + '</dl>'
      + f'<p class="small">Die Bilder zeigen Beispieldaten. {e(a["note"])}</p></div></section>')

links = ''.join(f'<a href="/{k}/">{e(a["name"])}</a>' for k, a in APPS.items())
HEAD = f'<header class="top"><div class="in"><a class="brand" href="/">Basement Labs</a><nav aria-label="Apps">{links}</nav></div></header>'
FOOT = f'<footer><div class="in"><div class="brand" style="color:#fff">Basement Labs</div><nav aria-label="Alle Seiten">{links}<a href="/datenschutz/">Datenschutz</a><a href="/impressum/">Impressum</a></nav></div></footer>'
JS = (S/'demo.js').read_text()

legal = lambda k, l: (S/f'legal/{k}{l}.html').read_text().replace('href="privacy.html"', f'href="/{k}/privacy.html"').replace('href="datenschutz.html"', f'href="/{k}/datenschutz.html"')
PAGES = {'index.html': ('Basement Labs', 'Die Apps von Basement Labs: NIB Keyboard fürs iPhone, Fuel & Load, Löffelchen und NewsDeck für iPhone und iPad.', home())}
for k, a in APPS.items():
    PAGES[f'{k}/index.html'] = (a['name'] + ' · Basement Labs', a['short'], app(k))
    if a['legal']:
        PAGES[f'{k}/datenschutz.html'] = (f'Datenschutz {a["name"]} · Basement Labs', f'Datenschutzerklärung für {a["name"]}', '<article class="txt">' + legal(k, '') + '</article>')
        PAGES[f'{k}/privacy.html'] = (f'Privacy {a["name"]} · Basement Labs', f'Privacy policy for {a["name"]}', '<article class="txt" lang="en">' + legal(k, '.en') + '</article>')
PAGES['datenschutz/index.html'] = ('Datenschutz · Basement Labs', 'Datenschutz der Webseite', f'<article class="txt">{SITE_DS}</article>')
PAGES['impressum/index.html'] = ('Impressum · Basement Labs', 'Impressum', f'<article class="txt">{IMPR}</article>')
PAGES['404.html'] = ('Seite nicht gefunden · Basement Labs', 'Seite nicht gefunden', '<article class="txt"><h1>Diese Seite gibt es nicht</h1><p><a href="/">Zur Startseite</a></p></article>')

# ---------- Webseite ----------
site = R/'docs'; shutil.rmtree(site, ignore_errors=True); (site/'assets').mkdir(parents=True)
for f in (S/'assets').iterdir(): shutil.copyfile(f, site/'assets'/f.name)
(site/'assets/style.css').write_text(css('gabarito.woff2')); (site/'assets/demo.js').write_text(JS); (site/'.nojekyll').write_text(''); (site/'CNAME').write_text('basementlabs.eu\n')
for path, (title, desc, body) in PAGES.items():
    p = site/path; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f'<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{e(title)}</title>\n<meta name="description" content="{e(desc)}">\n'
      f'<link rel="icon" href="/assets/icon.svg">\n<link rel="stylesheet" href="/assets/style.css">\n</head>\n<body>\n{HEAD}\n<main>{body}</main>\n{FOOT}\n<script src="/assets/demo.js"></script>\n</body>\n</html>\n')

# ---------- Vorschau in einer Datei ----------
uri = lambda f: 'data:' + {'png': 'image/png', 'svg': 'image/svg+xml', 'woff2': 'font/woff2'}[f.suffix[1:]] + ';base64,' + base64.b64encode(f.read_bytes()).decode()
def pid(path): return re.sub(r'/?(index)?\.html$', '', path).replace('/', '-') or 'start'
views = ''.join(f'<div class="view" id="v-{pid(p)}"{"" if p == "index.html" else " hidden"}>{b}</div>' for p, (_, _, b) in PAGES.items() if p != '404.html')
h = HEAD + '<main>' + views + '</main>' + FOOT
def link(m):
    t = m[1].strip('/'); return f'href="#{pid(t) if t.endswith(".html") else (t.replace("/", "-") or "start")}"'
h = re.sub(r'href="(/[^"]*)"', link, h)
h = re.sub(r'src="/assets/([^"]+)"', lambda m: f'src="{uri(S/"assets"/m[1])}"', h)
ROUTE = "const go=()=>{const v=document.getElementById('v-'+(location.hash.slice(1)||'start'))||document.getElementById('v-start');for(const x of document.querySelectorAll('.view'))x.hidden=x!==v;scrollTo({top:0,behavior:'instant'})};addEventListener('hashchange',go);go();"
(R/'preview').mkdir(exist_ok=True)
(R/'preview/index.html').write_text('<!DOCTYPE html>\n<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Basement Labs Entwurf</title>'
  '<meta name="claude:search" content="Entwurf der Webseite Basement Labs mit einer Startseite und je einer Seite für die Apps NIB Keyboard, Fuel &amp; Load, Löffelchen und NewsDeck. Oben ein gezeichneter Kellerraum mit Werkbank, darunter vier farbige Bereiche mit nachgebauten App-Bildern. Auf den App-Seiten lassen sich Bereiche aufklappen. App-Webseite, Landingpage, Portfolio.">'
  f'<style>{css(uri(S/"assets/gabarito.woff2"), True)}</style></head><body>{h}<script>{JS}\n{{{ROUTE}}}</script></body></html>')
print(len(PAGES), 'Seiten;', round((R/'preview/index.html').stat().st_size/1024), 'KB Vorschau')
