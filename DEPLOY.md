# Diadem – Öffentliche Webseite auf GitHub Pages mit Passwort (4-stellig)

Übergabe für eine lokale Claude-Code-Sitzung. Antworten an den Nutzer: Deutsch, kurz und direkt.
Projektwissen steht in `CLAUDE.md` (gleicher Ordner) – zuerst lesen.

## Ziel
1. Diadem als **öffentliche Webseite** auf GitHub Pages: `https://<user>.github.io/diadem/`.
2. Vor dem Spiel eine **Passwortsperre mit einem 4-stelligen Code**.
3. Installierbar als **App** (iPad/iPhone: Safari → Teilen → „Zum Home-Bildschirm“; PC: Chrome/Edge → Installieren-Symbol in der Adressleiste).
4. **Automatische Updates**: Jede Änderung wird auf GitHub gepusht, die App zeigt dann „👑 Neue Version – Jetzt laden“.

## Dateien (alle in diesem Ordner, so hochladen)
| Datei | Zweck |
|---|---|
| `index.html` | Das komplette Spiel (eine Datei, Three.js eingebettet) |
| `manifest.webmanifest` | App-Name, Symbol, Vollbild, Querformat |
| `sw.js` | Service Worker: lädt immer zuerst die neueste Version, offline aus dem Speicher |
| `icons/icon-192.png`, `icons/icon-512.png`, `icons/apple-touch-icon.png` | App-Symbole (goldene Krone) |
| `version.json` | Aktuelle Versionsnummer für die Update-Prüfung |
| `CLAUDE.md`, `DEPLOY.md` | Doku (darf mit hochgeladen werden) |

Zusätzlich anlegen: eine leere Datei `.nojekyll` im Wurzelverzeichnis.

## Schritt 1 – Passwortsperre in `index.html` einbauen
**Eingebaut** (v10.4, `lockGate`). Anforderungen:
- Vollbild-Sperre im Diadem-Stil (Nachtblau, goldene Krone `<use href="#crown">`, Schriftzug „DIADEM“), darunter 4 Code-Punkte und ein **Ziffernblock** (gut fürs iPad), Tastatureingabe ebenfalls.
- Code **nicht im Klartext** im Quelltext ablegen, sondern den SHA-256-Hash vergleichen (`crypto.subtle.digest`):
  Hash steht in `lockGate` (Konstante `H`).
- Bei falschem Code: kurz schütteln, Punkte leeren.
- Nach Erfolg in `localStorage` merken (z. B. `diadem-ok` = Hash), damit die App nicht jedes Mal fragt.
- Die Sperre nur zeigen, wenn die Seite über `https:` läuft und **nicht** in einem iframe (also nicht im Claude-Artifact und nicht bei `file://`, damit die Tests weiter laufen).
- Das Intro/Menü erst nach dem Entsperren starten: In der Startzeile am Ende des Skripts steht
  `size();show();if(!MODE)wmShow();requestAnimationFrame(loop);`
  → `wmShow()` erst im Erfolgs-Callback der Sperre aufrufen.
- Ehrlich an den Nutzer: Das ist ein **Sichtschutz**, kein echter Schutz. Bei GitHub Pages ist der Quelltext öffentlich lesbar und ein 4-stelliger Code ist leicht zu erraten.

## Schritt 2 – GitHub-Repository
1. Der Nutzer braucht ein GitHub-Konto. Repository **`diadem`**, **Public** (GitHub Pages ist im kostenlosen Konto nur für öffentliche Repos verfügbar).
   Mit GitHub CLI: `gh repo create diadem --public`
2. Alle Dateien aus diesem Ordner in das Repo (Branch `main`, Wurzelverzeichnis) committen und pushen.
3. GitHub Pages einschalten: Repo → **Settings → Pages → Source: „Deploy from a branch“ → Branch `main`, Ordner `/ (root)`**.
   Oder per CLI: `gh api -X POST repos/<user>/diadem/pages -f "source[branch]=main" -f "source[path]=/"`
4. Nach ca. 1 Minute ist die Seite unter `https://<user>.github.io/diadem/` erreichbar.

## Schritt 3 – Prüfen
- Seite im Browser öffnen → Passwortsperre erscheint → Code → Logo-Intro → Globus → Menü.
- Browser-Konsole: keine Fehler; `navigator.serviceWorker.getRegistration()` liefert eine Registrierung.
- Chrome/Edge zeigt das Installieren-Symbol in der Adressleiste (Manifest gültig).
- Nach einmaligem Laden offline neu laden → Spiel startet trotzdem.

## Schritt 4 – Updates (automatisch)
Repo: `https://github.com/schillagjony-blip/diadem`, Seite: `https://schillagjony-blip.github.io/diadem/`.
Pages läuft über GitHub Actions (`.github/workflows/publish.yml`). Bei **jedem Push auf `main`** (auch Bearbeiten direkt auf github.com):
1. Die Automatik erhöht `APPV` in `index.html` um 0.1 und schreibt `version.json` (Text = erste Zeile der Commit-Nachricht) und committet das selbst.
2. Danach veröffentlicht sie die Seite neu (ca. 1 Minute).
3. Die installierte App prüft alle 4 Minuten und beim Zurückkehren und zeigt dann das Update-Banner.

**Also: `APPV`/`version.json` NICHT von Hand ändern.** Vor dem nächsten Push immer erst `git pull` (die Automatik hat einen Versions-Commit dazugelegt).
Die Commit-Nachricht kurz und verständlich auf Deutsch schreiben, sie erscheint im Banner (z. B. „Neue Einheit: Katapult“).
`[keine-version]` in der Commit-Nachricht = veröffentlichen ohne Versionssprung.

## Hinweise
- Spielinhalte zu Game of Thrones und Herr der Ringe gehören den Rechteinhabern. Für privates Spielen okay, die öffentliche Adresse nicht weit verbreiten.
- Auf dem iPad läuft die installierte App deutlich flüssiger als in der Claude-App, weil eingebettete Seiten dort oft auf 30 fps gedrosselt werden.
- Tests (Playwright/Chromium) laufen gegen `file:///…/index.html`, dort ist die Sperre aus.
