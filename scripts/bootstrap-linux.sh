#!/usr/bin/env bash
# Install everything MiloCyberCourse needs on Debian / Ubuntu / WSL (apt) or CachyOS / Arch (pacman).
# Uses sudo for the package manager, only if something is missing.
#
#   bash scripts/bootstrap-linux.sh                      # what the core courses need
#   bash scripts/bootstrap-linux.sh --track c            # + gcc and gdb (trackB-C)
#   bash scripts/bootstrap-linux.sh --track architecture # + Java 21, Logisim-evolution, LC3Tools (trackA-architecture)
#   bash scripts/bootstrap-linux.sh --track all          # everything (what CI uses, with --headless)
#   --headless   skip the GUI apps (Logisim launcher, LC3Tools)
#   --reinstall  install/download everything again, even what's already there
#
# Core: git, curl, Python 3 + venv + tkinter, and the grader's Python packages into ./.venv
# Anything already installed is skipped, so it's safe (and quick) to run again.
set -euo pipefail

LOGISIM_VERSION=5.1.0
LC3TOOLS_VERSION=2.1.0
MILO_DIR="$HOME/.milo"
HEADLESS=0
REINSTALL=0
ARCHITECTURE=0
TRACK_C=0
add_track() {
  local t
  for t in ${1//,/ }; do
    case "$t" in
      architecture) ARCHITECTURE=1 ;;
      c) TRACK_C=1 ;;
      all) ARCHITECTURE=1; TRACK_C=1 ;;
      *) echo "unknown track: $t (use architecture, c or all)"; exit 1 ;;
    esac
  done
}
while (( $# )); do
  case "$1" in
    --headless) HEADLESS=1 ;;
    --reinstall) REINSTALL=1 ;;
    --track) [[ $# -ge 2 ]] || { echo "--track needs a value: architecture, c or all"; exit 1; }; add_track "$2"; shift ;;
    --track=*) add_track "${1#--track=}" ;;
    *) echo "unknown option: $1 (use --track ..., --headless, --reinstall)"; exit 1 ;;
  esac
  shift
done

say() { printf '\n\033[1;36m==> %s\033[0m\n' "$*"; }
skip() { printf '    already installed: %s (skipping)\n' "$*"; }
have() { [[ $REINSTALL == 0 ]] && command -v "$1" >/dev/null 2>&1; }
py_has() { [[ $REINSTALL == 0 ]] && command -v python3 >/dev/null 2>&1 && python3 -c "$1" >/dev/null 2>&1; }
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ARCH="$(uname -m)"
mkdir -p "$MILO_DIR"

# Print the path of a Java 21 or newer (Logisim 5 needs it), or nothing. Looks in /usr/lib/jvm and on PATH.
find_java21() {
  local j major
  for j in /usr/lib/jvm/*/bin/java "$(command -v java 2>/dev/null || true)"; do
    [[ -n "$j" && -x "$j" ]] || continue
    major="$("$j" -version 2>&1 | head -n1 | sed -E 's/.*version "([0-9]+)(\.([0-9]+))?.*/\1 \3/')"
    [[ "${major%% *}" == 1 ]] && major="${major#* }"   # old style: "1.8.0" means Java 8
    major="${major%% *}"
    if [[ "$major" =~ ^[0-9]+$ ]] && (( major >= 21 )); then echo "$j"; return; fi
  done
}

# What each distro calls the same things. (apt first: Debian also has a "pacman", and it's the game.)
if command -v apt-get >/dev/null; then
  PM=apt
  PKG_PYTHON=(python3) PKG_VENV=(python3-venv python3-pip) PKG_TK=(python3-tk) PKG_CC=(build-essential) PKG_JAVA=(openjdk-21-jre)
elif command -v pacman >/dev/null; then
  PM=pacman
  PKG_PYTHON=(python) PKG_VENV=(python python-pip) PKG_TK=(tk) PKG_CC=(base-devel) PKG_JAVA=(jre21-openjdk)   # Arch's python includes venv
else
  echo "This script supports Debian/Ubuntu (apt) and CachyOS/Arch (pacman). On other distros install the same things by hand:"
  echo "  git python3 python3-tk gcc gdb java-21 + the files listed in this script."
  exit 1
fi

install_packages() {
  if [[ $PM == apt ]]; then
    sudo apt-get update -qq
    sudo apt-get install -y -qq "$@"
  elif ! sudo pacman -S --noconfirm "$@"; then
    # Not `pacman -Sy <package>`: refreshing the list without upgrading everything can break an Arch system.
    echo "pacman couldn't install these. If it said 404 or \"target not found\", your package list is old:"
    echo "  update the whole system with  sudo pacman -Syu  then run this script again."
    return 1
  fi
}

say "$PM packages"
need=()
have git     && skip git                || need+=(git)
have curl    && skip curl               || need+=(curl)
have python3 && skip python3            || need+=("${PKG_PYTHON[@]}")
py_has 'import venv, ensurepip' && skip "python3 venv + pip" || need+=("${PKG_VENV[@]}")
py_has 'import tkinter'         && skip "python3 tkinter"    || need+=("${PKG_TK[@]}")
if [[ $TRACK_C == 1 ]]; then
  { have gcc && have make; } && skip "gcc + make" || need+=("${PKG_CC[@]}")
  have gdb     && skip gdb                || need+=(gdb)
fi
JAVA21=""
if [[ $ARCHITECTURE == 1 ]]; then
  [[ $REINSTALL == 0 ]] && JAVA21="$(find_java21)"
  [[ -n "$JAVA21" ]] && skip "Java 21+ ($JAVA21)" || need+=("${PKG_JAVA[@]}")
fi
if (( ${#need[@]} )); then
  echo "    installing: ${need[*]}   (asks for your password: that's sudo)"
  install_packages "${need[@]}"
fi

if [[ $ARCHITECTURE == 1 ]]; then
  [[ -n "$JAVA21" ]] || JAVA21="$(find_java21)"
  [[ -n "$JAVA21" ]] || { echo "No Java 21+ found after installing ${PKG_JAVA[*]}"; exit 1; }
  ln -sf "$JAVA21" "$MILO_DIR/java"   # pinned: other Java versions on PATH are too old for Logisim 5

  say "Logisim-evolution $LOGISIM_VERSION jar (used by the grader) -> $MILO_DIR/logisim-evolution.jar"
  JAR="$MILO_DIR/logisim-evolution.jar"
  STAMP="$MILO_DIR/logisim-evolution.version"
  if [[ $REINSTALL == 0 && -s "$JAR" && "$(cat "$STAMP" 2>/dev/null)" == "$LOGISIM_VERSION" ]]; then
    skip "Logisim-evolution $LOGISIM_VERSION jar"
  else
    curl -fsSL -o "$JAR" \
      "https://github.com/logisim-evolution/logisim-evolution/releases/download/v$LOGISIM_VERSION/logisim-evolution-$LOGISIM_VERSION-all.jar"
    echo "$LOGISIM_VERSION" > "$STAMP"
  fi

  if [[ $HEADLESS == 0 ]]; then
    say "Logisim-evolution launcher -> ~/.local/bin/logisim-evolution (+ applications menu entry)"
    mkdir -p "$HOME/.local/bin" "$HOME/.local/share/applications"
    printf '#!/bin/sh\nexec "%s" -jar "%s" "$@"\n' "$MILO_DIR/java" "$MILO_DIR/logisim-evolution.jar" > "$HOME/.local/bin/logisim-evolution"
    chmod +x "$HOME/.local/bin/logisim-evolution"
    cat > "$HOME/.local/share/applications/logisim-evolution.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Logisim-evolution
Comment=Digital logic circuit simulator (MiloCyberCourse trackA-architecture)
Exec=$HOME/.local/bin/logisim-evolution %f
Categories=Education;Electronics;
DESKTOP

    if [[ "$ARCH" == "x86_64" ]]; then
      say "LC3Tools $LC3TOOLS_VERSION -> $MILO_DIR/LC3Tools.AppImage"
      APPIMAGE="$MILO_DIR/LC3Tools.AppImage"
      if [[ $REINSTALL == 0 && -x "$APPIMAGE" && "$(cat "$APPIMAGE.version" 2>/dev/null)" == "$LC3TOOLS_VERSION" ]]; then
        skip "LC3Tools $LC3TOOLS_VERSION"
      else
        if ! ldconfig -p 2>/dev/null | grep -q 'libfuse\.so\.2'; then   # AppImages need FUSE 2
          if [[ $PM == apt ]]; then
            sudo apt-get install -y -qq libfuse2t64 2>/dev/null || sudo apt-get install -y -qq libfuse2 || true
          else
            install_packages fuse2 || true
          fi
        fi
        curl -fsSL -o "$APPIMAGE" \
          "https://github.com/chiragsakhuja/lc3tools/releases/download/v$LC3TOOLS_VERSION/LC3Tools-$LC3TOOLS_VERSION.AppImage"
        chmod +x "$APPIMAGE"
        echo "$LC3TOOLS_VERSION" > "$APPIMAGE.version"
      fi
    else
      say "$ARCH: no LC3Tools AppImage for this CPU."
      echo "For LC-3, use the web simulator https://wchargin.com/lc3web/ or python grader/lc3.py"
    fi
  fi
fi

say "Python packages for the grader -> $REPO/.venv"
if [[ $REINSTALL == 0 && -x "$REPO/.venv/bin/python" ]]; then
  skip ".venv"
else
  python3 -m venv "$REPO/.venv"
fi
# Always run: installs only what requirements.txt has that the venv lacks (a no-op when it's all there)
"$REPO/.venv/bin/pip" install -q -r "$REPO/requirements.txt"

say "Done!"
echo "  Grade your work:      source .venv/bin/activate && python check.py   (one lesson: python check.py 0a)"
if [[ $ARCHITECTURE == 1 ]]; then
  echo "  Logisim:              logisim-evolution   (or your applications menu; open a new terminal first if not found)"
  echo "  LC3Tools:             $MILO_DIR/LC3Tools.AppImage"
  echo "  LC-3 from the shell:  python grader/lc3.py run some.asm --trace"
else
  echo "  Later, for trackA-architecture: run this again with --track architecture"
fi
[[ $TRACK_C == 1 ]] || echo "  Later, for trackB-C: run this again with --track c"
