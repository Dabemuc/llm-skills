# llm-skills

Sammlung eigener [Claude Code Skills](https://code.claude.com/docs/en/skills). Jeder Unterordner mit einer `SKILL.md` ist ein eigenständiger Skill.

## Skills

- `obsidian-klausur-zusammenfassung/` – Erstellt/erweitert Klausurvorbereitungs-Zusammenfassungen in Obsidian (Struktur, Stil, Bildhandling).

## Skills lokal einbinden

Claude Code liest Skills live vom Dateisystem aus `~/.claude/skills/` (persönlich, für alle Projekte) bzw. `.claude/skills/` (projektbezogen). Damit dieses Repo dort verfügbar ist, ohne Dateien zu duplizieren, verlinkt `sync_skills.py` jeden Skill-Ordner per Symlink nach `~/.claude/skills/`. Danach ist jede Änderung/jeder `git pull` in diesem Repo sofort wirksam – kein erneutes Kopieren oder manuelles Re-Installieren nötig.

```bash
python sync_skills.py            # legt fehlende Symlinks an
python sync_skills.py --dry-run  # zeigt nur, was gemacht würde
python sync_skills.py --force    # ersetzt auch abweichende Symlinks
```

Erneut ausführen, sobald ein neuer Skill-Ordner zum Repo hinzugekommen ist – bestehende, korrekte Symlinks werden übersprungen. Echte Ordner/Dateien am Zielort werden nie überschrieben, nur erkannt und gemeldet.

Funktioniert unter Windows, macOS und Linux. Unter Windows braucht das Anlegen von Symlinks entweder Administratorrechte oder aktivierten Entwicklermodus (Einstellungen > Datenschutz und Sicherheit > Für Entwickler > Entwicklermodus).

## Neuen Skill hinzufügen

1. Neuen Ordner mit `SKILL.md` (YAML-Frontmatter mit `name` und `description`, danach Anweisungen) anlegen.
2. `python sync_skills.py` ausführen, damit der Symlink erstellt wird.
3. Committen und pushen.
