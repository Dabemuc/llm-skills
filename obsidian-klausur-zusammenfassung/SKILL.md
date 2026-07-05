---
name: obsidian-klausur-zusammenfassung
description: Erstellt oder erweitert Klausurvorbereitungs-Zusammenfassungen in einem Obsidian-Vault, ausgehend von verlinkten Klausurvorbereitungs-PDFs und Vorlesungsfolien. Nutze diesen Skill immer, wenn der Nutzer eine Zusammenfassung/Summary für eine Klausur, ein Fach, einen Kurs oder eine Vorlesung in Obsidian erstellen, ergänzen oder umstylen möchte – auch wenn er nur "Zusammenfassung", "Klausurvorbereitung", "Themenübersicht" oder den Namen eines Fachs erwähnt, ohne explizit nach Obsidian-Formatierung zu fragen. Gilt fachunabhängig (nicht nur für ein bestimmtes Modul).
---

# Obsidian Klausurvorbereitung – Zusammenfassungen erstellen

Dieser Skill kapselt Struktur, Stil und Bildhandling für Klausurvorbereitungs-Zusammenfassungen in Obsidian, wie sie in vorherigen Sessions gemeinsam mit dem Nutzer entwickelt wurden. Ziel ist immer: **maximale Information auf minimalem vertikalem Platz**, ohne Inhalte zu verlieren.

## Ausgangslage verstehen

Der Nutzer hat typischerweise eine Index-Notiz pro Fach (z.B. `Fach XY.md`), die alle Vorlesungs-PDFs sowie ein oder mehrere "Klausurvorbereitung"-PDFs verlinkt, plus eine separate `... Zusammenfassung.md`-Datei, die befüllt werden soll. Bevor du loslegst:

1. Finde die Index-Notiz und alle darüber verlinkten PDFs (Vorlesungsfolien + Klausurvorbereitung).
2. Lies die Klausurvorbereitungs-PDF(s) komplett – sie sind die Quelle für den Scope, nicht für die Inhalte selbst (dafür die Vorlesungsfolien).
3. **Schließe alles aus, was dort explizit als nicht klausurrelevant markiert ist** (z.B. Präfix "Nicht:" oder ähnliche Formulierungen). Das ist keine Nebensache, sondern der Kern der Aufgabe – lieber einmal zu genau nachlesen als ein irrelevantes Thema mit reinzunehmen.
4. Wenn eine Klausurvorbereitung in mehrere Teile gesplittet ist (z.B. nach Teilgebieten), prüfe die Ausschlüsse pro Teil einzeln – sie unterscheiden sich oft.

Wenn unklar ist, welche Datei die Zielzusammenfassung ist oder ob mehrere Klausurvorbereitungs-PDFs existieren, kurz nachfragen statt zu raten.

## Vorgehen in Phasen

Baue die Zusammenfassung nicht in einem Rutsch, sondern in dieser Reihenfolge auf – das hat sich bewährt, weil der Nutzer zwischendurch Feedback zu Struktur und Stil gibt, bevor viel Inhalt reingeschrieben ist:

1. **Themenübersicht** aus der/den Klausurvorbereitung(en): Stichpunktliste aller klausurrelevanten Themen, gruppiert nach den Teilen/Kapiteln, wie sie in der Klausurvorbereitung vorkommen.
2. **Inhaltsverzeichnis** ganz oben, mit verschachtelten Wikilinks auf die Kapitelüberschriften (siehe Format unten).
3. Erst danach, Kapitel für Kapitel (auf Wunsch des Nutzers), die **detaillierte inhaltliche Zusammenfassung** – jetzt aus den tatsächlichen Vorlesungsfolien, nicht nur aus der Themenliste der Klausurvorbereitung. Die Klausurvorbereitung sagt nur *was* relevant ist, nicht *wie es erklärt wird*.

Frag nicht bei jedem einzelnen Kapitel nach, ob du weitermachen sollst – aber halte inne, wenn der Nutzer offensichtlich erstmal nur einen Abschnitt sehen und bewerten will, bevor der Rest folgt (das war bisher das übliche Muster).

## Struktur & Überschriften-Level

Konsistente Heading-Level sind wichtiger als es zunächst scheint, weil das Inhaltsverzeichnis über `[[#Heading]]`-Links läuft und in Obsidian das Overview/Outline-Panel danach gliedert. Bewährtes Schema:

- `#` – Inhaltsverzeichnis (eigener Abschnitt ganz oben) und jeder große "Teil" (z.B. "Teil I: ...", "Teil II: ...")
- `##` – jedes Kapitel innerhalb eines Teils (das ist die Ebene, auf der die Klausurvorbereitung ihre Themen typischerweise gruppiert)
- `###` – Unterabschnitte *innerhalb* eines inhaltlich groß ausgearbeiteten Kapitels (z.B. einzelne Konzepte innerhalb von "Einleitung")

Falls der Nutzer die Level für ein Kapitel anpasst, zieh das konsequent für alle anderen Kapitel nach – nicht nur für das eine, das er explizit erwähnt hat. Ein verschobenes Level in einem Kapitel bedeutet praktisch immer, dass die Hierarchie insgesamt neu kalibriert wurde.

Das Inhaltsverzeichnis selbst ist eine eingerückte Liste mit Wikilinks, z.B.:

```
# Inhaltsverzeichnis

- [[#Teil I: ...]]
	- [[#Kapitel A]]
	- [[#Kapitel B]]
- [[#Teil II: ...]]
	- [[#Kapitel C]]
```

## Stil: Stichpunkte statt Fließtext

Die Standard-Erwartung ist **so wenig Fließtext wie möglich**. Zusammenfassungen sind zum schnellen Wiederholen vor der Klausur da, nicht zum Lesen wie ein Lehrbuch. Konkret:

- Stichpunkte statt Sätze/Absätze. Ein Stichpunkt = ein Fakt/Konzept, nicht mehrere verschachtelte Aussagen.
- Fettung (`**Begriff**`) für die Kernbegriffe eines Stichpunkts, damit man beim Überfliegen sofort die Struktur erkennt.
- Obsidian-Callouts, um Inhalte zu gruppieren und gleichzeitig einklappbar zu machen (spart Platz, bleibt aber vollständig):
  - `> [!abstract]- Lernziele` für die Lernziele eines Kapitels (meist am Anfang, eingeklappt per `-`)
  - `> [!note] Titel` für kompakte, thematisch zusammengehörige Fakten-Listen (nicht eingeklappt, wenn es kurz und zentral ist)
  - `> [!example]- Titel` für lange Aufzählungen (z.B. Anwendungsbeispiele), die man selten braucht und daher eingeklappt haben will
- Merksatz: Wenn ein Absatz mehr als 2-3 Zeilen Fließtext hätte, ist er fast immer besser als 2-4 Stichpunkte aufgehoben.

## Bilder

### Größe begrenzen

Einzelne Bilder immer mit Größenangabe einbetten, damit sie nicht die ganze Notiz sprengen: `![[bild.png|400]]` (Zahl = Breite in Pixel, 250–400 ist meist ein guter Bereich je nach Diagrammkomplexität).

### Bilder nebeneinander (vertikalen Platz sparen)

Wenn zwei (oder mehr) Bilder inhaltlich zusammengehören oder sich direkt vergleichen lassen (z.B. zwei Varianten eines Konzepts, ein Diagramm + ein Beispielfoto dazu), packe sie nebeneinander statt untereinander.

**Falls das Community-Plugin "Image Layouts" (`obsidian-image-layouts`) installiert und aktiviert ist**, nutze dessen Code-Block-Syntax mit dem **Masonry-Layout**, nicht die Buchstaben-Layouts (`image-layout-a` bis `image-layout-i`):

```image-layout-masonry-2
![[bild1.png]]
![[bild2.png]]
```

(für 3, 4, 5 oder 6 Bilder nebeneinander entsprechend `image-layout-masonry-3` bis `-6`)

Der Grund, warum es **Masonry und nicht die Buchstaben-Layouts** sein müssen: Die Buchstaben-Layouts (`a`–`i`) spannen ein Grid mit fester Zeilenhöhe auf und schneiden Bilder mit `object-fit: cover` zu, wenn deren Seitenverhältnis nicht zur Zelle passt – genau das will man hier nicht, weil Diagramme und Fotos beschnitten und dadurch unbrauchbar werden. Masonry-Layouts passen die Zeilenhöhe an den tatsächlichen Bildinhalt an und erhalten so das Seitenverhältnis.

Wichtig für die Syntax: Innerhalb des Code-Blocks **keine Größenangabe** an den Embed hängen (`![[bild.png|400]]` funktioniert hier nicht zuverlässig, da das Plugin den Dateipfad inklusive Suffix auflöst) – einfach `![[bild.png]]` ohne Pipe.

**Falls das Plugin nicht verfügbar ist**, funktioniert als Fallback auch der native Obsidian-Trick: zwei Embeds ohne Zeilenumbruch dazwischen auf dieselbe Zeile schreiben (z.B. `![[bild1.png|300]] ![[bild2.png|300]]`) – Embeds sind Inline-Elemente und rendern dadurch nebeneinander, allerdings ohne automatischen Größenausgleich zwischen den Bildern.

### Redundanz vermeiden

Wenn die Vorlesungsfolien mehrere Beispiele für dasselbe Konzept zeigen (z.B. zwei historische Beispiele für dasselbe Prinzip), reicht in der Zusammenfassung in der Regel **ein** repräsentatives Beispiel – nicht alle. Lieber ein Bild sinnvoll mit einem inhaltlich ergänzenden zweiten Bild kombinieren (z.B. historisches Beispiel + zugehöriges technisches Diagramm nebeneinander), statt zwei ähnliche Beispiele nebeneinanderzustellen. Im Zweifel: das Beispiel behalten, das am direktesten mit dem danebenstehenden Text/Diagramm zusammenhängt.

Das gilt genauso für die Kombination **Bild + Stichpunkte**: Wenn ein eingebundenes Bild (z.B. eine Tabelle oder ein beschriftetes Diagramm) eine Information bereits vollständig und lesbar zeigt, nicht dieselbe Information zusätzlich in eigenen Stichpunkten wiederholen – das Bild ersetzt dann die Stichpunkte, statt sie zu ergänzen. Stichpunkte neben einem Bild lohnen sich nur, wenn sie etwas hinzufügen, das im Bild nicht (oder nicht klausurtauglich knapp) steht, z.B. eine Eselsbrücke, eine Einordnung, oder ein Aspekt, den das Bild nicht abdeckt. Faustregel: Vor dem Schreiben von Stichpunkten zu einem Bild kurz prüfen, ob sie im Wesentlichen nur ablesen, was schon im Bild steht – falls ja, weglassen.

### Bilder aus PDFs extrahieren

Zwei Fälle, die unterschiedlich behandelt werden müssen:

1. **Einzelnes eingebettetes Rasterbild** auf der Folie → direkt extrahieren:
   ```bash
   pdfimages -png -f <seite> -l <seite> quelle.pdf output_praefix
   ```
2. **Zusammengesetzte Diagramme** (die Folie kombiniert mehrere Grafikelemente/Textlabels zu einem Diagramm, z.B. Achsen + mehrere kleine eingebettete Bilder + Beschriftungen) → `pdfimages` liefert dann nur einzelne Fragmente, nicht das komplette Diagramm. In diesem Fall stattdessen die **ganze Seite als Bild rendern** und den relevanten Bereich zuschneiden:
   ```bash
   pdftoppm -png -r 200 -f <seite> -l <seite> quelle.pdf seite
   python3 -c "
   from PIL import Image
   im = Image.open('seite-XX.png')
   w,h = im.size
   im.crop((x0,y0,x1,y1)).save('crop.png')
   "
   ```
   Danach den Crop per Read-Tool visuell prüfen (Titel/Fließtext-Reste am Rand abschneiden) und ggf. die Crop-Koordinaten nachjustieren, bevor das Bild final ins Vault kopiert wird.

**Seitenzahlen-Falle:** Die Fußzeilen-Seitenzahl auf einer Folie stimmt nicht immer mit dem physischen PDF-Seitenindex überein (z.B. wegen Titel- oder Inhaltsfolien ohne Nummerierung). Verlass dich nicht blind auf eine vermutete Seitenzahl – rendere die vermutete Seite und die 1-2 Seiten davor/danach und schau visuell nach, ob der gesuchte Inhalt wirklich dort ist, bevor du weiter extrahierst.

Extrahierte Bilder landen **eine Ebene unterhalb** des Attachment-Ordners der Quell-PDFs, in einem eigenen Unterordner (z.B. `.../Other Files/<Fach>/Bilder/`), nicht direkt neben den PDFs selbst und nicht direkt neben der Zusammenfassungs-Notiz. Der Unterordner heißt schlicht `Bilder`, sofern der Nutzer keinen anderen Namen vorgibt. Grund: So bleibt der PDF-Ordner aufgeräumt und die (potenziell vielen) extrahierten Zwischenbilder sind klar als generierte Artefakte von den Original-Quelldateien getrennt.

Innerhalb dieses Unterordners bekommt jedes Bild trotzdem einen Dateinamen-Präfix, der auf die Quellvorlesung hinweist (z.B. `einleitung_*.png`, `vertex_*.png`), damit man später nachvollziehen kann, woher ein Bild stammt.

Wichtig beim Verschieben in den Unterordner: Obsidian löst `![[bild.png]]`-Embeds normalerweise über den eindeutigen Dateinamen im gesamten Vault auf, nicht über den vollen Pfad – ein Umzug in den `Bilder`-Unterordner bricht bestehende Links daher in der Regel nicht, **solange der Dateiname im Vault einzigartig ist**. Bei Unsicherheit (z.B. wenn ein Name wie `diagramm.png` mehrfach im Vault vorkommen könnte) kurz mit einem Vault-weiten Suchbefehl prüfen, bevor man sich darauf verlässt.

## Formeln

Mathematische Formeln als Obsidian/LaTeX-Block (`$$...$$`), bei Bedarf mit einer kurzen vorangestellten Beschreibung, was die Formel tut, statt die Herleitung auszuschreiben – die Herleitung selbst ist fast nie klausurrelevant, wenn sie nicht explizit in der Klausurvorbereitung als relevant markiert ist.

## Wenn der Nutzer Rückmeldung zum Stil gibt

Feedback wie "zu viel Fließtext", "Bilder werden abgeschnitten" oder "Überschriften-Level passen nicht" betrifft in aller Regel **die ganze Notiz**, nicht nur die eine Stelle, die gerade angesprochen wurde. Wende die Korrektur konsequent auf alle vergleichbaren Stellen im Dokument an (z.B. alle `image-layout-a`-Blöcke, nicht nur den zuletzt besprochenen) – frag im Zweifel kurz nach, ob das so gemeint war, aber geh nicht davon aus, dass die Korrektur isoliert bleiben soll.

## Update-Hinweis

Dieser Skill wird iterativ erweitert, sobald dem Nutzer bei künftigen Zusammenfassungen weitere Stil- oder Struktur-Präferenzen auffallen. Bei einer Aktualisierung: bestehende Abschnitte bevorzugt ergänzen/präzisieren statt komplett neu zu schreiben, damit die Skill-Datei nicht aufgebläht wird und die Begründungen ("warum") erhalten bleiben.
