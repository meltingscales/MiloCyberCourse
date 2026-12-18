#!/usr/bin/env bash
# Install everything MiloCyberCourse needs on Debian / Ubuntu / WSL. Uses sudo for apt.
#
#   bash scripts/bootstrap-linux.sh             # everything, including the GUI apps
#   bash scripts/bootstrap-linux.sh --headless  # skip the GUI apps (what CI uses)
#
# Installs: git, Python 3 + venv + tkinter, gcc/gdb (trackB-C), Java 21 + Logisim-evolution (trackA-architecture),
# LC3Tools (trackA-architecture), and the grader's Python packages into ./.venv
set -euo pipefail

LOGISIM_VERSION=5.1.0
LC3TOOLS_VERSION=2.1.0
MILO_DIR="$HOME/.milo"
HEADLESS=0
[[ "${1:-}" == "--headless" ]] && HEADLESS=1

say() { printf '\n\033[1;36m==> %s\033[0m\n' "$*"; }
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ARCH="$(uname -m)"
mkdir -p "$MILO_DIR"

if ! command -v apt-get >/dev/null; then
  echo "This script supports Debian/Ubuntu (apt). On other distros install the same things by hand:"
  echo "  git python3 python3-tk gcc gdb java-21 + the files listed in this script."
  exit 1
fi

say "apt packages (asks for your password: that's sudo)"
sudo apt-get update -qq
sudo apt-get install -y -qq git curl python3 python3-pip python3-venv python3-tk build-essential gdb openjdk-21-jre
JAVA21="$(ls -d /usr/lib/jvm/java-21-openjdk-*/bin/java | head -n1)"
ln -sf "$JAVA21" "$MILO_DIR/java"   # pinned: other Java versions on PATH are too old for Logisim 5

say "Logisim-evolution $LOGISIM_VERSION jar (used by the grader) -> $MILO_DIR/logisim-evolution.jar"
curl -fsSL -o "$MILO_DIR/logisim-evolution.jar" \
  "https://github.com/logisim-evolution/logisim-evolution/releases/download/v$LOGISIM_VERSION/logisim-evolution-$LOGISIM_VERSION-all.jar"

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
    sudo apt-get install -y -qq libfuse2t64 2>/dev/null || sudo apt-get install -y -qq libfuse2 || true
    curl -fsSL -o "$MILO_DIR/LC3Tools.AppImage" \
      "https://github.com/chiragsakhuja/lc3tools/releases/download/v$LC3TOOLS_VERSION/LC3Tools-$LC3TOOLS_VERSION.AppImage"
    chmod +x "$MILO_DIR/LC3Tools.AppImage"
  else
    say "$ARCH: no LC3Tools AppImage for this CPU."
    echo "For LC-3, use the web simulator https://wchargin.com/lc3web/ or python grader/lc3.py"
  fi
fi

say "Python packages for the grader -> $REPO/.venv"
python3 -m venv "$REPO/.venv"
"$REPO/.venv/bin/pip" install -q -r "$REPO/requirements.txt"

say "Done!"
cat <<MSG
  Grade your work:      source .venv/bin/activate && pytest
  Logisim:              logisim-evolution   (or your applications menu; open a new terminal first if not found)
  LC3Tools:             $MILO_DIR/LC3Tools.AppImage
  LC-3 from the shell:  python grader/lc3.py run some.asm --trace
MSG
