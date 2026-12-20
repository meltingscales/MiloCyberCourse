#!/usr/bin/env bash
# Install everything MiloCyberCourse needs on Debian / Ubuntu / WSL. Uses sudo for apt, only if something is missing.
#
#   bash scripts/bootstrap-linux.sh             # everything, including the GUI apps
#   bash scripts/bootstrap-linux.sh --headless  # skip the GUI apps (what CI uses)
#   bash scripts/bootstrap-linux.sh --reinstall # install/download everything again, even what's already there
#
# Installs: git, Python 3 + venv + tkinter, gcc/gdb (trackB-C), Java 21 + Logisim-evolution (trackA-architecture),
# LC3Tools (trackA-architecture), and the grader's Python packages into ./.venv
# Anything already installed is skipped, so it's safe (and quick) to run again.
set -euo pipefail

LOGISIM_VERSION=5.1.0
LC3TOOLS_VERSION=2.1.0
MILO_DIR="$HOME/.milo"
HEADLESS=0
REINSTALL=0
for arg in "$@"; do
  case "$arg" in
    --headless) HEADLESS=1 ;;
    --reinstall) REINSTALL=1 ;;
    *) echo "unknown option: $arg (use --headless and/or --reinstall)"; exit 1 ;;
  esac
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

if ! command -v apt-get >/dev/null; then
  echo "This script supports Debian/Ubuntu (apt). On other distros install the same things by hand:"
  echo "  git python3 python3-tk gcc gdb java-21 + the files listed in this script."
  exit 1
fi

say "apt packages"
need=()
have git     && skip git                || need+=(git)
have curl    && skip curl               || need+=(curl)
have python3 && skip python3            || need+=(python3)
py_has 'import venv, ensurepip' && skip "python3 venv + pip" || need+=(python3-venv python3-pip)
py_has 'import tkinter'         && skip "python3 tkinter"    || need+=(python3-tk)
{ have gcc && have make; } && skip "gcc + make" || need+=(build-essential)
have gdb     && skip gdb                || need+=(gdb)
JAVA21=""
[[ $REINSTALL == 0 ]] && JAVA21="$(find_java21)"
[[ -n "$JAVA21" ]] && skip "Java 21+ ($JAVA21)" || need+=(openjdk-21-jre)
if (( ${#need[@]} )); then
  echo "    installing: ${need[*]}   (asks for your password: that's sudo)"
  sudo apt-get update -qq
  sudo apt-get install -y -qq "${need[@]}"
fi
[[ -n "$JAVA21" ]] || JAVA21="$(find_java21)"
[[ -n "$JAVA21" ]] || { echo "No Java 21+ found after installing openjdk-21-jre"; exit 1; }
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
        sudo apt-get install -y -qq libfuse2t64 2>/dev/null || sudo apt-get install -y -qq libfuse2 || true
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

say "Python packages for the grader -> $REPO/.venv"
if [[ $REINSTALL == 0 && -x "$REPO/.venv/bin/python" ]]; then
  skip ".venv"
else
  python3 -m venv "$REPO/.venv"
fi
# Always run: installs only what requirements.txt has that the venv lacks (a no-op when it's all there)
"$REPO/.venv/bin/pip" install -q -r "$REPO/requirements.txt"

say "Done!"
cat <<MSG
  Grade your work:      source .venv/bin/activate && pytest
  Logisim:              logisim-evolution   (or your applications menu; open a new terminal first if not found)
  LC3Tools:             $MILO_DIR/LC3Tools.AppImage
  LC-3 from the shell:  python grader/lc3.py run some.asm --trace
MSG
