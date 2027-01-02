import os, html, json

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
STAND = "18. Dezember 2026"
MAIL = "darwishgamingsupport@gmail.com"
OWNER = "Josef Darwish"
BRAND = "Darwish Games"
ADDR = "Meiselstraße 15–17/7/22, 1150 Wien, Österreich"

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#f6f4ef,#121212);--card:light-dark(#fff,#1d1d1d);--ink:light-dark(#1b1b1b,#f2f2f2);--mute:light-dark(#5d5d5d,#a9a9a9);--line:light-dark(#e4e0d6,#2c2c2c);--acc:light-dark(#b34d12,#ff9a5c)}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--acc);text-underline-offset:3px}
header{border-bottom:1px solid var(--line);background:var(--card)}
header .w{display:flex;align-items:center;gap:16px;min-height:60px;flex-wrap:wrap}
header .brand{font-weight:800;color:var(--ink);text-decoration:none;margin-right:auto}
header nav a{color:var(--ink);text-decoration:none;font-weight:600;font-size:15px;margin-left:14px}
.w{max-width:820px;margin:0 auto;padding:0 20px}
main .w{padding-top:36px;padding-bottom:56px}
h1{font-size:clamp(28px,5vw,40px);line-height:1.15;margin:0 0 8px}
h2{font-size:22px;margin:34px 0 10px}
h3{font-size:18px;margin:22px 0 6px}
.lead{font-size:18px;color:var(--mute);margin:0 0 20px}
.stand{color:var(--mute);font-size:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:12px 0}
.apps{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;padding:0;list-style:none}
.apps li{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px}
.apps b{display:block;font-size:17px;margin-bottom:6px}
table{border-collapse:collapse;width:100%;font-size:15px}
td,th{border-bottom:1px solid var(--line);text-align:left;padding:8px 6px;vertical-align:top}
footer{border-top:1px solid var(--line);color:var(--mute);font-size:14px}
footer .w{padding-top:18px;padding-bottom:28px}
ul{padding-left:1.2em}li{margin-bottom:4px}
"""

def page(path, title, body):
    doc = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="robots" content="index,follow">
<style>{CSS}</style></head><body>
<header><div class="w"><a class="brand" href="index.html">{BRAND}</a><nav><a href="index.html#apps">Apps</a><a href="nutzungsbedingungen.html">AGB</a><a href="impressum.html">Impressum</a></nav></div></header>
<main><div class="w">{body}</div></main>
<footer><div class="w">© 2026 {OWNER} · {BRAND} · <a href="mailto:{MAIL}">{MAIL}</a> · <a href="nutzungsbedingungen.html">Nutzungsbedingungen</a> · <a href="impressum.html">Impressum</a></div></footer>
</body></html>"""
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(doc)

VERANTWORTLICH = f"""<h2>1. Verantwortlicher</h2>
<div class="card"><b>{OWNER}</b> ({BRAND})<br>{ADDR}<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></div>
<p>Für alle Fragen zum Datenschutz und zur Ausübung deiner Rechte schreib uns an diese E-Mail-Adresse.</p>"""

RECHTE = """<h2>Deine Rechte</h2>
<p>Du hast nach der DSGVO das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Eine erteilte Einwilligung kannst du jederzeit mit Wirkung für die Zukunft widerrufen. Beschwerden kannst du bei der Österreichischen Datenschutzbehörde (Barichgasse 40–42, 1030 Wien, dsb.gv.at) einreichen.</p>
<h2>Kinder</h2>
<p>Wir erheben wissentlich keine personenbezogenen Daten von Kindern. Die App verlangt kein Konto und keine Angaben wie Name oder Geburtsdatum.</p>
<h2>Website und E-Mail</h2>
<p>Diese Seiten werden über GitHub Pages (GitHub, Inc., USA) bereitgestellt. Beim Aufruf verarbeitet GitHub technisch notwendige Daten wie IP-Adresse, Zeitpunkt und angefragte Seite, um die Seite auszuliefern und abzusichern. Wir setzen auf dieser Website keine Cookies, keine Analyse- und keine Werbedienste ein. Wenn du uns per E-Mail schreibst, verarbeiten wir deine E-Mail-Adresse und den Inhalt deiner Nachricht nur zur Bearbeitung deiner Anfrage (E-Mail-Dienst: Google). Übermittlungen in die USA erfolgen auf Grundlage des EU-US Data Privacy Framework bzw. von Standardvertragsklauseln.</p>
<h2>Änderungen</h2>
<p>Wir passen diese Erklärung an, wenn sich die App oder die Rechtslage ändert. Es gilt die jeweils hier veröffentlichte Fassung.</p>"""

def ads_section(name):
    return f"""<h2>Freiwillige Werbung (Google AdMob)</h2>
<p>{name} kann freiwillige Belohnungs-Videos anzeigen, zum Beispiel um im Spiel einen Bonus zu erhalten. Es gibt keine Werbung, die dich unterbricht, und kein Video startet ohne dein Antippen.</p>
<ul>
<li><b>Nur ab 18 Jahren:</b> Das Spiel fragt einmalig lokal nach deiner Altersgruppe. Nur wenn du angibst, mindestens 18 Jahre alt zu sein, wird das Werbe-SDK überhaupt angefragt. Die Angabe bleibt auf deinem Gerät.</li>
<li><b>Einwilligung:</b> Im Europäischen Wirtschaftsraum, dem Vereinigten Königreich und der Schweiz holen wir über Googles Einwilligungsplattform (User Messaging Platform) deine Einwilligung ein, bevor Werbung geladen wird. Du kannst deine Auswahl im Spiel jederzeit über „Datenschutz-Einstellungen“ ändern.</li>
<li><b>Nicht personalisiert:</b> Wir fordern ausschließlich nicht personalisierte Anzeigen an. Eine Werbe-ID (IDFA) erhält Google nur, wenn du in iOS ausdrücklich App-übergreifendes Tracking erlaubst.</li>
<li><b>Verarbeitete Daten:</b> Google Ireland Limited (Gordon House, Barrow Street, Dublin 4, Irland) verarbeitet dabei IP-Adresse (zur groben Standortbestimmung auf Länderebene), Geräte- und App-Informationen, Interaktionen mit der Anzeige und Diagnosedaten, um Anzeigen auszuliefern, zu begrenzen, abzurechnen und Betrug zu verhindern. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO, § 165 Abs. 3 TKG 2021). Details: <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a>.</li>
</ul>"""

def iap_section(name, revenuecat):
    rc = ""
    if revenuecat:
        rc = """<p>Zur Prüfung, welche Käufe zu deinem Gerät gehören, nutzen wir RevenueCat (RevenueCat, Inc., USA). Dabei werden eine zufällige, pseudonyme App-Nutzerkennung, Kaufbelege und Transaktionsdaten (Produkt, Zeitpunkt, Preis, Land) sowie technische Gerätedaten verarbeitet. Rechtsgrundlage ist die Vertragserfüllung (Art. 6 Abs. 1 lit. b DSGVO). Details: <a href="https://www.revenuecat.com/privacy">revenuecat.com/privacy</a>.</p>"""
    return f"""<h2>In-App-Käufe</h2>
<p>Käufe in {name} werden vollständig über den Apple App Store abgewickelt. Wir erhalten keine Zahlungsdaten wie Kreditkarten- oder Bankdaten. Apple übermittelt uns nur, welches Produkt gekauft wurde, damit es freigeschaltet werden kann. Für die Zahlung gilt die Datenschutzrichtlinie von Apple.</p>
{rc}
<p>Bereits gekaufte Inhalte kannst du jederzeit im Spiel über „Käufe wiederherstellen“ zurückholen.</p>"""

APPS = [
 dict(slug="oakrush", name="Oakrush: Talwacht", kind="game", ads=True, iap=True, rc=False,
      desc="Mittelalterliches Turmverteidigungs-Spiel: verteidige dein Tal mit Türmen und Helden gegen Gegnerwellen.",
      extra="""<h2>Ranglisten</h2><p>Die Ranglisten in iOS-Build 304 bleiben auf deinem Gerät. Apple Game Center ist in diesem Build nicht aktiviert; Spielnamen oder Punkte werden darüber nicht übermittelt.</p>"""),
 dict(slug="raccoons-vs-socks", name="Raccoons vs. Socks", kind="game", ads=True, iap=True, rc=True,
      desc="Tower-Defense mit Waschbären: platziere und verbessere Verteidiger gegen Wellen von Socken.", extra=""),
 dict(slug="roof-rush", name="Roof Rush", kind="game", ads=True, iap=True, rc=True,
      desc="Dachlauf-Spiel mit Katzen: springe über die Dächer verschiedener Länder und sammle Münzen.", extra=""),
 dict(slug="deen-daily", name="Deen Daily", kind="deen", ads=False, iap=False, rc=False,
      desc="Islamischer Alltagsbegleiter mit Gebetszeiten, Qibla-Richtung, Koran und Erinnerungen.", extra=""),
 dict(slug="kraftstart", name="Kraftstart", kind="fit", ads=False, iap=False, rc=False,
      desc="Calisthenics-Training für Einsteiger und Fortgeschrittene mit Übungen und Trainingsplänen.", extra=""),
 dict(slug="pilates-zuhause", name="Pilates zuhause – 3D Training", kind="fit", ads=False, iap=False, rc=False,
      desc="Pilates-Workouts für zuhause mit einer animierten 3D-Trainerin.", extra=""),
]

OFFLINE_APPS = [
 dict(slug="goldfront", name="Goldfront", kind="offline", ads=False, iap=False, rc=False,
      desc="Echtzeitstrategie im Querformat. Sichere Goldadern, schicke Truppen an die Front und verteidige deine Festung in drei Epochen.",
      local_data="Kartenauswahl, Aussehen deiner Einheiten, Ton, absolvierte Aufgaben und Spielstatistiken",
      faq=[("Wie beginne ich eine Schlacht?", "Dreh das iPhone ins Querformat und wähle Goldtal und Leicht. Bilde einen Gräber und einen Krieger aus. Ziehe das Schlachtfeld zur Seite oder tippe auf die Minikarte."),
           ("Warum versiegt das Gold?", "Jede Ader hat einen festen Vorrat. Ist sie erschöpft, muss der Gräber eine andere Ader finden. Mit dem nächsten Außenposten verkürzt du den Weg."),
           ("Wie erteile ich Frontbefehle?", "Tippe im Modus Frontbefehle auf die Aufgabe unter der Minikarte. Das Spiel pausiert, bis du dich entschieden hast. Im klassischen Modus stehen keine Befehle zur Verfügung.")],
      extra=""),
 dict(slug="tierschach", name="Tierschach 3D", kind="offline", ads=False, iap=False, rc=False,
      desc="Lerne das Brettspiel Dou Shou Qi in 3D. Spiele gegen den Computer oder zu zweit an einem Gerät und übe mit Lektionen und Rätseln.",
      local_data="Sprache, Spielstatistiken, Einstellungen, bearbeitete Aufgaben, die letzte Partie und Lernfortschritt",
      faq=[("Wie wechsle ich die Sprache?", "Tippe im Startmenü auf die Weltkugel und wähle Deutsch. Für den ersten Zug wählst du ein Tier und danach eines der markierten Zielfelder."),
           ("Wann dürfen Löwe und Tiger springen?", "Beide springen in gerader Linie über den Fluss. Steht eine Ratte im Wasser auf der Sprunglinie, ist der Sprung versperrt."),
           ("Was bedeuten die täglichen Grenzen?", "Du kannst pro Tag drei neue Lektionen und drei neue Übungsrätsel beginnen. Dazu kommen fünf Tagesrätsel. Abgeschlossene Aufgaben kannst du wiederholen. Partien sind auf jeder Spielstufe unbegrenzt.")],
      extra=""),
]

# Mention earlier ad-free builds while the new versions are under review.
AD_NOTICE_DATE = "27. Dezember 2026"
MENU_BANNERS = {
    "goldfront": ("301", "401"),
    "tierschach": ("301", "401"),
    "kraftstart": ("103", "403"),
    "grandma-rose": ("103", "402"),
    "pilates-zuhause": ("1", "401"),
}

# Keep the existing URLs and app directory intact. The two renamed apps have a
# distinct ATT threshold in addition to the earlier banner-enabled test builds.
FITNESS_UPDATES = {
    "kraftstart": ("First Rep", "406"),
    "pilates-zuhause": ("Mat Moves", "403"),
}

def fitness_scope(slug, lang):
    if slug == "kraftstart":
        if lang == "en":
            return ("Version 1.0 of Kraftstart (build 103) has no ads. In First Rep 1.1 (from build 406), a non-personalized Google AdMob banner may appear only on the app’s home screen. "
                    "In the First Rep 1.2 update (build 408), a banner may appear only on the completion screen after a fully completed guided workout. The home screen in 1.2, exercise guides, plans, workouts in progress and progress view remain ad-free. "
                    "The app requests a banner only if you allow tracking in iOS and Google’s consent service (UMP) allows an ad request. Declining tracking does not limit any features or change your access.")
        return ("Die Version Kraftstart 1.0 (Build 103) ist werbefrei. In First Rep 1.1 (ab Build 406) kann ein nicht personalisiertes Banner von Google AdMob ausschließlich auf der Startseite erscheinen. "
                "Im Update First Rep 1.2 (Build 408) kann ein Banner ausschließlich in der Abschlussansicht einer vollständig absolvierten geführten Trainingseinheit erscheinen. Die Startseite in 1.2, Übungsanleitungen, Pläne, laufendes Training und die Fortschrittsansicht bleiben werbefrei. "
                "Die App fordert es nur an, wenn du Tracking in iOS erlaubst und Googles Einwilligungsdienst (UMP) die Anzeigenanfrage zulässt. Eine Ablehnung schränkt keine Funktionen ein und ändert deinen Zugang nicht.")
    new, build = FITNESS_UPDATES[slug]
    old = MENU_BANNERS[slug][0]
    mat = slug == "pilates-zuhause"
    original = "Pilates zuhause" if mat else "Kraftstart"
    if lang == "en":
        where = ("only in the optional Studio preview before your first subscription. The purchase screen, trial, subscription and workouts remain ad-free."
                 if mat else "only on the app’s home screen. Exercise guides, plans, workouts and progress remain ad-free.")
        return (f"Version 1.0 of {original} (build {old}) has no ads. In the {new} 1.1 update, "
                f"starting with build {build}, a non-personalized Google AdMob banner may appear {where} "
                "The app requests a banner only if you allow tracking in iOS and Google’s consent service (UMP) allows an ad request. "
                "Declining tracking does not limit any features or change your access.")
    where = ("nur in der freiwilligen Studio-Vorschau vor dem ersten Abo erscheinen. Kaufseite, Testphase, Abo und Training bleiben werbefrei."
             if mat else "nur auf der Startseite der App erscheinen. Anleitungen, Pläne, Training und Fortschrittsansicht bleiben werbefrei.")
    return (f"Die Version {original} 1.0 (Build {old}) ist werbefrei. Im Update auf {new} 1.1 "
            f"kann ab Build {build} ein nicht personalisiertes Banner von Google AdMob {where} "
            "Die App fordert es nur an, wenn du Tracking in iOS erlaubst und Googles Einwilligungsdienst (UMP) die Anzeigenanfrage zulässt. "
            "Eine Ablehnung schränkt keine Funktionen ein und ändert deinen Zugang nicht.")

def fitness_choices(slug, lang):
    mat = slug == "pilates-zuhause"
    if lang == "en":
        path = ("In the optional Studio preview, choose “Ad options and reporting”, then “Privacy choices”. The preview isn’t part of the ad-free training area."
                if mat else "In 1.1, tap “Privacy options” on the home screen when available; in 1.2, open the app’s settings and tap “Privacy options” when available.")
        return ("To withdraw tracking permission, open Settings → Privacy & Security → Tracking and turn off the app’s permission. "
                "This stops new banner requests. Google’s privacy choices are separate. " + path +
                " Opening these options yourself can contact Google UMP even without tracking permission. "
                "Where Google offers a form, you can change or withdraw consent for future processing. "
                "With iOS tracking still enabled, some choices may allow limited ads.")
    path = ("Tippe in der freiwilligen Studio-Vorschau auf „Werbeoptionen und Anzeige melden“ und dann auf „Datenschutzauswahl“. Im werbefreien Trainingsbereich gibt es diese Vorschau nicht."
            if mat else "Tippe in 1.1 auf der Startseite auf „Datenschutzoptionen“, falls die Schaltfläche angezeigt wird; in 1.2 findest du diese Auswahl in den App-Einstellungen, sofern sie angezeigt wird.")
    return ("Du kannst die Tracking-Erlaubnis unter „Einstellungen“ → „Datenschutz & Sicherheit“ → „Tracking“ für diese App ausschalten. "
            "Dann fordert die App keine neuen Banner an. Deine Auswahl bei Google ist davon getrennt. " + path +
            " Wenn du diese Optionen selbst öffnest, kann sich Google UMP auch ohne Tracking-Erlaubnis mit Google verbinden. "
            "Wenn Google ein Formular anbietet, kannst du dort deine Einwilligung für die Zukunft ändern oder widerrufen. "
            "Bleibt Tracking in iOS erlaubt, können je nach Auswahl weiterhin eingeschränkte Anzeigen erscheinen.")

def fitness_report(slug, lang):
    mat = slug == "pilates-zuhause"
    if lang == "en":
        detail = ("The draft may include the app name and the AdMob response ID for that ad. This is not your device’s advertising ID."
                  if mat else "The draft subject may include the app name and the banner placement ID.")
        return ("Tap “Report an ad” or write to " + MAIL + ". " + detail +
                " Review or edit the draft before sending it. Nothing is sent automatically. "
                "Include the approximate time and a brief description. Leave out personal and health information.")
    detail = ("Der Entwurf kann den App-Namen und die AdMob-Antwort-ID der Anzeige enthalten. Diese Kennung unterscheidet sich von der Werbe-ID deines Geräts."
              if mat else "Der Betreff des Entwurfs kann den App-Namen und die Kennung des Anzeigenplatzes enthalten.")
    return ("Tippe auf „Werbung melden“ oder schreibe an " + MAIL + ". " + detail +
            " Du kannst den Entwurf vor dem Absenden prüfen und bearbeiten. Die App sendet nichts automatisch. "
            "Nenne den ungefähren Zeitpunkt und beschreibe die Anzeige kurz. Bitte lass persönliche Angaben und Gesundheitsdaten weg.")

def ad_scope(slug, lang="de"):
    """Match the installed iOS app, whether or not a particular ad loads."""
    if slug == "kraftstart":
        return fitness_scope(slug, lang)
    if slug == "oakrush":
        if lang == "en":
            return ("iOS build 301 has no ads. Starting with build 302, the app may offer an optional AdMob video "
                    "for a revival or victory bonus after checking purchase entitlements and completing the required "
                    "privacy checks. Ads are loaded only when you tap the reward button; videos never start automatically.")
        return ("Der iOS-Build 301 ist werbefrei. Ab Build 302 kann die App nach Prüfung der Kaufberechtigungen "
                "und den erforderlichen Datenschutzabfragen freiwillige AdMob-Videos für eine Wiederbelebung "
                "oder einen Siegbonus anbieten. Anzeigen werden erst nach dem Antippen der Belohnung geladen; "
                "Videos starten nicht automatisch.")
    old, first = MENU_BANNERS[slug]
    if lang == "en":
        where = {
            "grandma-rose": "on the Today screen during the seven free days, only if no prior purchase is found. Exercises, onboarding and the purchase screen remain ad-free, as does access by subscription or one-time unlock.",
            "kraftstart": "on the home screen. Exercise instructions, training sessions and progress are ad-free.",
            "pilates-zuhause": "in the optional Studio preview before a first subscription. The purchase screen, trial, subscription and all training sessions remain ad-free.",
        }.get(slug, "in the main menu. Gameplay is ad-free.")
        return (f"iOS build {old} has no ads. Starting with build {first}, a non-personalized banner may appear {where}")
    where = {
        "grandma-rose": "auf der Heute-Seite der sieben kostenlosen Tage erscheinen, sofern kein früherer Kauf vorliegt. Einführung, Übungen und Kaufseite bleiben werbefrei, ebenso die Nutzung mit Abo oder Einmalkauf.",
        "kraftstart": "auf der Startseite erscheinen. Übungsanleitungen, Training und Fortschrittsansicht bleiben werbefrei.",
        "pilates-zuhause": "vor dem ersten Abo in der freiwilligen Studio-Vorschau erscheinen. Kaufseite, Probeabo, bezahltes Abo und alle Trainingseinheiten bleiben werbefrei.",
    }.get(slug, "im Hauptmenü erscheinen. Während des Spiels gibt es keine Werbung.")
    return (f"Der iOS-Build {old} ist werbefrei. Ab Build {first} kann ein nicht personalisiertes Banner {where}")

def fitness_details(slug, lang):
    new, build = FITNESS_UPDATES[slug]
    first = MENU_BANNERS[slug][1]
    mat = slug == "pilates-zuhause"
    choices = html.escape(fitness_choices(slug, lang))
    versions = "1.1" if mat else ("1.1 and 1.2" if lang == "en" else "1.1 und 1.2")
    earlier = ("in the same place" if mat else "on the home screen") if lang == "en" else ("an derselben Stelle" if mat else "auf der Startseite")
    report = html.escape(fitness_report(slug, lang)).replace(MAIL, f'<a href="mailto:{MAIL}">{MAIL}</a>')
    if lang == "en":
        diagnostics = ("Mat Moves disables the ad SDK’s crash reporting and automatic device location collection. An IP address may still indicate an approximate location."
                       if mat else "Google may also process crash reports from the ad SDK.")
        return f"""<section lang="en" id="ads-en"><h2>Ads and privacy choices in {new} {versions}</h2>
<p>Earlier test versions (from build {first} up to but excluding build {build}) could show a banner {earlier}. The iOS tracking permission described here is required from build {build}.</p>
<p>If you decline App Tracking Transparency (ATT), or permission is restricted or unavailable, the app does not request ads. With permission, Google may use your device’s advertising identifier to measure ads across apps and websites. The app requests only non-personalized ads.</p>
<p>Google UMP may contact Google before the first ad to check which privacy options apply and request consent where required. The app does not share health information, exercise selections or workout history for advertising.</p>
<p>Google and the ad partners shown in the privacy options may process your IP address, approximate location, device and app identifiers, consent choices, ad views and taps, usage, performance and other diagnostics. {diagnostics} These data help serve, measure and bill for ads, limit how often they appear, diagnose errors and prevent fraud. Even non-personalized ads may involve reading or storing device identifiers.</p>
<h3>Changing your choices</h3><p>{choices}</p>
<p>Where required, consent is the basis for storing or reading information on your device and processing personal data. Google may process data outside your country, including in the US. See <a href="https://policies.google.com/technologies/partner-sites?hl=en">how Google uses data</a>, <a href="https://policies.google.com/technologies/retention?hl=en">retention periods</a> and <a href="https://policies.google.com/privacy/frameworks?hl=en">transfer safeguards</a>.</p>
<h3>Reporting an ad is optional</h3><p>{report}</p></section>"""
    diagnostics = ("Mat Moves schaltet die Absturzberichte des Werbe-SDK und dessen automatische Standortabfrage am Gerät aus. Aus der IP-Adresse lässt sich dennoch eine ungefähre Region ableiten."
                   if mat else "Google kann auch Absturzberichte des Werbe-SDK verarbeiten.")
    return f"""<section id="werbung"><h2>Werbung und Datenschutzoptionen in {new} {versions}</h2>
<p>In früheren Testfassungen (ab Build {first}, vor Build {build}) konnte {earlier} bereits ein Banner erscheinen. Die hier beschriebene Tracking-Freigabe in iOS ist ab Build {build} erforderlich.</p>
<p>Lehnst du die iOS-Trackinganfrage (App Tracking Transparency, ATT) ab, ist die Erlaubnis eingeschränkt oder fehlt sie, fordert die App keine Werbung an. Mit deiner Erlaubnis kann Google die Werbe-ID deines Geräts verwenden, um die Wirkung von Werbung über Apps und Websites hinweg zu messen. Die App fordert ausschließlich nicht personalisierte Anzeigen an.</p>
<p>Google UMP kann vor der ersten Anzeige eine Verbindung zu Google herstellen, um die nötigen Datenschutzoptionen zu bestimmen und gegebenenfalls deine Einwilligung einzuholen. Die App gibt weder Gesundheitsdaten noch deine Übungsauswahl oder deinen Trainingsverlauf für Werbezwecke weiter.</p>
<p>Google und die in den Datenschutzoptionen genannten Werbepartner können IP-Adresse, ungefähren Standort, Geräte- und App-Kennungen, Datenschutzauswahl, angezeigte Werbung, Klicks, Nutzungs-, Leistungs- und weitere Diagnosedaten verarbeiten. {diagnostics} Diese Daten dienen der Auslieferung, Messung und Abrechnung von Anzeigen, der Begrenzung ihrer Häufigkeit, der Fehleranalyse und dem Schutz vor Betrug. Auch bei nicht personalisierten Anzeigen können Dienste Kennungen auf dem Gerät speichern oder auslesen.</p>
<h3>Auswahl ändern oder widerrufen</h3><p>{choices}</p>
<p>Soweit erforderlich, dient die Einwilligung als Grundlage für das Speichern oder Auslesen von Informationen auf dem Gerät. Für die damit verbundene Verarbeitung personenbezogener Daten gilt Art. 6 Abs. 1 lit. a DSGVO. Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland, kann Daten auch außerhalb des EWR verarbeiten, etwa in den USA. Google erläutert die <a href="https://policies.google.com/technologies/partner-sites?hl=de">Datennutzung</a>, die <a href="https://policies.google.com/technologies/retention?hl=de">Speicherdauer je nach Zweck</a> und die <a href="https://policies.google.com/privacy/frameworks?hl=de">Schutzmaßnahmen bei Übermittlungen</a>.</p>
<h3>Freiwillige Werbemeldung</h3><p>{report}</p></section>"""

def ad_details(slug, lang="de"):
    """Bilingual details applying only to the versions identified above."""
    if slug in FITNESS_UPDATES:
        return fitness_details(slug, lang)
    is_fitness = slug in {"kraftstart", "pilates-zuhause", "grandma-rose"}
    if lang == "en":
        exclusion = ("The app does not share answers about your health, exercises, workout history or fitness data for advertising."
                     if is_fitness else "The app does not share your saved games or progress for advertising.")
        return f"""<section lang="en" id="ads-en"><h2>Ads and privacy choices</h2>
<p>These details apply only to ad-enabled versions. The app requests non-personalized ads through Google AdMob. {exclusion}</p>
<p>The Google consent service (UMP) may contact Google to check which privacy choices are needed. When consent is required, the app provides a choice. You can reopen the privacy options in the app to change your decision. Withdrawal applies to future processing. Depending on your choices and region, limited ads may still appear.</p>
<p>Google and the ad partners shown in the privacy options may process your IP address and approximate location, device and app identifiers, consent choices, ad views and taps, usage, performance and crash information. They use this information to serve, measure and bill for ads, limit how often they appear, diagnose errors and prevent fraud. Non-personalized ads can still involve storing or reading device identifiers.</p>
<p>Where required, consent is the basis for storing or reading information on your device and processing personal data. Google may process data outside your country, including in the US. See <a href="https://policies.google.com/technologies/partner-sites?hl=en">how Google uses data</a>, <a href="https://policies.google.com/technologies/retention?hl=en">retention periods</a> and <a href="https://policies.google.com/privacy/frameworks?hl=en">transfer safeguards</a>.</p>
<p>To report an inappropriate ad, email <a href="mailto:{MAIL}">{MAIL}</a> with the app name, approximate time and a brief description. Please leave out personal or health information.</p></section>"""
    exclusion = ("Die App übermittelt für Werbezwecke keine Gesundheitsdaten, Antworten zu Übungen oder Trainingsverläufe."
                 if is_fitness else "Die App gibt für Werbung keine Spielstände oder Lernfortschritte weiter.")
    return f"""<section id="werbung"><h2>Werbung und Datenschutzoptionen</h2>
<p>Diese Angaben gelten nur für Versionen mit Werbung. Die App fordert über Google AdMob nicht personalisierte Anzeigen an. {exclusion}</p>
<p>Googles Dienst für die Einwilligung (UMP) kann bereits vor der ersten Anzeige eine Verbindung zu Google herstellen, um die erforderlichen Auswahlmöglichkeiten zu ermitteln. Wo eine Einwilligung erforderlich ist, fragt die App danach. Über die Datenschutzoptionen in der App lässt sich die Entscheidung für die Zukunft ändern oder widerrufen. Je nach Auswahl und Region können weiterhin eingeschränkte Anzeigen erscheinen.</p>
<p>Google und die in den Datenschutzoptionen genannten Werbepartner können die IP-Adresse, den daraus abgeleiteten ungefähren Standort, Geräte- und App-Kennungen, die Datenschutzauswahl, angezeigte Werbung, Klicks, Nutzungs-, Leistungs- und Absturzdaten verarbeiten. Dies dient der Auslieferung, Messung und Abrechnung, der Begrenzung der Häufigkeit von Anzeigen, der Fehleranalyse und dem Schutz vor Betrug. Auch bei nicht personalisierten Anzeigen können Kennungen auf dem Gerät gespeichert oder ausgelesen werden.</p>
<p>Soweit erforderlich, dient die Einwilligung als Grundlage für das Speichern oder Auslesen von Informationen auf dem Gerät. Für die damit verbundene Verarbeitung personenbezogener Daten gilt Art. 6 Abs. 1 lit. a DSGVO. Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland, kann Daten auch außerhalb des EWR verarbeiten, etwa in den USA. Google erläutert die <a href="https://policies.google.com/technologies/partner-sites?hl=de">Datennutzung</a>, die <a href="https://policies.google.com/technologies/retention?hl=de">Speicherdauer je nach Zweck</a> und die <a href="https://policies.google.com/privacy/frameworks?hl=de">Schutzmaßnahmen bei Übermittlungen</a>.</p>
<p>Unpassende Werbung lässt sich per E-Mail an <a href="mailto:{MAIL}">{MAIL}</a> melden. Der App-Name, der ungefähre Zeitpunkt und eine kurze Beschreibung genügen. Bitte keine persönlichen Angaben oder Gesundheitsdaten mitschicken.</p></section>"""

def uses_versioned_ads(slug):
    return slug in MENU_BANNERS or slug == "oakrush"

def privacy(a):
    n = a["name"]
    slug = a["slug"]
    if slug in FITNESS_UPDATES:
        n = f"{FITNESS_UPDATES[slug][0]} ({n})"
    scope = fitness_scope if slug in FITNESS_UPDATES else ad_scope
    versioned = uses_versioned_ads(slug)
    stand = "21. Dezember 2026" if a["kind"] == "offline" or a["slug"] == "pilates-zuhause" else STAND
    if versioned:
        stand = AD_NOTICE_DATE
    if slug == "oakrush":
        stand = "31. Dezember 2026"
    if slug == "kraftstart":
        stand = "2. Januar 2027"
    parts = [f"<h1>Datenschutzerklärung – {html.escape(n)}</h1>",
             f'<p class="stand">Stand: {stand}</p>',
             (f'<p class="lead">{html.escape(n)} braucht kein separates App-Konto. {scope(slug, "de")}</p>'
              if versioned else
              f'<p class="lead">Kurz gesagt: {html.escape(n)} braucht kein Konto, und deine Daten aus der App bleiben auf deinem Gerät.' +
             (" Werbung gibt es nur freiwillig und nur nach Einwilligung." if a["ads"] else " Es gibt keine Werbung und kein Tracking.") + "</p>"),
             VERANTWORTLICH,
             "<h2>2. Daten auf deinem Gerät</h2>"]
    if a["kind"] == "game":
        if slug == "oakrush":
            parts.append("<p>Spielstand, Fortschritt, freigeschaltete Inhalte, lokale Bestenlisten, Kaufgutschriften und Einstellungen (z. B. Lautstärke) werden auf deinem iPhone gespeichert. Wir betreiben dafür keinen eigenen Server und haben keinen Zugriff auf die lokalen Daten. Wenn du die App löschst, werden diese lokalen Daten entfernt.</p>")
        else:
            parts.append("<p>Spielstand, Fortschritt, freigeschaltete Inhalte, Einstellungen (z. B. Lautstärke) und die gewählte Altersgruppe werden nur lokal auf deinem iPhone gespeichert. Wir haben keinen Zugriff darauf. Wenn du die App löschst, werden diese Daten entfernt.</p>")
    elif a["kind"] == "offline":
        parts.append(f'<p>Für das Spielen selbst ist keine Internetverbindung erforderlich. {html.escape(a["local_data"])} werden auf deinem Gerät gespeichert. Deine bisherigen Ergebnisse können lokal für freiwillige Übungsvorschläge verwendet werden. Du kannst diese Vorschläge ignorieren. Wenn du die App samt ihren Daten löschst, wird auch dein lokaler Fortschritt entfernt.</p>')
        parts.append("<h2>3. Ton und freiwillige Einführung</h2><p>Die Einführung kann übersprungen werden. Für die Sprachausgabe werden nur vom System als lokal gemeldete Stimmen angesprochen. Es gibt keine Sprachaufnahme und die App benötigt keinen Zugriff auf das Mikrofon.</p>")
        parts.append("<h2>4. Testversion</h2><p>Bei einer Installation über TestFlight verarbeitet Apple Informationen zum Testbetrieb. Apple kann zum Beispiel Angaben zu Installationen und Abstürzen sowie freiwillig eingereichtes Feedback an Entwickler weitergeben. <a href='https://testflight.apple.com/'>Hinweise von Apple zu TestFlight</a></p>")
    elif a["kind"] == "deen":
        parts.append("<p>Einstellungen, gewählte Stadt oder Moschee, Lesezeichen, Fortschritt, Dhikr-Zähler, Erinnerungen und zwischengespeicherte Gebetszeiten werden nur lokal auf deinem iPhone gespeichert. Es gibt kein Konto, keine Werbung, keine Analyse- oder Tracking-Dienste. Wenn du die App löschst, werden diese Daten entfernt.</p>")
        parts.append("""<h2>3. Standort (optional)</h2>
<p>Du kannst deine Stadt manuell wählen, dann wird kein Standort abgefragt. Nur wenn du ausdrücklich „Standort verwenden“ wählst, fragt iOS nach deiner Erlaubnis. Die Koordinaten werden für Gebetszeiten und die Qibla-Richtung verwendet und nicht als Verlauf gespeichert. Die Erlaubnis kannst du jederzeit in den iOS-Einstellungen entziehen.</p>
<h2>4. Online-Dienste</h2>
<ul>
<li><b>Gebetszeiten:</b> Für die Online-Berechnung werden gerundete Koordinaten bzw. die gewählte Stadt, Datum, Zeitzone und Berechnungsmethode an den Dienst AlAdhan (aladhan.com) übermittelt. Dabei erhält der Anbieter technisch deine IP-Adresse.</li>
<li><b>Koran-Audio:</b> Beim Abspielen wird das Audio über Al Quran Cloud / Islamic Network gestreamt. Dabei erhält der Anbieter technisch deine IP-Adresse.</li>
<li><b>Routen:</b> Nur wenn du eine Route zu einer Moschee öffnest, wird die Zieladresse an Apple Karten oder Google Maps übergeben.</li>
</ul>
<p>Rechtsgrundlage ist die Bereitstellung der von dir genutzten Funktion (Art. 6 Abs. 1 lit. b DSGVO). Diese Anbieter können Daten auch außerhalb der EU verarbeiten.</p>""")
    else:
        if versioned:
            parts.append("<p>Trainingsplan, absolvierte Einheiten, Fortschritt und Einstellungen bleiben auf deinem Gerät. Beim Löschen der App werden diese lokalen Daten entfernt.</p>")
        else:
            parts.append("<p>Trainingsplan, absolvierte Einheiten, Fortschritt und Einstellungen werden nur lokal auf deinem iPhone gespeichert. Es gibt kein Konto, keine Werbung, keine Analyse- oder Tracking-Dienste, und es werden keine Gesundheitsdaten an uns oder Dritte übertragen. Wenn du die App löschst, werden diese Daten entfernt.</p>")
        if a["slug"] == "pilates-zuhause":
            parts[-1]=parts[-1].replace("auf deinem iPhone", "auf deinem iPhone oder iPad").replace("Es gibt kein Konto", "Es gibt kein separates App-Konto")
            parts.append('<h2>Abonnement und Kaufprüfung</h2><p>Apple verarbeitet den Abschluss, die Verlängerung und die Wiederherstellung des Abonnements über deinen Apple Account. Die App prüft die von Apple signierten Kaufnachweise mit StoreKit auf deinem Gerät, um den Zugang zum Training freizuschalten. Wir erhalten keine Zahlungsdaten. Wenn du die App löschst, bleibt ein laufendes Abonnement bestehen. <a href="https://support.apple.com/de-at/118428">Abo bei Apple verwalten oder kündigen</a>.</p>')
    if slug == "oakrush":
        parts.append("""<h2>In-App-Käufe</h2>
<p>Apple verarbeitet den Kauf des einmaligen Eichenpasses und der Alexandrit-Pakete. Die App prüft die von Apple signierten Kaufnachweise mit StoreKit auf deinem Gerät und speichert bereits verbuchte Transaktionen und die kumulierten Kaufgutschriften lokal. Wir erhalten keine Zahlungsdaten wie Kreditkarten- oder Bankdaten. Für die Zahlungsabwicklung gilt <a href="https://www.apple.com/legal/privacy/">Apples Datenschutzrichtlinie</a>.</p>
<p>Der dauerhafte Eichenpass lässt sich mit demselben Apple Account über „Käufe wiederherstellen“ erneut abrufen. Verbrauchte Alexandrit-Pakete, der lokale Fortschritt und Gegenstände werden nicht automatisch auf einem anderen Gerät oder nach einer Neuinstallation wiederhergestellt.</p>""")
    elif a["iap"]:
        parts.append(iap_section(n, a["rc"]))
    if versioned:
        parts.append(ad_details(slug))
    elif a["ads"]:
        parts.append(ads_section(n))
    parts.append(a["extra"])
    parts.append("<h2>Kein Verkauf von Daten</h2><p>Wir verkaufen keine personenbezogenen Daten und erstellen keine Nutzerprofile.</p>")
    parts.append(RECHTE)
    parts.append("""<h2 lang="en">Summary in English</h2><p lang="en">""" + html.escape(n) +
                 (" keeps training data on your device. No separate app account is needed. Apple handles subscription payments and restores. The app checks signed transactions on your device. We do not receive your payment details." if a["slug"] == "pilates-zuhause" else
                  " requires no app account. Progress is stored on your device." if versioned else
                  " requires no account; app data stays on your device.") +
                 (" Purchases are processed by Apple. The app verifies signed StoreKit transactions locally and stores credited purchases on your device. We do not receive payment details. The permanent Oak Pass is restorable with the same Apple Account; consumed currency and progress do not automatically transfer. Game Center is disabled in build 304 and rankings stay on your device." if slug == "oakrush" else
                  " Purchases are processed by Apple" + (" and verified via RevenueCat" if a["rc"] else "") + "." if a["iap"] else "") +
                 (" " + scope(slug, "en") if versioned else
                  " Optional rewarded ads (Google AdMob) are shown only to users who state they are 18+, only after consent (Google UMP in the EEA/UK/CH) and only non-personalized." if a["ads"] else " No ads, no analytics, no tracking.") +
                 (" Location is optional and used only for prayer times and qibla; prayer times may be fetched from AlAdhan and Quran audio streamed from Al Quran Cloud." if a["kind"] == "deen" else "") +
                 f" Contact: {MAIL}.</p>")
    if versioned:
        parts.append(ad_details(slug, "en"))
    page(f"{a['slug']}-datenschutz.html", f"Datenschutz – {n}", "\n".join(parts))

def support(a):
    n = a["name"]; slug = a["slug"]
    faq = list(a.get("faq", []))
    if a["iap"]:
        faq.append(("Wie stelle ich Käufe wieder her?", "Öffne im Spiel den Shop und tippe auf „Käufe wiederherstellen“. Verwende dieselbe Apple-ID wie beim Kauf. Falls es nicht klappt, schick uns Produktname und Datum des Kaufs, aber niemals Passwörter oder Zahlungsdaten."))
        faq.append(("Wie bekomme ich eine Rückerstattung?", "Rückerstattungen wickelt Apple ab: reportaproblem.apple.com."))
    versioned = uses_versioned_ads(slug)
    if versioned:
        faq.append(("Wann sehe ich Werbung?", ad_scope(slug)))
        faq.append(("Wie melde ich eine unangemessene Anzeige?", f"Schreib uns an {MAIL}. Nenne die App, den ungefähren Zeitpunkt und den Inhalt der Anzeige. Bitte lass persönliche Daten und Gesundheitsangaben weg."))
    elif a["ads"]:
        faq.append(("Muss ich Werbung ansehen?", "Nein. Werbung gibt es nur als freiwilliges Belohnungs-Video, nur ab 18 Jahren und nur nach deiner Einwilligung. Deine Auswahl änderst du im Spiel unter „Datenschutz-Einstellungen“."))
    if a["kind"] == "game":
        faq.append(("Wo wird mein Spielstand gespeichert?", "Lokal auf deinem iPhone. Wenn du die App löschst, geht der Spielstand verloren."))
    if a["kind"] == "deen":
        faq.append(("Die Gebetszeiten stimmen nicht?", "Prüfe in den Einstellungen Stadt bzw. Standort und Berechnungsmethode. Lokale Moscheen veröffentlichen teils eigene Zeiten. Im Zweifel gilt der Kalender deiner Moschee."))
        faq.append(("Brauche ich die Standortfreigabe?", "Nein. Du kannst deine Stadt auch manuell wählen."))
    if a["kind"] == "fit":
        faq.append(("Ist die App für mich geeignet?", "Die Übungen ersetzen keine ärztliche Beratung. Bei Schmerzen, Verletzungen, Schwangerschaft oder Vorerkrankungen sprich bitte vorher mit einer Ärztin oder einem Arzt und brich eine Übung ab, wenn sie unangenehm wird."))
        faq.append(("Wo werden meine Trainingsdaten gespeichert?", "Nur lokal auf deinem iPhone."))
    if slug == "pilates-zuhause":
        faq[-1] = ("Wo werden meine Trainingsdaten gespeichert?", "Deine Trainingsdaten bleiben auf deinem iPhone oder iPad. Sichere wichtige Einträge vor dem Löschen der App.")
        faq.extend([
            ("Wie funktioniert die Gratiswoche?", "Wenn du für das Einführungsangebot berechtigt bist, kannst du beim Abschluss des Monats- oder Jahresabos sieben Tage kostenlos trainieren. Die Gratiswoche ist einmal pro Abo-Gruppe erhältlich. Den für dich geltenden Preis und die Laufzeit zeigt Apple vor der Bestätigung an."),
            ("Was passiert nach der Gratiswoche?", "Dein Abo verlängert sich automatisch zum gewählten Monats- oder Jahrespreis, bis du kündigst. Apple berechnet das Jahresabo für das ganze Jahr auf einmal."),
            ("Wie kündige ich?", "Öffne auf deinem Gerät die Einstellungen, tippe auf deinen Namen und dann auf „Abonnements“. Wähle Pilates zuhause und kündige dort. Wenn du keine Verlängerung möchtest, kündige mindestens 24 Stunden vor Ablauf der Testphase. Das Löschen der App beendet das Abo nicht."),
            ("Wie erhalte ich meinen Zugang zurück?", "Nutze denselben Apple Account wie beim Abschluss und tippe in der Tarifansicht auf „Käufe wiederherstellen“. Deine lokal gespeicherten Trainingsdaten lassen sich damit nicht wiederherstellen.")])
    if versioned:
        faq.append(("Wie lösche ich meine Daten?", "Das Löschen der App entfernt lokal gespeicherte Daten auf diesem Gerät. Es löscht keine Kaufbelege bei Apple oder Daten bei Werbediensten. Hinweise zu den jeweiligen Diensten stehen in der Datenschutzerklärung."))
    else:
        faq.append(("Wie lösche ich meine Daten?", "Alle App-Daten liegen auf deinem Gerät. Lösche die App, dann sind sie entfernt. Ein Konto, das gelöscht werden müsste, gibt es nicht."))
    faq.append(("Ich habe einen Fehler gefunden.", f"Schreib uns an {MAIL} mit Gerätemodell, iOS-Version, App-Version und einer kurzen Beschreibung. Ein Screenshot hilft, entferne darauf bitte persönliche Daten."))
    body = [f"<h1>{html.escape(n)} – Support</h1>", f'<p class="lead">{html.escape(a["desc"])}</p>',
            f'<div class="card"><b>Kontakt</b><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a><br>Wir antworten in der Regel innerhalb von 2–3 Werktagen.</div>',
            f'<p><a href="{slug}-datenschutz.html">Datenschutzerklärung von {html.escape(n)}</a> · <a href="nutzungsbedingungen.html">Nutzungsbedingungen</a></p>',
            "<h2>Häufige Fragen</h2>"]
    for q, ans in faq:
        body.append(f"<h3>{html.escape(q)}</h3><p>{html.escape(ans)}</p>")
    body.append(f'<h2 lang="en">Support in English</h2><p lang="en">Questions, bugs or purchase issues: write to <a href="mailto:{MAIL}">{MAIL}</a>. ' +
                ("Restore purchases in the in-game shop with the same Apple ID. Refunds are handled by Apple at reportaproblem.apple.com. " if a["iap"] else "") +
                ("Eligible subscribers can try one week free across both plans. Apple renews your plan monthly or yearly unless cancelled. To avoid a charge, cancel at least 24 hours before the trial ends in Settings under your name and Subscriptions. Removing the app does not cancel the plan. To restore access, use Restore purchases with the original Apple Account. " if slug == "pilates-zuhause" else "") +
                (ad_scope(slug, "en") + " Deleting the app removes progress stored on this device. " if versioned else
                 "All app data is stored on your device; deleting the app deletes it. ") +
                f'<a href="{slug}-datenschutz.html">Privacy policy</a>.</p>')
    page(f"{slug}.html", f"{n} – Support", "\n".join(body))

def index():
    items = "".join(f'<li><b>{html.escape(a["name"])}</b><span>{html.escape(a["desc"])}</span><br><a href="{a["slug"]}.html">Support</a> · <a href="{a["slug"]}-datenschutz.html">Datenschutz</a></li>' for a in APPS + OFFLINE_APPS)
    items = '<li><b>Grandma Rose</b><span>Gentle chair exercises for older adults.</span><br><a href="grandma-rose.html">Help</a> · <a href="grandma-rose-privacy.html">Privacy</a></li>' + items
    items = '<li><b>Miso Day</b><span>Dein Kalender mit einem kleinen Begleiter.</span><br><a href="miso-day/Support.html">Support</a> · <a href="miso-day/Privacy.html">Privacy</a></li>' + items
    body = f"""<h1>{BRAND}</h1><p class="lead">Spiele und Apps für iPhone von {OWNER} aus Wien.</p>
<h2 id="apps">Unsere Apps</h2><ul class="apps">{items}</ul>
<h2>Kontakt</h2><p>Fragen, Fehlerberichte oder Feedback: <a href="mailto:{MAIL}">{MAIL}</a></p>"""
    page("index.html", BRAND, body)

def impressum():
    body = f"""<h1>Impressum</h1><p class="stand">Angaben gemäß § 5 ECG und § 25 MedienG</p>
<div class="card"><b>{OWNER}</b><br>Geschäftsbezeichnung: {BRAND}<br>{ADDR}<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></div>
<table>
<tr><th>Unternehmensgegenstand</th><td>Entwicklung und Vertrieb von Apps und Spielen; Handelsgewerbe (ausgenommen reglementierte Handelsgewerbe)</td></tr>
<tr><th>GISA-Zahl</th><td>40057583</td></tr>
<tr><th>Gewerbebehörde</th><td>Magistratisches Bezirksamt für den 15. Bezirk, Wien</td></tr>
<tr><th>Kammer</th><td>Mitglied der Wirtschaftskammer Wien</td></tr>
<tr><th>Rechtsvorschriften</th><td>Gewerbeordnung, abrufbar unter ris.bka.gv.at</td></tr>
<tr><th>Umsatzsteuer</th><td>Kleinunternehmer gemäß § 6 Abs. 1 Z 27 UStG</td></tr>
<tr><th>Blattlinie</th><td>Information über die Apps von {BRAND} sowie Support und Datenschutz.</td></tr>
</table>
<h2>Online-Streitbeilegung</h2><p>Wir sind nicht verpflichtet und nicht bereit, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>"""
    page("impressum.html", f"Impressum – {BRAND}", body)

def agb():
    body = f"""<h1>Nutzungsbedingungen (AGB)</h1><p class="stand">Stand: {STAND} · gelten für alle Apps von {BRAND}: """ + ", ".join(html.escape(a["name"]) for a in APPS) + f"""</p>
<h2>1. Anbieter und Geltung</h2>
<p>Anbieter der Apps ist {OWNER} ({BRAND}), {ADDR}, E-Mail <a href="mailto:{MAIL}">{MAIL}</a>. Für den Download und die Nutzung gelten vorrangig die Bedingungen von Apple, insbesondere der Standard-Lizenzvertrag für Apps (<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Apple Standard EULA</a>). Diese Nutzungsbedingungen ergänzen ihn. Zwingende Verbraucherrechte bleiben unberührt.</p>
<h2>2. Lizenz</h2>
<p>Du erhältst ein einfaches, nicht übertragbares Recht, die App auf Apple-Geräten, die dir gehören oder die du kontrollierst, für private Zwecke zu nutzen. Es ist nicht erlaubt, die App zu verändern, zu dekompilieren, zu manipulieren oder Spielmechaniken durch Cheats oder Fremdsoftware zu umgehen.</p>
<h2>3. Kauf, In-App-Käufe und Preise</h2>
<p>Bezahl-Apps und In-App-Käufe kaufst du über den Apple App Store. Vertragspartner für die Zahlung ist Apple; es gelten Apples Zahlungs- und Erstattungsregeln. Preise werden dir vor dem Kauf im App Store angezeigt. In-App-Käufe sind digitale Inhalte (z. B. Spielwährung, Kollektionen oder Freischaltungen). Verbrauchbare Inhalte wie Spielwährung haben keinen Geldwert, können nicht in Geld umgetauscht oder übertragen werden und verfallen nicht durch Zeitablauf. Dauerhafte Freischaltungen kannst du über „Käufe wiederherstellen“ mit derselben Apple-ID erneut abrufen. Ein Abo wird nur angeboten, wenn Preis und Laufzeit vorher klar angezeigt werden; Abos verwaltest und kündigst du in den Einstellungen deiner Apple-ID.</p>
<h2>4. Widerrufsrecht bei digitalen Inhalten</h2>
<p>Bei digitalen Inhalten, die nicht auf einem körperlichen Datenträger geliefert werden, erlischt das Widerrufsrecht, wenn du ausdrücklich zugestimmt hast, dass die Lieferung vor Ablauf der Widerrufsfrist beginnt, und du bestätigt hast, dass du dadurch dein Widerrufsrecht verlierst. Diese Zustimmung erfolgt im Kaufvorgang von Apple. Erstattungen beantragst du bei Apple unter reportaproblem.apple.com.</p>
<h2>5. Werbung</h2>
<p>Manche Spiele enthalten freiwillige Belohnungs-Videos. Sie werden nur Erwachsenen und nur nach Einwilligung angezeigt. Ein Anspruch auf eine bestimmte Anzahl oder Verfügbarkeit von Belohnungen besteht nicht.</p>
<h2>6. Gesundheitshinweis (Fitness-Apps)</h2>
<p>Kraftstart und Pilates zuhause bieten allgemeine Trainingsinhalte und ersetzen keine ärztliche oder physiotherapeutische Beratung. Trainiere nur, wenn du gesund bist, und brich eine Übung bei Schmerzen ab. Bei Vorerkrankungen, Verletzungen oder Schwangerschaft sprich vor dem Training mit deiner Ärztin oder deinem Arzt.</p>
<h2>7. Religiöse Inhalte (Deen Daily)</h2>
<p>Gebetszeiten werden berechnet und können je nach Methode und Ort abweichen. Im Zweifel gelten die Zeiten deiner Moschee. Texte und Übersetzungen werden mit Quellenangabe bereitgestellt; Hinweise auf Fehler nehmen wir gern unter {MAIL} entgegen.</p>
<h2>8. Verfügbarkeit und Änderungen</h2>
<p>Wir entwickeln die Apps weiter und können Inhalte ändern, solange bereits bezahlte Funktionen nicht ohne Ausgleich wesentlich eingeschränkt werden. Online-Funktionen von Drittanbietern (z. B. Gebetszeiten-Dienst) können zeitweise nicht verfügbar sein.</p>
<h2>9. Haftung</h2>
<p>Wir haften unbeschränkt für Vorsatz und grobe Fahrlässigkeit sowie für Personenschäden. Im Übrigen ist die Haftung für leichte Fahrlässigkeit ausgeschlossen, soweit gesetzlich zulässig. Die Gewährleistungsrechte für Verbraucher bleiben unberührt.</p>
<h2>10. Recht und Gerichtsstand</h2>
<p>Es gilt österreichisches Recht unter Ausschluss der Verweisungsnormen und des UN-Kaufrechts. Wenn du Verbraucher bist, bleiben die zwingenden Schutzvorschriften des Staates, in dem du lebst, anwendbar.</p>
<h2 lang="en">Summary in English</h2><p lang="en">These terms supplement Apple's Standard EULA. Purchases are processed by Apple; consumable in-game currency has no cash value. Rewarded ads are optional, 18+ only and consent-based. Fitness content is not medical advice. Austrian law applies without limiting mandatory consumer protection in your country. Contact: {MAIL}.</p>"""
    page("nutzungsbedingungen.html", f"Nutzungsbedingungen – {BRAND}", body)

def grandma():
    """Grandma Rose / Oma Rosi: zweisprachig, Englisch zuerst"""
    n = "Grandma Rose"
    kontakt = f'<div class="card"><b>{OWNER}</b> ({BRAND})<br>{ADDR}<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></div>'
    p = f"""<div lang="en"><h1>Privacy Policy: {n}</h1><p class="stand">Last updated December 27, 2026 · <a href="#de">Deutsch</a></p>
<p class="lead">You do not need an app account. {ad_scope("grandma-rose", "en")}</p>
<h2>1. Who is responsible</h2>{kontakt}
<h2>2. Data on your device</h2><p>Your answers to the questions at the start (for example your age group and what to go easy on), your workouts, your stand-up counter and your settings are stored only on your device. We have no server and cannot see this data. If you delete the app, this data is removed. If you have a device backup, it may contain this data.</p>
<h2>3. Voice</h2><p>Instructions are read aloud with the voices built into your device. The app makes no recordings and does not use the microphone or camera.</p>
<h2>4. Purchases</h2><p>Subscriptions and one-time purchases are handled by Apple. The app checks the purchase records signed by Apple with StoreKit on your device to unlock the exercises. We do not receive your payment details. In App Store Connect, Apple shows us sales reports without your name. See <a href="https://www.apple.com/legal/privacy/">Apple's privacy policy</a>.</p>
<h2>5. Sharing with your family</h2><p>When you tap "Tell my family", your device's share menu opens. Only you decide whether and to whom the text is sent.</p>
<h2>6. Email and website</h2><p>If you write to us, we use your message only to answer it. This website is hosted by GitHub Pages (GitHub, Inc., USA), which processes technical data such as your IP address to deliver the page. We set no cookies here.</p>
<h2>7. Your rights</h2><p>You can ask us for access, correction or deletion of personal data we hold, such as emails. If you live in the EU, you can also complain to a data protection authority, in Austria: <a href="https://www.dsb.gv.at/">dsb.gv.at</a>.</p>
<h2>8. Children</h2><p>The app is made for adults and does not knowingly collect data from children.</p>{ad_details("grandma-rose", "en")}</div>
<hr><div id="de"><h1>Datenschutzerklärung: Fit im Sitzen: Oma Rosi</h1><p class="stand">Stand {AD_NOTICE_DATE}</p>
<p class="lead">Sie benötigen kein App-Konto. {ad_scope("grandma-rose")}</p>
<h2>1. Verantwortlicher</h2>{kontakt}
<h2>2. Daten auf Ihrem Gerät</h2><p>Ihre Antworten auf die Fragen zu Beginn (zum Beispiel Altersgruppe und was geschont werden soll), Ihre Übungstage, Ihr Aufsteh-Zähler und Ihre Einstellungen werden nur auf Ihrem Gerät gespeichert. Wir haben keinen Server und können diese Daten nicht sehen. Wenn Sie die App löschen, werden sie entfernt. Eine Sicherung Ihres Geräts kann sie enthalten.</p>
<h2>3. Sprachansage</h2><p>Die Anleitung wird mit den Stimmen Ihres Geräts vorgelesen. Die App nimmt nichts auf und nutzt weder Mikrofon noch Kamera.</p>
<h2>4. Käufe</h2><p>Abos und Einmalkäufe wickelt Apple ab. Die App prüft die von Apple signierten Kaufnachweise mit StoreKit auf Ihrem Gerät, um die Übungen freizuschalten. Wir erhalten keine Zahlungsdaten. Apple zeigt uns Verkaufsberichte ohne Ihren Namen. Siehe <a href="https://www.apple.com/legal/privacy/">Datenschutz bei Apple</a>.</p>
<h2>5. Teilen mit der Familie</h2><p>Wenn Sie auf „Meiner Familie erzählen“ tippen, öffnet sich das Teilen-Menü Ihres Geräts. Nur Sie entscheiden, ob und an wen der Text geht.</p>
{ad_details("grandma-rose")}{RECHTE}</div>"""
    page("grandma-rose-privacy.html", f"Privacy Policy – {n}", p)
    q = f"""<div lang="en"><h1>{n}: Help</h1><p class="lead">Gentle chair exercises, a few minutes a day.</p>
<div class="card"><b>Contact</b><br>Email: <a href="mailto:{MAIL}">{MAIL}</a></div><p><a href="grandma-rose-privacy.html">Privacy policy</a> · <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Terms of Use (EULA)</a> · <a href="#de">Deutsch</a></p>
<h3>When can ads appear?</h3><p>{ad_scope("grandma-rose", "en")} <a href="grandma-rose-privacy.html#ads-en">Privacy choices and reporting an ad</a></p>
<h3>How do the 7 free days work?</h3><p>All exercises are open for 7 days after you start. No subscription begins and nothing is charged. After that you choose a yearly plan, a monthly plan or a one-time purchase. Without a purchase, the exercises are locked.</p>
<h3>How do I cancel?</h3><p>On your iPhone, open Settings, tap your name, then Subscriptions, then {n}. Cancel at least 24 hours before the renewal date. Deleting the app does not cancel a subscription.</p>
<h3>I have a new iPhone. How do I get my access back?</h3><p>Install the app with the same Apple Account, open the purchase page and tap "Restore purchases". Your workout history is stored on the device and may not move with you.</p>
<h3>How do I get a refund?</h3><p>Apple handles refunds: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h3>Is the app right for me?</h3><p>The app is not a medical product and does not replace medical advice. Talk to your doctor before you begin, especially after surgery or if you have a health condition. Stop right away if you feel dizzy, have pain or trouble breathing.</p></div>
<hr><div id="de"><h1>Fit im Sitzen: Oma Rosi – Hilfe</h1>
<h3>Wann kann Werbung erscheinen?</h3><p>{ad_scope("grandma-rose")} <a href="grandma-rose-privacy.html#werbung">Datenschutzoptionen und Anzeigen melden</a></p>
<h3>Wie funktionieren die 7 Gratis-Tage?</h3><p>Nach dem Start sind 7 Tage lang alle Übungen offen. Es beginnt kein Abo und es wird nichts abgebucht. Danach wählen Sie Jahresabo, Monatsabo oder Einmalkauf. Ohne Kauf sind die Übungen gesperrt.</p>
<h3>Wie kündige ich?</h3><p>Öffnen Sie auf dem iPhone die Einstellungen, tippen Sie auf Ihren Namen, dann auf „Abonnements“ und auf die App. Kündigen Sie mindestens 24 Stunden vor der Verlängerung. Das Löschen der App beendet das Abo nicht.</p>
<h3>Ich habe ein neues iPhone.</h3><p>Laden Sie die App mit demselben Apple Account und tippen Sie auf der Kaufseite auf „Käufe wiederherstellen“.</p>
<h3>Wie bekomme ich mein Geld zurück?</h3><p>Erstattungen wickelt Apple ab: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h3>Ist die App für mich geeignet?</h3><p>Die App ist kein Medizinprodukt und ersetzt keinen ärztlichen Rat. Sprechen Sie vor Beginn mit Ihrer Ärztin oder Ihrem Arzt, besonders nach Operationen oder bei Erkrankungen. Hören Sie bei Schwindel, Schmerzen oder Atemnot sofort auf.</p></div>"""
    page("grandma-rose.html", f"{n} – Help", q)


def miso_day():
    folder = os.path.join(OUT, "miso-day")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "Privacy.html"), "w", encoding="utf-8") as file:
        file.write("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Miso Day · Privacy policy</title>
<style>body{margin:0 auto;padding:clamp(20px,6vw,72px);max-width:40rem;font:1.04rem/1.65 system-ui;color:#243b34;background:#fffcf3}h1,h2{font-family:Georgia,serif;line-height:1.1}h1{font-size:clamp(2.4rem,9vw,4.2rem);margin:.35em 0}h2{font-size:1.6rem;margin:1.6em 0 .4em}p{margin:.65em 0}a{color:#1c5646;overflow-wrap:anywhere}header{border-bottom:1px solid #d5d9c9;padding-bottom:22px}small{color:#555c4a}</style></head>
<body><header><strong>Miso Day for iPhone</strong><h1>Privacy policy</h1><small>Darwish Games · December 27, 2026</small></header>
<main><h2>Your plans</h2><p>Miso Day is an iPhone planner by Darwish Games. You can use it without an account. Plans saved to Miso Day stay on your device and are available to its widgets. You can edit or delete them in the app. Your iPhone backup settings may include local app data. We do not run a server for your schedule, collect analytics in the app, sell your information or track you for advertising.</p>
<h2>Calendar access</h2><p>Tapping Connect calendars requests Full Access from iOS so Miso can read your appointments and calculate free time. The first connection includes all calendars currently available on this iPhone, including any synced Google calendars. Tap the calendar count to hide sources or add newly configured ones. iOS handles the accounts. Miso never asks for calendar passwords.</p>
<h2>Saving and disconnecting</h2><p>New plans default to Miso Day. Choosing a writable calendar and saving a plan, or saving an edit to a supported calendar event, writes to that calendar. Its provider may sync the change and share it with other calendar members. Miso stores your selection, preparation and travel times and completion status on your device. Disconnect calendars clears these calendar preferences and the widget copy without deleting source events. You can also revoke access in iPhone Settings. Reopen Miso so it detects the change.</p>
<h2>Widgets and reminders</h2><p>Upcoming event titles and times can appear on your Home or Lock Screen and in notification previews. Miso shares a local copy of upcoming busy events with its calendar widget, covering the next three days and the first event after that. The widget stops relying on that copy after 48 hours. A refresh replaces the copy. Disconnecting removes it. iOS decides when widgets redraw. Open Miso after changes and at least every two days to refresh connected calendar alerts. Remove widgets and turn off alerts to limit visibility.</p>
<h2>Chat and voice</h2><p>Calendar questions use calculations on this device. On supported devices, conversational replies use Apple’s on-device model. Chat turns stay in memory until cleared or the app process ends. Calendar results are excluded from model history. Dictation uses the microphone and on-device speech recognition only if you enable them. Miso does not save audio recordings. Spoken replies may be audible to others.</p>
<h2>Wallpapers</h2><p>If you choose a photo, Miso stores a resized copy. You can separately allow a smaller copy for the Miso Solo widget. Switching to Valley or Miso only removes both app copies. Photos you export or share remain where you send them. If Premium ends, your photo stays stored locally but is hidden after access refreshes. Choose Miso only or Valley in Companion & wallpaper to remove it.</p>
<h2>Premium purchases</h2><p>Apple processes payments and manages trials, renewals and cancellations. The app uses Apple’s StoreKit on your iPhone to check whether Premium is active. The app shares only the access deadline and artwork choice with its widgets for this purpose. It does not send calendar data to a billing server or receive your card details. Miso removes this local access record on the next app refresh after expiry. Apple retains purchase records under its own privacy policy.</p>
<h2>Contact and deletion</h2><p>Deleting Miso Day removes its local app data from this iPhone. Separately saved calendar events, backups and exported images follow the rules of their respective services. If you email Darwish Games for support, we use the address and information you send to handle the request and keep it only as needed for support and legal obligations. Contact us to request access, correction or deletion of support correspondence. Please leave private event details out of your email.</p>
<p><a href="mailto:darwishgamingsupport@gmail.com">darwishgamingsupport@gmail.com</a></p><p><a href="Support.html">Support</a> · <a href="https://darwish-games.github.io/impressum.html">Publisher</a> · <a href="https://www.apple.com/legal/privacy/">Apple privacy</a></p></main></body></html>
""")
    with open(os.path.join(folder, "Support.html"), "w", encoding="utf-8") as file:
        file.write("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Miso Day · Support</title>
<style>body{margin:0 auto;padding:clamp(20px,6vw,72px);max-width:40rem;font:1.04rem/1.65 system-ui;color:#243b34;background:#fffcf3}h1,h2{font-family:Georgia,serif;line-height:1.1}h1{font-size:clamp(2.4rem,9vw,4.2rem);margin:.35em 0}h2{font-size:1.6rem;margin:1.6em 0 .4em}p{margin:.65em 0}a{color:#1c5646;overflow-wrap:anywhere}header{border-bottom:1px solid #d5d9c9;padding-bottom:22px}small{color:#555c4a}</style></head>
<body>
<header><strong>Miso Day for iPhone</strong><h1>How can we help?</h1><p>Get in touch with Darwish Games at <a href="mailto:darwishgamingsupport@gmail.com">darwishgamingsupport@gmail.com</a>. Include your iPhone model, iOS version and what happened. Please leave out private appointment details and passwords.</p></header>
<main>
<h2>How do I see my appointments?</h2>
<p>Tap Calendar next to the chat field, then Connect calendars. Choose Full Access in the iPhone prompt. Your existing iPhone calendars appear automatically. Tap the calendar count to hide a calendar or show a newly added one.</p>
<h2>Where is my Google calendar?</h2>
<p>First check whether the events appear in Apple Calendar. If they’re missing, follow <a href="https://support.google.com/calendar/answer/99358?co=GENIE.Platform%3DiOS&amp;hl=en">Google’s iPhone setup instructions</a>. Return to Miso Day, tap the calendar count, refresh and select the new calendar.</p>
<h2>Can I keep a plan just in Miso Day?</h2>
<p>Yes. Leave Save to set to Miso Day. Choosing a writable shared calendar instead may make your plan visible to other people on that calendar.</p>
<h2>Why does Miso say I should get ready early?</h2>
<p>A 3 PM appointment with 20 minutes of travel and 10 minutes to get ready takes up time from 2:30 PM. Tap the plan to change those estimates. They stay in Miso.</p>
<h2>Why do I need to reopen Miso?</h2>
<p>Open Miso after changing events in another app and at least once every two days. The calendar widget and reminders use connected calendars for up to 48 hours after a refresh. iOS controls when widgets redraw.</p>
<h2>How do I disconnect?</h2>
<p>Tap the calendar count and choose Disconnect calendars. Source events stay in their calendars. To remove system access, change the Calendars permission for Miso Day in iPhone Settings.</p>
<h2>What is included for free?</h2>
<p>You can plan your day, connect iPhone calendars, check free time and use basic alerts and widgets for free. Miso Premium adds Day Planner, an extra heads-up, more animal companions and accessories, and photo wallpapers.</p>
<h2>How do I restore or cancel Premium?</h2>
<p>Open Settings in Miso Day, choose Miso Premium and tap Restore purchases using the Apple Account used to subscribe. To change or cancel your plan, choose Manage subscription or <a href="https://apps.apple.com/account/subscriptions">review your Apple subscriptions</a>. Removing the app does not cancel a subscription.</p>
<p>The App Store shows the price and billing period before you confirm. Monthly and annual options renew automatically until canceled. When offered, the seven-day trial is available once per eligible Apple Account in the Miso Premium subscription group. Cancel at least 24 hours before the trial or current period ends to avoid the next charge. After Premium ends, your saved plans remain available.</p>
<p><a href="Privacy.html">Privacy policy</a> · <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Terms of use</a> · <a href="https://darwish-games.github.io/impressum.html">Publisher</a></p></main></body></html>
""")

if __name__ == "__main__":
    for a in APPS + OFFLINE_APPS:
        privacy(a); support(a)
    index(); impressum(); agb(); grandma()
    miso_day()
    from portal import build
    build(OUT)
    from shutil import copyfile
    for document in ("hold-my-no-privacy.html", "hold-my-no-support.html"):
        copyfile(os.path.join(os.path.dirname(OUT), document), os.path.join(OUT, document))
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print("\n".join(sorted(os.listdir(OUT))))