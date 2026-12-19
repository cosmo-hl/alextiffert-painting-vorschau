# Alex Tiffert · Malerei (Vorschau)

Statischer Entwurf für den Webauftritt der Malerei von Alex Tiffert, auf Deutsch.
Nicht für Suchmaschinen: `robots.txt` und `noindex` sperren die Indexierung.

## Aufbau

Eine einzige Seite (`index.html`) mit Ansichten, die über die Adresse gewählt werden:

- `#serien` Start: sechs Gruppen als Liste (Nacht, Glut, Farbe, Linie, Stille, Tusche), daneben das Bild der gewählten Gruppe
- `#nacht`, `#glut`, `#farbe`, `#linie`, `#stille`, `#tusche`: je eine Gruppe, ein Bild pro Bildschirm (Pfeiltasten blättern); `#tusche-03` öffnet eine einzelne Arbeit
- `#alle` Übersicht aller 23 Arbeiten auf dunklem Grund, jede Gruppe eine Zeile
- `#ueber`, `#kontakt`, `#logo`

Die Bezüge zur Fotografie und zur Serie Layers sind entfernt.

## Dateien

- `style.css`, `app.js`: Gestaltung und Ansichtswechsel, ohne Fremdbibliotheken
- `bilder/`: je Arbeit zwei Größen (600 und 1600 Pixel lange Seite), dazu Porträt, Atelier und Glaskugel
- `logo/`: Zeichen „Sucher und Fleck“ als SVG, hell und dunkel, für Malerei, Painting, Fotografie und Photography; `variante-b.svg` und `variante-c.svg` sind Alternativen
- `fonts/`: Inter und Cormorant Garamond (SIL Open Font License), vom eigenen Server
- `_quelle/site_build.py` erzeugt `index.html` und die Bilder, `_quelle/logo_build.py` die Logos, `_quelle/quelle.json` nennt zu jedem Bild die Ursprungsdatei

## Stand

Danach um drei Tusche-Ausschnitte auf 13 erweitert: Tusche 05, 06, 07 (IMG_5185, 5188, 5190).

Am 18.12.2026 abends um drei neu gelieferte Arbeiten auf zehn erweitert: Schicht 01 (Gelb), Schicht 02 (Orange und Gelb, Papierrand beschnitten), Feld 02 (Grau).

Am 18.12.2026 von 39 Arbeiten in sieben Serien auf sieben Arbeiten reduziert: Schwarz 04, Schwarz 05, Spachtel 02, Streifen 06, Feld 01, Tusche 04, Tusche 01. Schwarz 04 ohne Rahmen zugeschnitten und im Weißabgleich korrigiert, Tusche 01 und 04 ohne Bildschirmrand und mit neutralem Papierweiß, Streifen 06 oben beschnitten. `index.html` ist danach von Hand angepasst; `_quelle/site_build.py` erzeugt noch die alte Fassung mit 39 Arbeiten.

- Serien, Serientexte und Technikangaben sind Vorschläge zur Abstimmung.
- Titel, Jahr, Technik und Format der einzelnen Arbeiten fehlen noch. Die Bilder tragen Serie und Nummer.
- Neu fotografieren: Tusche 01 und Tusche 04 (unter 1200 Pixel), Streifen 06 (Spiegelungen von Bäumen im Lack), Schwarz 04 (nur 1280 Pixel, Licht vom Fenster).

Alle Rechte an den Bildern und Texten liegen bei Alex Tiffert. Keine Cookies, kein Tracking, keine fremden Dateien.
