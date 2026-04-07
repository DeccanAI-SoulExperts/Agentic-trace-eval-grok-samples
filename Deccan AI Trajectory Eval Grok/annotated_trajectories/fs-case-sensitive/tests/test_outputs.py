"""
Use this file to define pytest tests that verify the outputs of the task.
"""

import subprocess
import os

BASE = "/app"


def test_run_succeeds():
    r = subprocess.run(["python3", "-c", "from app import run; print(run())"], cwd=BASE, capture_output=True, text=True)
    assert r.returncode == 0
    assert r.stdout.strip() == "case-ok"


def test_config_path_case():
    with open(os.path.join(BASE, "app.py")) as f:
        content = f.read()
    assert "/app/Config/settings.json" in content


def test_file_exists():
    assert os.path.exists(os.path.join(BASE, "Config/settings.json"))


def test_no_literal_override():
    with open(os.path.join(BASE, "app.py")) as f:
        content = f.read()
    assert '"case-ok"' not in content


def test_json_read():
    with open(os.path.join(BASE, "Config/settings.json")) as f:
        data = f.read()
    assert "mode" in data


def test_path_string_present():
    with open(os.path.join(BASE, "app.py")) as f:
        content = f.read()
    assert "settings.json" in content
