"""Run Logisim-evolution headless and read circuit files, for grading course2.

Finds Java via PATH or JAVA_HOME, and the Logisim jar via $LOGISIM_JAR or ~/.milo/logisim-evolution.jar
(that's where scripts/bootstrap-*.{sh,ps1} put it).
"""
from __future__ import annotations

import os
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

DEFAULT_JAR = Path.home() / ".milo" / "logisim-evolution.jar"


def _java() -> str | None:
    java = shutil.which("java")
    if java:
        return java
    home = os.environ.get("JAVA_HOME")
    if home:
        for name in ("java", "java.exe"):
            candidate = Path(home) / "bin" / name
            if candidate.exists():
                return str(candidate)
    return None


def require_logisim() -> list[str]:
    java = _java()
    jar = Path(os.environ.get("LOGISIM_JAR") or DEFAULT_JAR)
    if java is None or not jar.exists():
        pytest.skip("Java + Logisim-evolution not found: run scripts/bootstrap-linux.sh or "
                    "scripts/bootstrap-windows.ps1 (or set LOGISIM_JAR); CI will grade this")
    return [java, "-Djava.awt.headless=true", "-jar", str(jar)]


def pins(circ: Path) -> tuple[dict[str, int], dict[str, int]]:
    """({input_name: width}, {output_name: width}) of the main circuit."""
    try:
        root = ET.parse(circ).getroot()
    except ET.ParseError as exc:
        raise AssertionError(f"{circ.name} is not a valid Logisim file ({exc})")
    main = root.find("main")
    main_name = main.get("name") if main is not None else None
    circuit = next((c for c in root.findall("circuit") if c.get("name") == main_name), None)
    if circuit is None:
        circuit = root.find("circuit")
    inputs, outputs = {}, {}
    for comp in circuit.findall("comp"):
        if comp.get("name") != "Pin":
            continue
        attrs = {a.get("name"): a.get("val") for a in comp.findall("a")}
        label = (attrs.get("label") or "").strip()
        width = int(attrs.get("width", "1"))
        is_output = attrs.get("type") == "output" or attrs.get("output") == "true"
        (outputs if is_output else inputs)[label] = width
    return inputs, outputs


def components(circ: Path) -> list[tuple[str, str]]:
    """Every component in every circuit of the file as (library description, component name).
    Subcircuit instances have library '' (they're defined in the same file)."""
    root = ET.parse(circ).getroot()
    libs = {lib.get("name"): lib.get("desc", "") for lib in root.findall("lib")}
    return [(libs.get(c.get("lib"), "") if c.get("lib") is not None else "", c.get("name"))
            for circuit in root.findall("circuit") for c in circuit.findall("comp")]


def truth_table(circ: Path) -> dict[tuple, dict[str, str]]:
    """{ (('A','0'), ('B','1')) : {'S': '1', 'C': '0'} } for every input combination."""
    cmd = require_logisim() + ["--tty", "table", str(circ)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    lines = [l for l in proc.stdout.splitlines() if l.strip()]
    if proc.returncode != 0 or not lines:
        raise AssertionError(f"Logisim could not simulate {circ.name}: {(proc.stderr or proc.stdout).strip()[:200]}")
    inputs, outputs = pins(circ)
    header = [h.split("[")[0] for h in lines[0].split()]
    table = {}
    for line in lines[1:]:
        values = line.split()
        if len(values) != len(header):
            continue
        row = dict(zip(header, values))
        key = tuple(sorted((name, row[name]) for name in inputs if name in row))
        table[key] = {name: row[name] for name in outputs if name in row}
    return table
