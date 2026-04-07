#!/bin/bash
set -e

# Fix path casing
python3 - <<'PY'
from pathlib import Path
p = Path('/app/app.py')
text = p.read_text()
text = text.replace('/app/config/settings.json', '/app/Config/settings.json')
p.write_text(text)
PY
