#!/usr/bin/env python3
"""
Global Installation Script for Crew
====================================
Installs /crew skill globally for all projects.

Usage:
    python setup-global.py
    python setup-global.py --uninstall
    python setup-global.py --verify
"""

import os
import sys
import platform
import json
import shutil
import argparse
import re
from pathlib import Path
from typing import Optional, Tuple


def get_colors():
    """Get color codes based on platform"""
    if platform.system() == "Windows":
        os.system("")  # Enable ANSI on Windows

    return {
        "GREEN": "\033[92m",
        "YELLOW": "\033[93m",
        "RED": "\033[91m",
        "BLUE": "\033[94m",
        "CYAN": "\033[96m",
        "RESET": "\033[0m",
        "BOLD": "\033[1m"
    }


C = get_colors()


def print_header(msg: str):
    print(f"\n{C['BLUE']}{C['BOLD']}{'='*60}{C['RESET']}")
    print(f"{C['BLUE']}{C['BOLD']}  {msg}{C['RESET']}")
    print(f"{C['BLUE']}{C['BOLD']}{'='*60}{C['RESET']}\n")


def print_success(msg: str):
    print(f"{C['GREEN']}[OK] {msg}{C['RESET']}")


def print_warning(msg: str):
    print(f"{C['YELLOW']}[WARN] {msg}{C['RESET']}")


def print_error(msg: str):
    print(f"{C['RED']}[ERR] {msg}{C['RESET']}")


def print_info(msg: str):
    print(f"{C['CYAN']}[INFO] {msg}{C['RESET']}")


def get_script_dir() -> Path:
    """Get the directory where this script is located"""
    return Path(__file__).parent.resolve()


def get_home_dir() -> Path:
    """Get user home directory"""
    return Path.home()


def get_claude_dir() -> Path:
    """Get Claude configuration directory"""
    return get_home_dir() / ".claude"


def get_crew_global_dir() -> Path:
    """Get global crew installation directory"""
    return get_claude_dir() / "skills" / "crew"


def to_posix_path(path: Path) -> str:
    """Convert path to forward slashes for cross-platform JSON"""
    return str(path).replace("\\", "/")


def check_prerequisites() -> bool:
    """Check prerequisites"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_error(f"Python 3.8+ required. Found: {version.major}.{version.minor}")
        return False
    print_success(f"Python {version.major}.{version.minor}.{version.micro}")
    return True


def install_crew_skill() -> bool:
    """Install /crew skill globally"""
    print_header("Installing /crew Skill (Global)")

    source_dir = get_script_dir()
    target_dir = get_crew_global_dir()

    target_dir.mkdir(parents=True, exist_ok=True)
    print_success(f"Created directory: {target_dir}")

    items_to_copy = [
        "skill.md",
        "crew.md",
        "CLAUDE.md",
        "agents",
        "core",
    ]

    for item in items_to_copy:
        source_path = source_dir / item
        target_path = target_dir / item

        if not source_path.exists():
            print_warning(f"Source not found: {source_path}")
            continue

        if target_path.exists():
            if target_path.is_dir():
                shutil.rmtree(target_path)
            else:
                target_path.unlink()

        if source_path.is_dir():
            shutil.copytree(source_path, target_path)
            print_success(f"Copied directory: {item}/")
        else:
            shutil.copy2(source_path, target_path)
            print_success(f"Copied file: {item}")

    global_claude_md = get_claude_dir() / "CLAUDE.md"
    crew_reference = f"\n\n# Crew (Global)\nInclude: {to_posix_path(target_dir / 'skill.md')}\n"

    if global_claude_md.exists():
        content = global_claude_md.read_text(encoding="utf-8")
        if "Crew (Global)" not in content:
            with open(global_claude_md, "a", encoding="utf-8") as f:
                f.write(crew_reference)
            print_success(f"Updated: {global_claude_md}")
        else:
            print_info(f"Crew reference already exists in: {global_claude_md}")
    else:
        with open(global_claude_md, "w", encoding="utf-8") as f:
            f.write("# Global Claude Configuration\n")
            f.write(crew_reference)
        print_success(f"Created: {global_claude_md}")

    return True


def create_settings_json() -> bool:
    """Create or update Claude settings.json with crew skill"""
    print_header("Configuring Claude Settings")

    settings_path = get_claude_dir() / "settings.json"
    target_dir = get_crew_global_dir()

    default_settings = {
        "skills": {
            "crew": {
                "path": to_posix_path(target_dir / "skill.md"),
                "enabled": True,
                "description": "Intelligent Engineering Crew - /crew command"
            }
        }
    }

    if settings_path.exists():
        try:
            with open(settings_path, "r", encoding="utf-8") as f:
                settings = json.load(f)
        except json.JSONDecodeError:
            settings = {}

        if "skills" not in settings:
            settings["skills"] = {}

        settings["skills"]["crew"] = default_settings["skills"]["crew"]

        with open(settings_path, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2, ensure_ascii=False)

        print_success(f"Updated: {settings_path}")
    else:
        with open(settings_path, "w", encoding="utf-8") as f:
            json.dump(default_settings, f, indent=2, ensure_ascii=False)

        print_success(f"Created: {settings_path}")

    return True


def uninstall() -> bool:
    """Uninstall crew globally"""
    print_header("Uninstalling Crew (Global)")

    crew_dir = get_crew_global_dir()
    if crew_dir.exists():
        shutil.rmtree(crew_dir)
        print_success(f"Removed: {crew_dir}")
    else:
        print_info(f"Not found: {crew_dir}")

    settings_path = get_claude_dir() / "settings.json"
    if settings_path.exists():
        try:
            with open(settings_path, "r", encoding="utf-8") as f:
                settings = json.load(f)

            if "skills" in settings and "crew" in settings["skills"]:
                del settings["skills"]["crew"]

                with open(settings_path, "w", encoding="utf-8") as f:
                    json.dump(settings, f, indent=2, ensure_ascii=False)

                print_success(f"Removed crew from: {settings_path}")
        except Exception as e:
            print_warning(f"Could not update settings.json: {e}")

    global_claude_md = get_claude_dir() / "CLAUDE.md"
    if global_claude_md.exists():
        try:
            content = global_claude_md.read_text(encoding="utf-8")
            pattern = r"\n*# Crew \(Global\)\s*\nInclude:[^\n]*\n?"
            new_content = re.sub(pattern, "\n", content)

            if new_content != content:
                global_claude_md.write_text(new_content.strip() + "\n", encoding="utf-8")
                print_success(f"Removed crew reference from: {global_claude_md}")
        except Exception as e:
            print_warning(f"Could not update CLAUDE.md: {e}")

    print_success("Uninstallation complete")
    return True


def verify_installation() -> bool:
    """Verify the installation"""
    print_header("Verifying Installation")

    all_good = True

    crew_dir = get_crew_global_dir()
    if crew_dir.exists():
        print_success(f"Crew skill directory: {crew_dir}")

        key_files = [
            "skill.md",
            "agents/feature_agent.md",
            "core/core-rules.md",
            "core/monorepo/rules.md",
            "core/monorepo/routing.md",
        ]
        for f in key_files:
            if (crew_dir / f).exists():
                print_success(f"  {f}")
            else:
                print_warning(f"  Missing: {f}")
                all_good = False
    else:
        print_error(f"Crew skill directory not found: {crew_dir}")
        all_good = False

    return all_good


def print_usage():
    """Print usage instructions"""
    print_header("Installation Complete!")

    crew_dir = get_crew_global_dir()

    print("The following components are now available globally:\n")

    print(f"{C['BOLD']}/crew Commands:{C['RESET']}")
    print("  /crew feature   - Implement new features (TDD)")
    print("  /crew fix       - Fix bugs")
    print("  /crew ui        - UI/UX design")
    print("  /crew api       - Backend/API development")
    print("  /crew db        - Database & migrations")
    print("  /crew sec       - Security audit")
    print("  /crew build     - Build artifacts")
    print("  /crew release   - Version management")
    print("  /crew verify    - Run verification")
    print("  /crew init      - Initialize project")
    print("  /crew scan      - Scan project structure")
    print("  /crew status    - Show project status")
    print()

    print(f"{C['BOLD']}Installation Location:{C['RESET']}")
    print(f"  {crew_dir}")
    print()

    print(f"{C['BOLD']}Usage:{C['RESET']}")
    print('  /crew "Add login feature"')
    print('  /crew feature "Add user authentication"')
    print('  /crew fix "TypeError in main.py"')
    print()

    print(f"{C['YELLOW']}Restart Claude Code to load the changes.{C['RESET']}")


def main():
    parser = argparse.ArgumentParser(
        description="Global installation script for Crew"
    )
    parser.add_argument(
        "--uninstall",
        action="store_true",
        help="Uninstall crew globally"
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Verify installation only"
    )

    args = parser.parse_args()

    print_header(f"Crew Global Setup - {platform.system()}")

    print_info(f"Platform: {platform.system()} {platform.release()}")
    print_info(f"Home: {get_home_dir()}")
    print_info(f"Claude Dir: {get_claude_dir()}")

    if args.uninstall:
        uninstall()
        return

    if args.verify:
        verify_installation()
        return

    print_header("Checking Prerequisites")
    if not check_prerequisites():
        sys.exit(1)

    if not install_crew_skill():
        print_error("Crew skill installation failed")
        sys.exit(1)

    create_settings_json()
    verify_installation()
    print_usage()


if __name__ == "__main__":
    main()
