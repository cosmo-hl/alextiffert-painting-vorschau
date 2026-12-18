# Alex Tiffert · Malerei (Vorschau)

Statischer Entwurf für den Webauftritt der Malerei von Alex Tiffert, auf Deutsch.
Nicht für Suchmaschinen: `robots.txt` und `noindex` sperren die Indexierung.

## Aufbau

Eine einzige Seite (`index.html`) mit Ansichten, die über die Adresse gewählt werden:

- `#serien` Start: sieben Serien als Liste, daneben das Bild der gewählten Serie
- `#feld`, `#schwarz`, `#schicht`, `#tusche`, `#streifen`, `#spachtel`, `#guss`: je eine Serie, ein Bild pro Bildschirm (Pfeiltasten blättern)
- `#feld-03` öffnet eine einzelne Arbeit
- `#kontaktbogen` alle 39 Arbeiten auf dunklem Grund, jede Serie eine Zeile
- `#ueber` Porträt und Biografie (Text von alextiffert.com, Stand 18.12.2026)
- `#kontakt`, `#logo`

## Dateien

- `style.css`, `app.js`: Gestaltung und Ansichtswechsel, ohne Fremdbibliotheken
- `bilder/`: je Arbeit zwei Größen (600 und 1600 Pixel lange Seite), dazu Porträt, Atelier und Glaskugel
- `logo/`: Zeichen „Sucher und Fleck“ als SVG, hell und dunkel, für Malerei, Painting, Fotografie und Photography; `variante-b.svg` und `variante-c.svg` sind Alternativen
- `fonts/`: Inter und Cormorant Garamond (SIL Open Font License), vom eigenen Server
- `_quelle/site_build.py` erzeugt `index.html` und die Bilder, `_quelle/logo_build.py` die Logos, `_quelle/quelle.json` nennt zu jedem Bild die Ursprungsdatei

## Stand

- Serien, Serientexte und Technikangaben sind Vorschläge zur Abstimmung.
- Titel, Jahr, Technik und Format der einzelnen Arbeiten fehlen noch. Die Bilder tragen Serie und Nummer.
- Sechs Bilder sind kleiner als 1200 Pixel und sollten neu fotografiert werden: Feld 02, Schwarz 01, Schwarz 02, Tusche 01, Tusche 04, Guss 04.

Alle Rechte an den Bildern und Texten liegen bei Alex Tiffert. Keine Cookies, kein Tracking, keine fremden Dateien.
