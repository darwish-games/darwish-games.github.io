"""Static support templates. All user-facing content is rendered before deployment."""
from pathlib import Path
from html import escape as esc, unescape
from urllib.parse import quote
import re, json, shutil
BASE=Path(__file__).resolve().parent
SITE='https://darwish-games-support.mnd5pd6hh8.chatgpt.site'
GH='https://darwish-games.github.io'
MAIL='darwishgamingsupport@gmail.com'
# Display name, group, introduction, privacy topics, search keywords, image descriptions
items={
'raccoons-vs-socks':('Raccoons vs. Socks','Spiele','Verteidige deinen Wäschekorb mit Waschbären gegen freche Socken.','Spielstand, Käufe und Werbevideos','tower defense verteidiger ninja wellen werbung waschbär','Die Wäschewiese|Ausbaustufen der Waschbären'),
'hideit':('HideIt','Apps','Schwärze Adressen, Gesichter und Codes auf deinen Fotos.','Fotoauswahl, Analyse und Export','schwärzen bilder datenschutz screenshot pass kauf','Foto auswählen|Markierungen bearbeiten|Adresse freigeben|Kopie prüfen'),
'paketakte':('Paketakte','Apps','Sammle Belege, Fotos und Sendungsnummern für deine Retoure.','Akten, Kamera und PDF-Berichte','versand erinnerung rücksendung paket schaden barcode fotos','Offene Akten|Details einer Retoure|Strichcode auf dem Beleg|Fotos auswählen|PDF-Vorschau|Nachricht an den Händler'),
'roof-rush':('Roof Rush','Spiele','Spring mit Milo von Dach zu Dach und sammle Münzen.','Spielstand, Käufe und Werbung','katze springen dächer fortschritt','Sprung über Paris|Dächer von Tokio'),
'deen-daily':('Deen Daily','Apps','Finde Gebetszeiten, die Gebetsrichtung und den Koran.','Standort, Gebetszeiten und Erinnerungen','moschee qibla islam koran standort stadt','Gebetszeiten in Wien|Gebetsrichtung mit dem Kompass'),
'miso-day':('Miso Day','Apps','Plane Termine, freie Zeiten und Erinnerungen mit Miso.','Kalender, Widgets und Sprache','kalender premium abo termine wallpaper english','Today with Miso|Calendar and plans'),
'oakrush':('Oakrush: Talwacht','Spiele','Wähle deinen Helden und schütze das Tal mit Türmen.','Game Center, Käufe und Werbung','tower defense helden fortschritt rangliste','Kampf im Tal|Heldenauswahl'),
'first-rep':('First Rep','Apps','Trainiere mit deinem Körpergewicht und lerne neue Übungen.','Trainingsdaten und Werbeoptionen','kraftstart fitness calisthenics werbung übungen training','Klimmzug in Kraftstart|Trainingspläne in Kraftstart'),
'mat-moves':('Mat Moves','Apps','Stell dir ein Pilates-Training für zu Hause zusammen.','Trainingsdaten, Abo und Werbung','pilates zuhause abo kündigen fitness übungen','Die Übung Bird Dog|Übungen und Routinen'),
'tierschach':('Tierschach 3D','Spiele','Lerne Dou Shou Qi und spiele zu zweit oder gegen den Computer.','Partien, Lernfortschritt und Werbung','brettspiel tiger ratte lektionen rätsel','Figuren auf dem Brett|Bretter und Figuren'),
'goldfront':('Goldfront','Spiele','Erobere Goldadern und verteidige deine Festung in Echtzeit.','Statistiken, Einstellungen und Werbung','strategie schlacht posten gold spielstand','Schlacht im Querformat|Ein Schlachtfeld wählen'),
'grandma-rose':('Grandma Rose','Apps','Mach mit Oma Rosi sanfte Bewegungsübungen im Sitzen.','Übungen, Sprachausgabe und Käufe','fit im sitzen oma rosi abo werbung training english','Atemübung mit Oma Rosi|Übungsauswahl'),
}
ALIASES={'first-rep':'Kraftstart','mat-moves':'Pilates zuhause','grandma-rose':'Fit im Sitzen mit Oma Rosi'}
HERE={'hideit','paketakte'}
def paths(k):
    if k=='miso-day':return '/miso-day/Support.html','/miso-day/Privacy.html'
    if k in HERE:return '/'+k+'/', '/'+k+('/privacy/' if k=='hideit' else '/datenschutz/')
    slug={'first-rep':'kraftstart','mat-moves':'pilates-zuhause'}.get(k,k)
    return '/'+slug+'.html', '/'+slug+('-privacy' if k=='grandma-rose' else '-datenschutz')+'.html'
def links(k):
    domain=SITE if k in HERE else GH
    return tuple(('' if domain==HOST else domain)+path for path in paths(k))
def icon(n):
    p={'mail':'M3 5h18v14H3z M3 6l9 7 9-7','right':'M4 12h16m-6-6 6 6-6 6','search':'M17 10.5a6.5 6.5 0 1 1-13 0 6.5 6.5 0 0 1 13 0ZM15 15l6 6','lock':'M5 10h14v11H5z M8 10V7a4 4 0 0 1 8 0v3M12 14v3','up':'M5 12l7-7 7 7m-7-7v15','book':'M12 6C9 4 6 4 2 4v15c4 0 7 0 10 2 3-2 6-2 10-2V4c-4 0-7 0-10 2zm0 0v15','plus':'M5 12h14M12 5v14','help':'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0ZM9.1 9a3 3 0 1 1 4.7 2.5Q12 12.5 12 14m0 3v.1','zoom':'M16 17l5 5M19 11a8 8 0 1 1-16 0 8 8 0 1 1 16 0ZM7.5 11h7M11 7.5v7','menu':'M3 6h18M3 12h18M3 18h18','x':'M5 5l14 14m0-14L5 19'}[n]
    return f'<svg class="ico" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>'
def appicon(k):
    ext='svg' if k=='first-rep' else 'webp'
    return f'<img class="appicon" src="/studio/{k}.{ext}" width="72" height="72" alt="">'
def contact(subject='Support',en=False):
    priv=subject.startswith('Datenschutz')
    title=('Privacy questions?' if priv else 'Still need help?') if en else ('Fragen zu deinen Daten?' if priv else 'Noch Fragen?')
    copy=('Please tell us which app and what data your request concerns. Leave out personal documents and passwords.' if priv else 'Tell us the app, your device, the iOS version and what happened. Please leave out private details and passwords.') if en else ('Nenne uns die App und sag uns, welche Daten es betrifft. Lass vertrauliche Dokumente und Passwörter bitte weg.' if priv else 'Schreib uns, welche App du nutzt, was passiert ist und welche iOS-Version du hast. Bitte lass private Daten und Passwörter weg.')
    return f'<section class="contact wrap" id="kontakt"><div><h2>{title}</h2><p>{copy}</p></div><a class="btn" href="mailto:{MAIL}?subject={quote(subject)}">{icon("mail")}{MAIL}</a></section>'
def write(url,title,desc,body,subject='Support',en=False,art='hello',navkey=''):
    def T(d,e):return e if en else d
    nav=[('/#apps',T('Apps &amp; Spiele','Apps &amp; games')),('#faq' if 'id="faq"' in body else '/#faq',T('Häufige Fragen','FAQ')),('/privacy/',T('Datenschutz','Privacy'))]
    legal='/impressum/' if HOST==SITE else '/impressum.html'
    terms=(GH if HOST==SITE else '')+'/nutzungsbedingungen.html'
    logo='<a class="brand" href="/"><img src="/studio/darwish.svg" width="42" height="42" alt="">Darwish Games</a>'
    menu=''.join(f'<a href="{u}" class="{"active" if navkey==u else ""}">{v}</a>' for u,v in nav)
    doc=f"""<!doctype html>
<html lang="{'en' if en else 'de'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer">
<title>{esc(title)} · Darwish Games</title><meta name="description" content="{esc(desc)}"><meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{HOST+url}"><meta property="og:image" content="{HOST}/studio/{art}.webp"><meta property="og:title" content="{esc(title)} · Darwish Games"><meta property="og:description" content="{esc(desc)}">
<link rel="icon" href="/studio/darwish.svg"><link rel="preload" href="/studio/dm-700.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/studio/design.css"><script defer src="/studio/tools.js"></script></head>
<body id="top"><a href="#main" class="skip">{T('Zum Inhalt','Skip to content')}</a>
<header class="wrap bar">{logo}<button type="button" class="hamb" aria-label="{T('Menü','Menu')}" aria-controls="primary" aria-expanded="false">{icon('menu')}</button><nav id="primary">{menu}</nav><a class="btn" href="#kontakt" aria-label="{T('Kontakt','Contact')}">{icon('mail')}{T('Kontakt','Contact')}</a></header>
<main id="main">{body}{contact(subject,en)}</main>
<footer class="wrap foot">{logo}<div class="footnav"><a href="/privacy/">{T('Datenschutz','Privacy')}</a><a href="{terms}">{T('Nutzungsbedingungen','Terms')}</a><a href="{legal}">{T('Impressum','Legal notice')}</a><a href="#top" aria-label="{T('Nach oben','Back to top')}">{icon('up')}</a></div>
<small>© 2026 Josef Darwish · {T('Wien, Österreich','Vienna, Austria')}</small></footer>
<dialog id="viewer" aria-label="{T('App-Ansicht','App preview')}"><form method="dialog"><button class="close" aria-label="{T('Schließen','Close')}">{icon("x")}</button></form><img alt=""><p></p></dialog></body></html>"""
    file=ROOT/(url.strip('/')+('/index.html' if url.endswith('/') and url!='/' else '') if url!='/' else 'index.html')
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(doc,encoding='utf-8')
def details(q,ans):
    return '<details><summary>'+q+icon('plus')+'</summary><div>'+ans+'</div></details>'
def home(priv=False):
    art='guard' if priv else 'hello'
    title='Datenschutz' if priv else 'Hilfe und Support'
    h='Deine Daten.<br><em>Deine Wahl.</em>' if priv else 'Wie können wir<br>dir <em>helfen?</em>'
    desc='Wähle eine App und erfahre, welche Daten sie nutzt und wie du sie verwalten kannst.' if priv else 'Hier findest du Anleitungen und Antworten zu unseren Apps und Spielen für dein iPhone.'
    quick='<div class="quick"><a href="#hinweise">Daten verwalten</a><a href="#website">Website &amp; E-Mail</a><a href="#rechte">Deine Rechte</a></div>' if priv else ''
    body=f"""<section class="hero {art}"><div class="wrap"><div class="intro"><p class="eyebrow">{'Datenschutz' if priv else 'Support'}</p><h1>{h}</h1>
    <p class="lead">{desc}</p><form role="search" class="find" action="#apps" hidden>
    {icon("search")}<input type="search" placeholder="Apps suchen" aria-label="App oder Spiel suchen" autocomplete="off" maxlength="60">
    <button aria-label="Ergebnisse anzeigen">{icon('right')}</button></form>{quick}</div>
    <img class="mascot" alt="" width="1200" height="800" fetchpriority="high" src="/studio/{art}.webp"></div></section>
    <section id="apps" class="wrap collection"><div class="heading"><h2>{'Datenschutz je App' if priv else 'Apps &amp; Spiele'}</h2>
    <div class="filters" role="group" aria-label="Nach Kategorie filtern" hidden>""" + ''.join(f'<button type="button" aria-pressed="{"false" if x else "true"}">{s}</button>' for x,s in enumerate(['Alle','Apps','Spiele']))+'</div></div><div class="results" role="status"></div><div class="grid">'
    for k,(n,g,d,p,t,c) in items.items():
        sup,policy=links(k)
        label=esc(n)
        desc2=p if priv else d
        first=f'<a href="{sup}" aria-label="Hilfe für {label}">{icon("book")}Hilfe</a>'
        second=f'<a href="{policy}" aria-label="Datenschutz für {label}">{icon("lock")}Datenschutz</a>'
        body+=f"""<article class="app" data-type="{g}" data-words="{esc(t+' '+p+' '+d+' '+k)}">
        <a class="tile" href="{policy if priv else sup}">{appicon(k)}<div><h3>{label}</h3><p>{esc(desc2)}</p></div></a>
        <div class="go">{second+first if priv else first+second}</div></article>"""
    body+='</div><div hidden class="empty"><h3>Keine passende App gefunden</h3><p>Versuche es mit einem kürzeren Namen oder zeige wieder alle Apps an.</p><button class="btn">Alle anzeigen</button></div></section>'
    if priv:
        info=details('Was passiert beim Löschen einer App?', '<p>Eine lokale Akte, ein Spielstand oder eine Trainingsroutine kann beim Löschen verloren gehen. Sichere wichtige Inhalte vorher, soweit die App das anbietet. Ob eine Gerätesicherung die Daten enthält, hängt von der jeweiligen App und den Einstellungen ab. Bei Paketakte sind die Akten zum Beispiel vom Geräte-Backup ausgeschlossen.</p>')
        info+=details('Werden geteilte Dateien ebenfalls gelöscht?', '<p>Wenn du eine PNG-Kopie aus HideIt oder einen Bericht aus Paketakte exportierst, bleibt diese Datei am gewählten Ziel. Lösche sie dort separat. Bereits versandte Kopien können bei Empfängern verbleiben.</p>')
        info+=details('Wie ändere ich eine Berechtigung?', '<p>Öffne auf deinem iPhone die Einstellungen und wähle unter „Datenschutz &amp; Sicherheit“ die betreffende Funktion, etwa Kamera oder Kalender. Dort kannst du die Freigabe für eine App ändern. Eine entzogene Berechtigung entfernt bereits exportierte Daten nicht.</p>')
        info+=details('Welche Angaben gelten für meine Version?', '<p>In einigen Apps unterscheiden sich die Hinweise zu Werbung und Käufen je nach Version. Vergleiche die Version auf deinem iPhone mit den Angaben in der <a href="#apps">Datenschutzerklärung deiner App</a>. Wenn du unsicher bist, nenne uns in deiner Anfrage den App-Namen und die Versionsnummer.</p>')
        body+='<section class="wrap common" id="hinweise"><div><p class="eyebrow">Praktische Hilfe</p><h2>Daten verwalten</h2></div><div class="questions">'+info+'</div></section>'
        body+=website()
    else:
        body+='<section class="wrap common" id="faq"><div><p class="eyebrow">Gut zu wissen</p><h2>Häufige Fragen</h2></div><div class="questions">'
        body+=details('Was kann ich tun, wenn eine App hängen bleibt?', '<p>Schließe die App und öffne sie erneut. Prüfe, ob im App Store ein Update bereitsteht. Starte bei Bedarf dein iPhone neu. Bevor du die App löschst, sichere wichtige Daten. Lokale Spielstände, Fotos oder Trainingspläne können dabei verloren gehen.</p>')
        body+=details('Wie stelle ich einen Kauf wieder her?', '<p>Verwende denselben Apple Account wie beim Kauf. Öffne in der App den Shop oder die Tarifansicht und wähle „Käufe wiederherstellen“, falls verfügbar. Verbrauchte Spielwährung und lokale Spielstände lassen sich damit nicht zurückholen.</p>')
        body+=details('Wie ändere oder kündige ich ein Abo?', '<p>Öffne auf deinem iPhone die Einstellungen. Tippe auf deinen Namen und dann auf „Abonnements“. Wähle die App und prüfe dort die Laufzeit. <a href="https://apps.apple.com/account/subscriptions">Abonnements bei Apple öffnen</a>. Das Löschen der App beendet kein Abo.</p>')
        body+=details('Wie beantrage ich eine Rückerstattung?', '<p>Öffne <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a> mit dem Apple Account, mit dem du gekauft hast. Wähle den Kauf aus und folge den Schritten von Apple.</p>')
        body+=details('Welche Daten speichert meine App?', '<p>Öffne die <a href="/privacy/">Datenschutzübersicht</a> und wähle deine App aus. Bei unterschiedlichen Versionen findest du dort auch Hinweise zu Änderungen, zum Beispiel bei Werbung.</p>')
        body+='</div></section><section class="wrap spotlight"><img loading="lazy" src="/studio/guard.webp" alt=""><div><p class="eyebrow">Datenschutz</p><h2>Was bleibt auf deinem iPhone?</h2><p>Sieh nach, wie deine App Fotos, Spielstände oder Termine verarbeitet und welche Einstellungen du ändern kannst.</p><a class="btn" href="/privacy/">Zum Datenschutz'+icon('right')+'</a></div></section>'
    write('/privacy/' if priv else '/',title,desc,body,'Datenschutz' if priv else 'Support',art=art,navkey='/privacy/' if priv else '')


def website():
    tech=('Die Supportseite liegt bei GitHub Pages. GitHub protokolliert beim Seitenaufruf unter anderem die IP-Adresse, um den Dienst zu schützen. Mehr dazu findest du in der <a href="https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages">Dokumentation von GitHub Pages</a> und in den <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzhinweisen von GitHub</a>.' if HOST==GH else 'Für die Bereitstellung und den Schutz dieser Seite können ChatGPT Sites (OpenAI) und Cloudflare technische Daten wie IP-Adresse, Browserdaten, aufgerufene Seiten und Zeitpunkte verarbeiten. Einzelheiten findest du bei <a href="https://openai.com/policies/privacy-policy/">OpenAI</a> und <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare</a>.')
    other=GH if HOST==SITE else SITE
    return prose(f"""<h2 id="website">Website und Kontakt</h2><p class="stand">Stand 28. Dezember 2026</p>
    <p>Wir betreiben diese Seite, um dir Anleitungen und einen direkten Kontakt zum Support anzubieten. Die Suche und die Filter laufen in deinem Browser. Darwish Games setzt hier keine eigenen Analyse- oder Werbe-Tracker ein. Die Seite hat kein Kontaktformular.</p>
    <h2>Wer ist verantwortlich?</h2><address>Josef Darwish · Darwish Games<br>Meiselstraße 15–17/7/22<br>1150 Wien, Österreich<br><a href="mailto:{MAIL}">{MAIL}</a></address>
    <h2>Beim Aufruf der Website</h2><p>{tech}</p><p>Die Bereitstellung und Absicherung der Website beruhen auf berechtigtem Interesse (Art. 6 Abs. 1 lit. f DSGVO). Je nach App führen Links zu unserer <a href="{other}/privacy/#website">zweiten Supportseite</a>. Dort findest du die Angaben zum jeweiligen Hosting.</p>
    <h2>Wenn du uns schreibst</h2><p>Der Kontaktlink öffnet dein E-Mail-Programm. Erst wenn du die Nachricht abschickst, erhalten wir deine E-Mail-Adresse, den Text und mögliche Anhänge. Wir verwenden diese Angaben zur Bearbeitung deiner Anfrage. Je nach Zweck gilt Art. 6 Abs. 1 lit. b oder f DSGVO. Google stellt den E-Mail-Dienst bereit.</p>
    <p>Wir bewahren Anfragen nur so lange auf, wie dies für die Bearbeitung, für Nachweise und für gesetzliche Pflichten erforderlich ist. Lass private Inhalte wie Belege, Trainingsdaten und Kalendertermine bitte weg.</p>
    <h2 id="rechte">Deine Rechte</h2><p>Unter den jeweiligen gesetzlichen Voraussetzungen kannst du Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit verlangen. Du kannst einer Verarbeitung widersprechen und erteilte Einwilligungen mit Wirkung für die Zukunft widerrufen.</p>
    <p>Schreibe dazu an <a href="mailto:{MAIL}?subject=Datenschutz">{MAIL}</a>. Du kannst dich auch bei der <a href="https://www.dsb.gv.at/">österreichischen Datenschutzbehörde</a> beschweren.</p>
    <h2>Dienste in den Apps</h2><p>Welche Dienste eine App verwendet, steht in ihrer <a href="#apps">eigenen Datenschutzerklärung</a>. Dort findest du auch versionsabhängige Hinweise. Informationen der Anbieter findest du bei <a href="https://www.apple.com/legal/privacy/">Apple</a>, <a href="https://policies.google.com/privacy">Google</a> und <a href="https://www.revenuecat.com/privacy">RevenueCat</a>.</p>""")
def prose(s,en=False):
    toc=[]
    def heading(m):
        attrs=m[1]
        existing=re.search(r'id="([^"]+)"',attrs)
        hid=existing[1] if existing else 'teil-'+str(len(toc)+1)
        if not existing:attrs+=' id="'+hid+'"'
        label=re.sub(r'^\d+\. ','',m[2])
        toc.append(f'<a href="#{hid}">{label}</a>')
        return f'<h2{attrs}>{m[2]}</h2>'
    s=re.sub(r'<h2([^>]*)>(.*?)</h2>',heading,s,flags=re.S)
    caption='On this page' if en else 'Auf dieser Seite'
    contents=''.join(toc)
    return f'<div class="wrap document"><aside><nav aria-label="{caption}"><h3>{caption}</h3>{contents}</nav><details><summary>{caption}{icon("plus")}</summary>{contents}</details></aside><div class="read">{s}</div></div>'
def source(path):
    doc=(ROOT/(path.lstrip('/')+('index.html' if path.endswith('/') else ''))).read_text(encoding="utf-8")
    main=re.search(r'<main[^>]*>(.*?)</main>',doc,re.S)[1]
    if main.startswith('<div class="w">'):main=main[15:-6]
    return main.strip()
def apphead(k,private):
    n,g,d,p,t,c=items[k]
    sup,policy=links(k)
    en=k in ('miso-day','grandma-rose')
    eyebrow='Privacy policy' if en and private else 'Datenschutz' if private else 'Support'
    if k=='miso-day':
        d='Plan your day with Miso. Find help with calendars, reminders and Premium.'
        p='Your plans, calendar access, widgets and purchases'
    if k=='grandma-rose':
        d='A few minutes of gentle chair exercises a day.'
        p='Workouts, voice guidance, purchases and privacy choices'
    if k=='paketakte' and not private:eyebrow='Support · iOS 17 oder neuer · App 1.0'
    jumps={'grandma-rose':('#de','Deutsch'),'hideit':('#en','English'),'miso-day':('#de','Deutsch')} if not private else {'grandma-rose':('#de','Deutsch'),'hideit':('#en','English')}
    extra=''
    if k in jumps:
        a,b=jumps[k]
        extra=f'<a href="{a}">{b}</a>'
    sub=f'<small>{esc(ALIASES[k])}</small>' if k in ALIASES else ''
    go=(f'<a class="btn" href="{sup}">{icon("book")}{"Support" if en else "Zur Hilfe"}</a>' if private else f'<a class="btn" href="#faq">{icon("help")}{"Questions" if en else "Häufige Fragen"}</a><a href="{policy}">{icon("lock")}{"Privacy" if en else "Datenschutz"}</a>')
    pic='<img src="/studio/guard.webp" class="mascot" alt="" width="1200" height="800">' if private else screenshots(k)
    return f"""<section class="apphead {'guard' if private else 'preview '+k}"><div class="wrap"><div class="intro">{appicon(k)}<p class="eyebrow">{eyebrow}</p><h1>{esc(n)}</h1>{sub}
    <p class="lead">{esc(p if private else d)}</p><div class="actions">{go}{extra}</div></div>{pic}</div></section>"""
def shot(k,i):
    caption=items[k][5].split('|')[i]
    return f'<a href="/studio/{k}-{i}.webp" class="shot" data-caption="{esc(caption)}" aria-label="{esc(caption)} – Zoom"><img alt="{esc(caption)}" src="/studio/{k}-{i}.webp">{icon("zoom")}</a>'
def screenshots(k):
    landscape=k in ('goldfront','raccoons-vs-socks')
    ids=[0] if k=='paketakte' else [1,2] if k=='hideit' else [0,1]
    return '<div class="shots '+('wide' if landscape else '')+'">'+''.join(shot(k,i) for i in ids)+'</div>'
def appprivacy(k):
    path=paths(k)[1]
    s=source(path)
    en=k in ('grandma-rose','miso-day')
    if k=='miso-day':
        s='<p class="stand">Darwish Games · December 27, 2026</p>'+s
    if k=='grandma-rose':s=s.replace('<div id="de">','<div id="de" lang="de">')
    if k=='paketakte':s=s.replace('<div class="intro">','<div>')
    s=re.sub(r'<h1>([^<]+)</h1>',lambda m:'<p class="original">'+m[1]+'</p>' if k not in ('hideit','grandma-rose') else '<p class="langtitle">'+m[1]+'</p>',s)
    if k=='miso-day':s+='<p><a href="/privacy/#rechte">Website and data protection rights (German)</a></p>'
    if k=='paketakte':s+='<p><a href="/privacy/#rechte">Deine Rechte und Kontakt für Datenschutzanfragen</a></p>'
    s=s.replace('<footer>','<div class="subfooter">').replace('</footer>','</div>')
    name=items[k][0]
    write(path,('Privacy policy' if en else 'Datenschutz')+' · '+name, ('Data and privacy choices for '+name if en else name+' – '+items[k][3]+'.'),apphead(k,True)+prose(s,en),'Datenschutz '+name,en,'guard','/privacy/')
def questions(heading,content,id='faq',lang='de'):
    return f'<section class="wrap common" id="{id}" lang="{lang}"><div><p class="eyebrow">Support</p><h2>{heading}</h2></div><div class="questions">{content}</div></section>'
def parsefaq(s,level):
    return re.sub(r'<h'+level+r'>(.+?)</h'+level+r'>(.*?)(?=<h[23]|<footer|$)',lambda m: details(m[1],m[2]),s,flags=re.S)
def extras(k):
    return ''.join(details(esc(q),'<p>'+esc(a)+'</p>') for q,a in FAQ.get(k,[]))
def support(k):
    path=paths(k)[0]
    s=source(path)
    n=items[k][0]
    body=apphead(k,False)
    en=k in ('grandma-rose','miso-day')
    if k=='paketakte':
        steps=re.findall('<li>(.*?)</li>',s)
        body+='<section class="wrap guide"><img loading="lazy" src="/studio/pack.webp" alt="Ein Karton wird für den Versand zugeklebt"><div><h2>Vom Abgabebeleg zum PDF</h2><ol>'+''.join('<li>'+a+'</li>' for a in steps)+'</ol></div></section>'
        body+='<section class="wrap tour"><h2>Ein Blick in die Akte</h2><p>Tippe auf ein Bild, um es zu vergrößern.</p><div>'+''.join('<figure>'+shot(k,i)+'<figcaption>'+esc(items[k][5].split('|')[i])+'</figcaption></figure>' for i in range(1,6))+'</div></section>'
        faq=''.join(details(q,a) for q,a in re.findall(r'<summary>(.+?)</summary>(.*?)</details>',s,re.S))
        faq+=details('Wieso sehe ich trotz mehrerer Bilder nur „1 von 3“?', '<p>Die Anzeige zählt die Motive Verpackung, Artikel und Beleg. Drei Bilder der Verpackung zählen als ein Motiv. Insgesamt kannst du bis zu zwölf Fotos hinzufügen.</p>')
        faq+=details('Was passiert beim Abschließen einer Akte?', '<p>„Als erledigt markieren“ beendet die Erinnerung und behält die Akte. Wenn du sie wieder öffnest, prüfe Datum und Uhrzeit der Erinnerung und wähle bei Bedarf einen neuen Termin.</p>')
        faq+=details('Was hilft, wenn sich das PDF nicht öffnen lässt?', '<p>Wähle für den ersten Versuch nur ein Foto aus und öffne die Vorschau. Nimm die anderen Bilder einzeln dazu. So kannst du erkennen, bei welchem Bild das Problem auftritt.</p>')
        faq+=details('Was bedeutet „Archiv nicht verfügbar“?', '<p>Entsperre dein iPhone und tippe auf „Erneut versuchen“. Lösche die App nicht. Wenn das Problem bleibt, beschreibe uns die Schritte ohne Belege oder Sendungsnummern.</p>')
        faq+=details('Was muss ich vor dem Teilen prüfen?', '<p>Sieh dir Adressen, Etiketten, Betrag und Notiz an. Auch die vorbereitete Nachricht kann den Betrag enthalten. Passe sie vor dem Versand an. Sende private Sendungsdaten nur an den richtigen Empfänger.</p>')
        faq+=details('Wie sichere ich meine Akten vor einem Gerätewechsel?',s.split('Vor einem Gerätewechsel</h2>')[1].split('</section>')[0])
        body+=questions('Häufige Fragen',faq)
    elif k=='hideit':
        for id,lang,raw in re.findall(r'<article id="([^"]+)" lang="([^"]+)">(.*?)</article>',s,re.S):
            part,foot=raw.split('<footer>')
            q=parsefaq(part[part.index('<h2>'):],'2')
            if id=='de':q='<span id="de"></span>'+q
            q+='<div class="subfooter">'+foot.replace('</footer>','</div>')
            body+=questions('Häufige Fragen' if id=='de' else 'HideIt support',q,'faq' if id=='de' else id,lang)
        body+='<div class="wrap tour hide"><h2>Vom Original zur Kopie</h2><div>'+''.join('<figure>'+shot(k,i)+'<figcaption>'+esc(label)+'</figcaption></figure>' for i,label in enumerate(items[k][5].split('|')))+'</div></div>'
    elif k=='miso-day':
        q,ending=s.rsplit('<p><a href="Privacy.html">',1)
        body+=questions('Miso Day FAQ',parsefaq(q,'2')+'<p><a href="Privacy.html">'+ending,lang='en')
        body+=questions('Kalender und Widgets',extras(k),'de')
    elif k=='grandma-rose':
        first,second=s.split('<hr>')
        for part,lang in [(first,'en'),(second,'de')]:
            q=part[part.index('<h3>'):].rsplit('</div>',1)[0]
            text=part.split('</h1>')[1].split('<h3>')[0]
            body+=questions('Questions' if lang=='en' else 'Oma Rosi – Hilfe',text+parsefaq(q,'3'),'faq' if lang=='en' else 'de',lang)
    else:
        intro,rest=s.split('<h2>Häufige Fragen</h2>')
        q,english=rest.split('<h2 lang="en">')
        q=re.sub('<h3>Wann dürfen Löwe und Tiger springen.*?</p>|<h3>Wie erteile ich Frontbefehle.*?</p>', '', q)
        q=re.sub('<h3>(Die Gebetszeiten stimmen nicht|Brauche ich die Standortfreigabe).*?</p>', '', q)
        q=q.replace('Rückerstattungen wickelt Apple ab: reportaproblem.apple.com.', 'Beantrage eine Rückerstattung direkt bei <a href="https://reportaproblem.apple.com/">Apple</a>.')
        q=q.replace('Wähle Pilates zuhause und kündige dort.', 'Wähle Mat Moves beziehungsweise Pilates zuhause und kündige dort.')
        content=extras(k)+parsefaq(q,'3')
        body+=questions('Häufige Fragen',content)
        body+='<div class="wrap pair"><div>'+intro[intro.index('<div class="card">'):]+'</div><div lang="en"><h2>'+english+'</div></div>'
    write(path,n+' · Support',items[k][2] if not en else 'Help, privacy and support for '+n,body,n+' Support',en,navkey='/#apps')
def legal():
    path='/impressum/' if HOST==SITE else '/impressum.html'
    for url,title in ([(path,'Impressum')] if HOST==SITE else [(path,'Impressum'),('/nutzungsbedingungen.html','Nutzungsbedingungen')]):
        cont=source(url).split('</h1>')[1]
        if HOST==SITE:cont=cont.split('<h2>Inhalt der Website')[0]+'<h2>Inhalt der Website</h2><p>Informationen über die Apps und Spiele von Darwish Games, Hilfestellung zur Nutzung und Kontaktmöglichkeiten für Support und Datenschutz.</p>'
        if url=='/impressum.html':
            cont=cont.replace('abrufbar unter ris.bka.gv.at','abrufbar im <a href="https://www.ris.bka.gv.at/">RIS</a>').replace('Mitglied der Wirtschaftskammer Wien','Mitglied der Wirtschaftskammer Wien · <a href="https://firmen.wko.at/josef-darwish/wien/?firmaid=09cba799-27f5-463e-8d8e-4f0e8d9cac33">WKO-Eintrag</a>')
        write(url,title,title+' von Darwish Games, Josef Darwish, Wien.',f'<div class="legalhead"><div class="wrap"><p class="eyebrow">Darwish Games</p><h1>{title}</h1></div></div>'+prose(cont))
def build(out,site=False):
    global ROOT,HOST,FAQ
    ROOT=Path(out)
    HOST=SITE if site else GH
    FAQ=json.loads((BASE/'brand-faq.json').read_text(encoding="utf-8"))
    target=ROOT/'studio'
    target.mkdir(exist_ok=True)
    for f in (BASE/'studio').iterdir():
        if site and re.search(r'-[01]\.webp$',f.name):continue
        if f.is_file():shutil.copyfile(f,target/f.name)
    if site:
        shutil.copytree(BASE/'site-assets',target,dirs_exist_ok=True)
        with (target/'design.css').open('a') as f:f.write('\n.paketakte{--parcel:url(parcel.webp)}\n')
    for k in items:
        if (k in HERE)==site:
            appprivacy(k)
            support(k)
    legal()
    home()
    home(True)

