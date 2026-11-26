# Dyal Webshop – Design

Datum: 26.11.2026 · Abgabe Programmieraufgabe VU Daten- und Informatikrecht (TU Wien): **06.12.2026, 23:59**, keine verspäteten Abgaben.

## 1. Zweck und Hintergrund

Gebaut wird ein **nicht-funktionaler Mock-Webshop** für ein fiktives Start-up. Bewertet werden rechtliche Aspekte: Barrierefreiheit, Urheberrecht, Marke, Lizenz, Datenschutz und Impressum. Grundlage sind die Angabe (`doc/angabe.txt`) und das interne Bewertungsschema (`doc/IMG_0757–0760.jpg`, 18 der 20 Punkte sind sichtbar). Ein Backend ist nicht nötig, alle Prozesse dürfen gemockt sein. Abgegeben wird ein Link, der bis Semesterende erreichbar sein muss.

**Bewertungskritisch:** Das Schema ist eine reine Checkliste. Gezählt wird, ob etwas *vorhanden und vollständig* ist. Den größten Einzelposten bringt der **AIM-Score auf wave.webaim.org mit ≥ 9,0 (4 P.)**. Jede Lücke kostet den vollen Teilpunkt, z. B. ein Medium ohne Quelle oder ein Cookie ohne Speicherdauer.

**KI- und Plagiatsregel der LVA:** Bei Verdacht auf eine KI-erstellte Abgabe folgt ein Abgabegespräch, bei Bestätigung gibt es ein negatives Zeugnis. Deshalb gilt (Entscheidung des Studenten):
- **Arbeitsteilung:** Der Builder baut HTML, CSS und JS und legt für jede Rechts- und Inhaltsseite ein **Gerüst** an: Überschriften, Pflichtpunkte als sichtbare Checkliste in HTML-Kommentaren und Platzhalter. **Alle Fließtexte schreibt der Student selbst**, also Rechtstexte, Werbetexte und About us. Danach prüft der Builder sie gegen das Bewertungsschema und gibt Feedback, schreibt sie aber nicht um.
- Reine Datentabellen, die direkt aus diesem Dokument folgen, darf der Builder befüllen (Tarifvergleich, Cookie-Tabelle, Medien/Credits, Nizza-Klassen). Der Student prüft sie.
- Committet wird in kleinen Schritten, damit die Git-Historie als Eigenständigkeitsnachweis dient.

## 2. Produkt und Unternehmen (Aufgabe 0)

- **Produkt „Dyal“:** App für sportliche Typ-1-Diabetiker. Sie zeigt leckere, auch kohlenhydratreiche Gerichte und plant passende Sporteinheiten dazu. Insulin trägt der Nutzer **selbst** nach seinem ärztlichen Schema ein.
- **Die App berechnet keine Insulindosen.** Sie ist bewusst *kein* Medizinprodukt im Sinne der MDR 2017/745 und kein Hochrisiko-KI-System nach Art. 6 AI Act. Diese Entscheidung prägt Lizenz und Haftung und muss überall konsistent bleiben.
- **Unternehmen:** *Dyal GmbH*, eine fiktive Ein-Personen-GmbH mit Sitz in Wien. Geschäftsführer ist der Student, er ist der einzige Mitarbeiter. Firmenbuchnummer, Handelsgericht Wien und UID-Nummer werden im korrekten Format erfunden. Mitglied der WKO Wien.
- **Kleinstunternehmen** (unter 10 Mitarbeitern, unter 2 Mio. € Umsatz): Nach § 6 BaFG wäre Dyal von der Barrierefreiheitspflicht ausgenommen. Die Barrierefreiheitserklärung hält fest, dass die Barrierefreiheit **freiwillig** umgesetzt wird.
- **Datenschutzbeauftragter:** verpflichtend nach Art. 37 Abs. 1 lit. c DSGVO, weil das Kerngeschäft die umfangreiche Verarbeitung von Gesundheitsdaten ist. Er ist **extern**, denn der Geschäftsführer darf wegen des Interessenkonflikts nach Art. 38 Abs. 6 nicht selbst DSB sein. Die Datenschutzberatung ist fiktiv, und ihr Name wird so gewählt, dass keine reale Firma so heißt.

### Geschäftsmodell: Freemium + Abo

| | Dyal Free | Dyal Premium |
|---|---|---|
| Preis | 0 € | 6,99 €/Monat oder 49,99 €/Jahr, 14 Tage gratis testen |
| Rezepte | 30 Basisrezepte mit Kohlenhydrat-Angaben (BE/KE) | 300+ Rezepte, wöchentlich neue |
| Logbuch | Mahlzeiten, Insulin und Blutzucker manuell, 30 Tage Verlauf | unbegrenzter Verlauf |
| Sportplaner | – | ja |
| Meal & Move Planner (Wochenplan aus Gericht, Sport und eigenem Insulinschema) | – | ja |
| Arzt-Export als PDF/CSV | – | ja |
| Geräte | 1 | bis zu 3, ein Account |

## 3. Ziele, Nicht-Ziele, Anti-Ziele

**Ziele**
- Alle 19 Kriterien des Bewertungsschemas erfüllen, dazu alle Punkte der Angabe, auch die im Schema nicht sichtbaren (Inhalt der Lizenzseite, WCAG 2.2 AA, Design).
- AIM-Score ≥ 9,0 auf WAVE. Keine WAVE-Errors und keine Kontrastfehler. axe DevTools ohne kritische Befunde.
- Einheitliches, ansprechendes Design im dunklen Markenlook.

**Nicht-Ziele**
- Kein echtes Backend, keine echte Zahlung, kein echter Login.
- Keine echte App, und kein Tracking- oder Analyse-Skript wird tatsächlich geladen.

**Anti-Ziele** (das Projekt gilt als gescheitert, selbst wenn alles „funktioniert“)
- Ein Medium ohne lückenlose Quellen- und Lizenzangabe.
- Rechtstexte, die der Student im Gespräch nicht erklären kann.
- Die Seite wirkt wie ein echter Gesundheitsanbieter. Ein Demo-Hinweis ist Pflicht (siehe 6.3).
- Veröffentlichung der LVA-Unterlagen aus `doc/`. Darin liegen urheberrechtlich geschützte Folien und das *interne* Bewertungsschema, deshalb gehört `doc/` in `.gitignore`.

## 4. Ansätze

| Ansatz | Bewertung |
|---|---|
| **A) Reines HTML, CSS und Vanilla-JS, eine `.html`-Datei pro Seite** | **gewählt.** Kein Build-Schritt, keine Abhängigkeiten, volle Kontrolle über semantisches HTML, im Abgabegespräch vollständig erklärbar. Einziger Nachteil: Header und Footer stehen auf rund 10 Seiten doppelt, das ist vertretbar. |
| B) Static-Site-Generator (Eleventy) | verworfen. Templates vermeiden die Duplikate, bringen aber Node, Konfiguration und Template-Syntax mit. Bei 10 Seiten ist der Mehrwert zu gering. |
| C) React/Vite als Single-Page-App | verworfen. Überdimensioniert, und Fokus-Management sowie Seitentitel beim Routing sind typische Barrierefreiheitsfallen. |

Der Student hat A gewählt.

**Hosting:** GitHub Pages unter der Standard-Adresse `https://<github-user>.github.io/<repo>/`, ohne eigene Domain (Entscheidung des Studenten). Es braucht keine DNS-Einrichtung, und es gibt kein Risiko, dass eine Domain abläuft. Eine eigene Domain wäre später per CNAME nachrüstbar. **Das Repo ist öffentlich.** Den GitHub-Usernamen liefert der Student. Annahme: Ein Account ist vorhanden.

## 5. Seitenstruktur

Jede Seite hat denselben Header (Logo und Hauptnavigation) und denselben Footer. Der Footer enthält **auf jeder Seite, also auch auf der Startseite**, die Links zu **Impressum, Datenschutz, Barrierefreiheit**, Lizenz, Medien & Credits, Kontakt und Cookie-Einstellungen.

| Datei | Inhalt | Kriterien |
|---|---|---|
| `index.html` | Hero mit Logo, Claim und CTA, Feature-Überblick, Essensfotos als „Gerichte, die du mit Dyal planen kannst“, Tarif-Teaser | 2, 11, 18 (Footer-Links) |
| `shop.html` | Tarifvergleich Free/Premium, „Jetzt testen“ bzw. „Kaufen“ öffnet den Mock-Checkout | – |
| `checkout.html` | Mock-Formular: Name, E-Mail, Rechnungsadresse, Zahlungsart als Auswahl ohne echte Kartendaten. Pflicht-Checkboxen für Lizenzbedingungen, ausdrückliche Einwilligung in die Verarbeitung von Gesundheitsdaten (Art. 9) und den vorzeitigen Beginn der Leistung (FAGG). Nach dem Absenden erscheint eine Bestätigung: „Demo – es wurde nichts bezahlt.“ | – |
| `about.html` | Story, Vorstellung der drei Marken mit Bedeutung, Nizza-Klassen mit Überschriften, Hinweis auf die Markenrecherche, **Jingle-Player** | 7, 8, 9, 4 |
| `lizenz.html` | EULA: erworbene Nutzungsrechte, Rechte, die beim Unternehmen bleiben, Haftungsbeschränkung, Laufzeit, Kündigung und Rücktritt, „kein Medizinprodukt“ | 10 sowie die Inhalte laut Angabe |
| `datenschutz.html` | Datenschutzerklärung (siehe 6.2) | 11–16 |
| `cookies` | Teil der Datenschutzerklärung als Abschnitt mit Cookie-Tabelle, dazu ein Banner auf allen Seiten | 15 |
| `impressum.html` | Pflichtangaben nach § 5 ECG, § 14 UGB und § 24/25 MedienG | 18, 19 |
| `kontakt.html` | Kontaktdaten und ein barrierefreies Kontaktformular (gemockt) | 17 |
| `barrierefreiheit.html` | Barrierefreiheitserklärung (siehe 6.1) | 2, 3 |
| `credits.html` | Medien & Credits: Tabelle mit allen Medien, Urheber, Quelle, Lizenz bzw. Rechtsgrundlage und Datum | 5, 6 |

Optional kann `404.html` dazukommen, die Entscheidung liegt beim Builder.

## 6. Inhalte im Detail

### 6.1 Barrierefreiheit (5 P.)

- **Ziel WCAG 2.2 AA.** Dazu gehören:
  - semantische Landmarks (`header`, `nav`, `main`, `footer`), ein Skip-Link, ein `h1` pro Seite und eine lückenlose Überschriftenhierarchie
  - `lang="de"`, eindeutige `<title>`, `aria-current` in der Navigation
  - sichtbarer Fokus mit mindestens 3:1 Kontrast, Zielgrößen von mindestens 24×24 px (2.5.8), kein Inhalt nur über Farbe
  - Formulare mit `<label>`, `autocomplete`-Attributen, Fehlermeldungen als Text, die per `aria-describedby` verknüpft und fokussiert werden
  - Reflow bei 320 px Breite, Zoom auf 200 % ohne Verlust, `prefers-reduced-motion` respektieren
  - keine Autoplay-Medien
- **Farben (dunkles Theme):**
  - Hintergrund etwa `#040406` (aus dem Logo), Text Weiß bzw. hellgrau mit mindestens 4,5:1
  - Akzent **Dyal-Blau `#00A8FE`** mit etwa 7,8:1 auf dem Hintergrund
  - Auf hellem Grund darf das Blau **nicht** als Textfarbe verwendet werden, dort liegt es nur bei etwa 2,7:1.
- **Barrierefreiheitserklärung** mit allen fünf Pflichtpunkten aus dem Schema bzw. § 4 WZG:
  1. Erklärung zur Barrierefreiheit, inklusive Hinweis auf die freiwillige Umsetzung als Kleinstunternehmen
  2. Stand der Vereinbarkeit („vollständig“ oder „teilweise“, ehrlich mit Liste bekannter Einschränkungen, z. B. dass der Jingle als Audio keine Untertitel braucht, aber eine Textbeschreibung hat)
  3. Erstellung der Erklärung (Datum, Methode: Selbstbewertung mit WAVE, axe, Tastatur- und Screenreader-Test mit NVDA)
  4. Feedback und Kontakt (E-Mail und Link zum Kontaktformular, Reaktionsfrist)
  5. Durchsetzungsverfahren (für den privaten Sektor Beschwerde beim Sozialministeriumservice nach BaFG bzw. Schlichtung nach BGStG)
- **Laufend prüfen:** WAVE nach jeder fertigen Seite, nicht erst am Ende.

### 6.2 Datenschutz (4 P.)

Die Datenschutzerklärung enthält:
- **Verantwortlicher** (Dyal GmbH, Kontakt) und **externer DSB mit Kontaktdaten**
- **Datenkategorien, mindestens fünf:**
  - Stammdaten (Name)
  - Kontaktdaten (E-Mail)
  - Rechnungs- und Zahlungsdaten
  - Account- und Logindaten
  - Nutzungs- und Gerätedaten, IP-Adresse
  - **Gesundheitsdaten** (Blutzucker, Insulin, Mahlzeiten, Sport, Gewicht, als besondere Kategorie nach Art. 9)
  - Inhalte von Kontaktanfragen
- Für jeden **Prozess**: Zweck, Rechtsgrundlage, Speicherdauer und Empfänger
  - Kontaktformular (Art. 6 Abs. 1 lit. b bzw. f)
  - Kauf und Abo (lit. b, Aufbewahrung 7 Jahre nach § 132 BAO, lit. c)
  - App-Account und Logbuch (lit. b **plus Art. 9 Abs. 2 lit. a, ausdrückliche Einwilligung**, widerrufbar)
  - Hosting und Server-Logs (lit. f). Dieser Teil ist **wahrheitsgemäß:** Hoster ist GitHub Inc. (USA), der IP-Adressen in Server-Logs verarbeitet. Die Drittlandübermittlung läuft auf Grundlage des EU-US Data Privacy Framework (Art. 45 DSGVO) bzw. von Standardvertragsklauseln. Entscheidung des Builders: Was technisch real ist, wird real beschrieben, nur die Geschäftsprozesse sind fiktiv.
  - Webanalyse, gemockt, nur mit Einwilligung (lit. a, § 165 Abs. 3 TKG 2021)
  - Zahlungsdienstleister, fiktiv
- Betroffenenrechte (Art. 15–21), Widerruf, Beschwerderecht bei der österreichischen Datenschutzbehörde mit Adresse, keine automatisierte Entscheidung nach Art. 22, Datensicherheit, Drittlandübermittlung (GitHub, siehe Hosting)
- **Cookie-Tabelle**: Name, Anbieter, **Zweck**, **Speicherdauer**, Kategorie. Mindestens:
  - `dyal_consent` (notwendig, speichert die Cookie-Auswahl, 12 Monate)
  - `dyal_session` (notwendig, Sitzung und Warenkorb, Session)
  - gemockte Analyse-Cookies, z. B. `_dyal_an` (Statistik, 13 Monate), werden nur nach Einwilligung „gesetzt“
- **Cookie-Banner:** „Alle akzeptieren“ und „Nur notwendige“ sind gleichwertig und gleich prominent, dazu „Einstellungen“. Über den Footer-Link lässt sich die Auswahl jederzeit wieder öffnen.
  - Gespeichert wird die Auswahl tatsächlich, und zwar in `localStorage` oder einem echten notwendigen Cookie. Was davon, entscheidet der Builder, die Tabelle muss es aber korrekt beschreiben.
  - Der Banner ist tastaturbedienbar, fängt den Fokus nicht ein und verdeckt keinen fokussierten Inhalt (WCAG 2.4.11).

### 6.3 Impressum, Kontakt, Demo-Hinweis (2,5 P.)

- **Impressum:**
  - Medieninhaber und Firmenwortlaut, Rechtsform, Geschäftsführer
  - Anschrift in Wien, Telefon, E-Mail
  - Firmenbuchnummer und -gericht, UID
  - Unternehmensgegenstand, **Mitgliedschaft WKO Wien**, Gewerbeordnung, Aufsichtsbehörde (Magistratisches Bezirksamt), Blattlinie nach § 25 MedienG
  - Hinweis auf die Online-Streitbeilegung
- **Demo-Hinweis:** Auf jeder Seite steht ein dezenter, barrierefreier Hinweis „Fiktives Studienprojekt von [echter Name des Studenten] (TU Wien, VU Daten- und Informatikrecht), kein echtes Unternehmen, keine echten Käufe.“ Dazu kommt `<meta name="robots" content="noindex">`. Der Student setzt den Namen selbst ein.
  - Grund: Die Seite ist öffentlich und wirbt für ein Gesundheitsprodukt.
  - Das Impressum beschreibt die *fiktive* GmbH mit dem Studenten als fiktivem Geschäftsführer. Der Hinweis nennt den tatsächlichen Betreiber.

### 6.4 Marke (3 P.)

- **Wortmarke:** `DYAL`
- **Bildmarke:** die blaue Welle mit Speed-Linien **ohne** Schriftzug, als eigenes SVG nachgebaut. Bedeutung: stabiler Blutzucker in Bewegung.
- **Farbmarke:** Dyal-Blau `#00A8FE`, angegeben mit RGB 0/168/254 und dem nächstliegenden Pantone-Wert. Dazu der Hinweis, dass abstrakte Farbmarken in der Regel Verkehrsdurchsetzung brauchen (EuGH C-104/01 *Libertel*).
- Die Wortbildmarke, also das Logo als Ganzes, wird gezeigt, aber **nicht** als eigene Form gezählt.
- **Nizza-Klassen mit offiziellen Überschriften** (genaue Formulierungen über TMclass):
  - **9**: herunterladbare Software
  - **42**: SaaS, Bereitstellung von Software
  - **44**: Ernährungsberatung bzw. Gesundheitsinformation (der Builder prüft, ob das ohne Medizinprodukt-Anschein vertretbar ist)
- **Recherche-Nachweis:**
  - Websuche: „Dyal“ ist nur in den USA in Klasse 36 (Finanzen) aktiv, keine App im Gesundheitsbereich
  - „Glyde“ wurde wegen Kollisionen verworfen, das eignet sich gut für die About-Seite
- **Offen, macht der Student selbst:** TMview-Suche (Klassen 9, 42, 44; *Dyal*, *Dial*, *Dyall*) mit Screenshots sowie eine umgekehrte Bildersuche zum Logo. Entscheidung des Builders: Die Screenshots werden **nicht** auf der Seite eingebunden, denn sie wären zusätzliche Medien mit Credit-Pflicht. Die About-Seite fasst die Recherche als Text zusammen (Register, Datum, Klassen, Ergebnis), die Screenshots bleiben als Nachweis für das Abgabegespräch.

### 6.5 Lizenz

- **Erworbene Rechte:** einfaches, nicht-exklusives, nicht übertragbares und nicht sublizenzierbares Nutzungsrecht
  - personell: ein Account
  - technisch: Free 1 Gerät, Premium 3 Geräte
  - zeitlich: Abo-Laufzeit
  - örtlich: weltweit bzw. EU nach Wahl des Builders
  - Sicherungskopie und Beobachten bzw. Testen nach § 40d UrhG bleiben erlaubt
- **Beim Unternehmen bleiben:** alle Urheber-, Marken- und Datenbankrechte, Quellcode, Rezeptdatenbank, das Recht auf weitere Lizenzen
  - Verbote: Dekompilieren außer nach § 40e, Weitervermieten, Reverse Engineering der Rezeptdatenbank
- **Haftung:**
  - „kein Medizinprodukt, keine Dosisempfehlung, ersetzt keine ärztliche Beratung“
  - Haftung für leichte Fahrlässigkeit ausgeschlossen, außer bei Personenschäden und gegenüber Verbrauchern, soweit § 6 Abs. 1 Z 9 KSchG und das PHG das verbieten
  - keine Gewähr für eine bestimmte Blutzuckerwirkung
- **Abo:** automatische Verlängerung, Kündigung zum Periodenende, 14-tägiges Rücktrittsrecht nach FAGG und Hinweis zum vorzeitigen Erlöschen bei digitalen Inhalten, Preisänderungen nur mit Zustimmung

### 6.6 Medien und Urheberrecht (3 P.)

| Medium | Quelle und Recht |
|---|---|
| 6 Essensfotos (`assets/food/1–6.jpg`) | eigene Aufnahmen des Studenten (Lichtbilder nach § 73 UrhG). Bearbeitung: Bild 2 so zuschneiden, dass der STAEDTLER-Stift weg ist; Bild 3 so, dass die fremde Hand weg ist; Bilder 4–6 ohne die schwarzen Screenshot-Balken. Für das Web als WebP bzw. JPEG mit etwa 1200 px skalieren, Metadaten entfernen. Jedes Bild bekommt einen beschreibenden Alt-Text. |
| Logo (`assets/logo.png`) | KI-generiert mit ChatGPT (OpenAI) am 25.11.2026. Kein Urheberrecht mangels menschlicher Schöpfung (§ 10 UrhG). Rechte am Output wurden laut OpenAI Europe Terms of Use an den Nutzer übertragen. Das SVG der Bildmarke ist davon abgeleitet. |
| Jingle (`assets/sound/Video Project 9.m4a`, 0,87 s) | eigene Komposition und Einspielung des Studenten, erstellt mit Google Chrome Music Lab (Song Maker), geschnitten mit Clipchamp, 26.11.2026. Für das Web umbenennen, z. B. in `dyal-jingle.m4a`. Abspielen nur per Klick, mit Textbeschreibung daneben. |
| Webfont | eine Google Font unter der SIL Open Font License, **lokal eingebunden** statt über Google-Server (vermeidet die IP-Übermittlung an Google, vgl. LG München I 3 O 17493/20). Welche Schrift, entscheidet der Builder, sie soll aber zur geometrischen Kursivschrift des Logos passen. |
| Texte | eigene Texte des Studenten (siehe Arbeitsteilung in Abschnitt 1) |

Die Seite `credits.html` listet jedes Medium mit Titel, Urheber, Quelle, Lizenz bzw. Rechtsgrundlage, Datum und Bearbeitungen.

## 7. Technische Rahmenbedingungen

- Reines HTML5, eine zentrale CSS-Datei, wenig Vanilla-JS (Cookie-Banner, Jingle-Button, Mock-Checkout, Kontaktformular). Ohne JavaScript bleibt die Seite lesbar.
- Keine externen Requests, also keine CDNs, keine Google Fonts von fremden Servern und kein echtes Tracking. Das hält die Datenschutzerklärung wahr.
- Ordnerstruktur und Ort der Spezifikation im Repo legt der Builder fest. Bedingungen (öffentliches Repo, der ganze Verlauf ist sichtbar):
  - `doc/` und die **Original-Fotos werden nie committet** (`.gitignore`). Zuschneiden, Skalieren und Entfernen der Metadaten passieren vor dem ersten Commit, ins Repo kommen nur die Web-Versionen.
  - Die Design-Doku landet nicht auf der Live-Seite, z. B. per Deploy eines `site/`-Ordners mit GitHub Actions oder per `.gitignore`.
- Git: Commits nur mit Zustimmung des Studenten.

## 8. Dem Builder überlassen

- Genaue Ordnerstruktur und Deploy-Mechanismus für GitHub Pages
- Webfont-Auswahl, Layout im Detail, Bildformat
- Namen der fiktiven Firmendaten und des externen DSB (Prüfung, dass keine reale Firma so heißt)
- Ob ein Consent über `localStorage` oder ein Cookie gespeichert wird (die Tabelle muss es korrekt wiedergeben)
- Ob Nizza-Klasse 44 aufgenommen wird
- Optionale `404.html`

## 9. Verifikation vor Abgabe

1. WAVE auf **jeder** Seite: AIM ≥ 9,0, 0 Errors, 0 Contrast Errors.
2. axe DevTools ohne kritische oder schwere Befunde. Lighthouse Accessibility = 100.
3. Komplett per Tastatur durchklicken, Stichprobe mit dem Screenreader NVDA.
4. Alle 19 Kriterien des Bewertungsschemas als Checkliste abhaken, insbesondere die drei Links auf der Startseite.
5. Live-URL (`https://<github-user>.github.io/<repo>/`) aus einem privaten Fenster und auf dem Handy aufrufen.
