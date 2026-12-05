"""Exercise the installed-layout launcher with a real Fastfetch executable."""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from base64 import b64decode
from pathlib import Path

from jsonschema import Draft7Validator


ROOT = Path(__file__).resolve().parents[2]
TITLES = {
    "sour": "SOUR  <3  livfetch",
    "guts": "[ G U T S ]  //  livfetch",
    "vampire": "V A M P I R E  |  livfetch",
}
LABELS = ("OS", "Uptime", "CPU", "GPU", "RAM", "Display", "Disk")
DATA_MODULES = {"os", "uptime", "cpu", "gpu", "memory", "display", "disk"}
ART_DETAILS = {
    "sour": ".-\\(@)/-.",
    "guts": "| G |  | U |  | T |  | S |",
    "vampire": "+--------------+",
}


def check_configs(schema_path):
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft7Validator(schema)
    for era, title in TITLES.items():
        theme = ROOT / "livfetch" / "themes" / era
        config = json.loads(theme.with_suffix(".jsonc").read_text(encoding="utf-8"))
        validator.validate(config)
        modules = [module for module in config["modules"] if isinstance(module, dict)]
        assert DATA_MODULES <= {module["type"] for module in modules}, era
        assert any(module["key"] == title for module in modules), era
        art = theme.with_suffix(".txt").read_text(encoding="ascii")
        assert set(re.findall(r"\$(\d)", art)) == set(config["logo"]["color"]), era
        assert len(art.splitlines()) == 15, era


def run(install, *args, expected=0):
    if os.name == "nt":
        # The outer quotes belong to cmd /s /c and the inner ones protect paths with spaces.
        command = subprocess.list2cmdline([str(install / "bin" / "livfetch.cmd"), *args])
        command = f'cmd.exe /d /s /c "{command}"'
    else:
        command = [str(install / "bin" / "livfetch"), *args]

    result = subprocess.run(
        command, cwd=install.parent, capture_output=True, encoding="utf-8",
        errors="replace", timeout=30, check=False,
    )
    assert result.returncode == expected, (args, result.returncode, result.stderr, result.stdout)
    if expected == 0:
        assert not result.stderr, (args, result.stderr)
        assert "JsonConfig Error" not in result.stdout, (args, result.stdout)
    return result.stdout if expected == 0 else result.stderr


def check_launcher(install):
    default = run(install)
    assert TITLES["guts"] in default, default
    for era, title in TITLES.items():
        output = run(install, "--era", era)
        assert title in output, output
        assert ART_DETAILS[era] in output, (era, output)
        for label in LABELS:
            assert re.search(rf"\b{label}\b[^\n]*\s+[~/:]\s+\S", output), (era, label, output)
        assert not re.search(r"\b(?:OS|CPU|RAM|Uptime)\s+[~/:]\s+(?:Error|Failed|Unknown)", output), output
    # Different RNG results aren't required for a passing test.
    for _ in range(3):
        output = run(install, "--era", "random")
        assert sum(title in output for title in TITLES.values()) == 1, output

    assert "Usage: livfetch" in run(install, "--help")
    version = (install / "livfetch" / "VERSION").read_text(encoding="ascii").strip()
    assert run(install, "--version").strip() == f"livfetch {version}"
    bad_arguments = [
        (("--era", "bad"), "unknown era"),
        (("--era",), "requires a value"),
        (("--unknown",), "unknown option"),
        (("--era", "guts", "--era", "sour"), "duplicate option"),
        (("--image-protocol", "sixel"), "requires --photo"),
        (("--photo", "missing photo.png"), "photo file not found"),
        (("--photo", "missing photo.png", "--image-protocol", "fake"), "unknown image protocol"),
    ]
    for args, message in bad_arguments:
        assert message in run(install, *args, expected=2), args


def check_windows_photo(install):
    # Generate a one-pixel fixture in the temporary directory.
    payload = (
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAAAXNSR0IArs4c6QAAAARnQU1B"
        "AACxjwv8YQUAAAAJcEhZcwAADsMAAA7DAcdvqGQAAAANSURBVBhXY/jP8P8/AAb+Av4jsC+e"
        "AAAAAElFTkSuQmCC"
    )
    photo = install.parent / "local photo [test].png"
    photo.write_bytes(b64decode(payload))
    output = run(install, "--photo", photo.name, "--image-protocol", "iterm")
    assert f"\x1b]1337;File=inline=1;width=29;height=15;preserveAspectRatio=1:{payload}\x07" in output


if __name__ == "__main__":
    check_configs(Path(sys.argv[1]))
    with tempfile.TemporaryDirectory(prefix="livfetch test ") as directory:
        install = Path(directory) / "portable install"
        shutil.copytree(ROOT / "bin", install / "bin")
        shutil.copytree(ROOT / "livfetch", install / "livfetch", ignore=shutil.ignore_patterns("tests"))
        check_launcher(install)
        if os.name == "nt":
            check_windows_photo(install)
    print("All three Fastfetch configs and launcher smoke checks passed.")
