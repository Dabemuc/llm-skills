#!/usr/bin/env python3
"""
sync_skills.py

Verlinkt jeden Skill-Ordner in diesem Repo (jeder Unterordner mit einer
SKILL.md) per Symlink in den persoenlichen Claude-Code-Skills-Ordner
(~/.claude/skills/). Claude Code liest Skills live vom Dateisystem, daher
reicht ein einmaliger Symlink pro Skill - jede spaetere Aenderung/jeder
"git pull" in diesem Repo ist danach sofort wirksam, ohne dass hier
irgendetwas neu ausgefuehrt werden muss.

Einfach erneut ausfuehren, wenn ein neuer Skill-Ordner zum Repo
hinzugekommen ist - bereits bestehende, korrekte Symlinks werden
uebersprungen.

Nutzung:
    python sync_skills.py            # legt fehlende Symlinks an
    python sync_skills.py --dry-run  # zeigt nur, was gemacht wuerde
    python sync_skills.py --force    # ersetzt auch abweichende Symlinks
"""

import argparse
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
DEFAULT_SKILLS_DIR = Path.home() / ".claude" / "skills"

# Ordner, die nie als Skill behandelt werden sollen.
EXCLUDE_DIRS = {".git", ".github", "__pycache__", "evals"}


def find_skill_dirs(repo_root: Path):
    """Findet alle direkten Unterordner von repo_root, die eine SKILL.md enthalten."""
    skills = []
    for entry in sorted(repo_root.iterdir()):
        if not entry.is_dir():
            continue
        if entry.name in EXCLUDE_DIRS or entry.name.startswith("."):
            continue
        if (entry / "SKILL.md").is_file():
            skills.append(entry)
    return skills


def describe_existing(link_path: Path) -> str:
    """Kurzbeschreibung dessen, was aktuell unter link_path liegt."""
    if link_path.is_symlink():
        try:
            target = link_path.resolve()
        except OSError:
            target = link_path.readlink()
        return f"Symlink -> {target}"
    if link_path.is_dir():
        return "echter Ordner (kein Symlink)"
    if link_path.exists():
        return "Datei (kein Ordner)"
    return "existiert nicht"


def sync_skill(skill_dir: Path, skills_dir: Path, dry_run: bool, force: bool) -> str:
    """Erstellt/aktualisiert den Symlink fuer einen einzelnen Skill.
    Gibt einen Status-String zurueck: created | skipped | replaced | conflict | error
    """
    link_path = skills_dir / skill_dir.name

    if link_path.is_symlink():
        try:
            current_target = link_path.resolve()
        except OSError:
            current_target = None
        if current_target == skill_dir.resolve():
            print(f"  ok       {skill_dir.name} (Symlink existiert bereits)")
            return "skipped"
        if not force:
            print(f"  konflikt {skill_dir.name}: zeigt auf {current_target}, nicht auf dieses Repo "
                  f"(mit --force ersetzen)")
            return "conflict"
        if dry_run:
            print(f"  wuerde ersetzen: {skill_dir.name} (aktuell -> {current_target})")
            return "replaced"
        link_path.unlink()
    elif link_path.exists():
        print(f"  konflikt {skill_dir.name}: {describe_existing(link_path)} liegt bereits an dieser "
              f"Stelle - wird nicht angefasst")
        return "conflict"

    if dry_run:
        print(f"  wuerde anlegen: {skill_dir.name} -> {skill_dir}")
        return "created"

    try:
        os.symlink(skill_dir, link_path, target_is_directory=True)
        print(f"  angelegt {skill_dir.name} -> {skill_dir}")
        return "created"
    except OSError as e:
        print(f"  FEHLER   {skill_dir.name}: {e}")
        if os.name == "nt":
            print("           Unter Windows braucht os.symlink entweder Administratorrechte")
            print("           oder aktivierten Entwicklermodus (Einstellungen > Datenschutz und")
            print("           Sicherheit > Fuer Entwickler > Entwicklermodus).")
        return "error"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR,
                         help=f"Ziel-Skills-Ordner (Standard: {DEFAULT_SKILLS_DIR})")
    parser.add_argument("--dry-run", action="store_true", help="Nur anzeigen, nichts aendern")
    parser.add_argument("--force", action="store_true",
                         help="Abweichende bestehende Symlinks ersetzen (echte Ordner/Dateien werden nie ueberschrieben)")
    args = parser.parse_args()

    skill_dirs = find_skill_dirs(REPO_ROOT)
    if not skill_dirs:
        print(f"Keine Skill-Ordner (mit SKILL.md) in {REPO_ROOT} gefunden.")
        return 0

    args.skills_dir.mkdir(parents=True, exist_ok=True)

    print(f"Repo:        {REPO_ROOT}")
    print(f"Skills-Ordner: {args.skills_dir}")
    print(f"Gefundene Skills: {', '.join(s.name for s in skill_dirs)}\n")

    results = {}
    for skill_dir in skill_dirs:
        status = sync_skill(skill_dir, args.skills_dir, args.dry_run, args.force)
        results[skill_dir.name] = status

    if any(status == "error" for status in results.values()):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
