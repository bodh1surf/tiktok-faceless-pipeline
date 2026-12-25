#!/bin/bash
# One step to make a fresh cloud container (or a GitHub runner) ready to render, check and make covers.  bash tools/setup.sh
set -e
R=$(cd "$(dirname "$0")/.." && pwd); S=""; [ "$(id -u)" = 0 ] || S=sudo
need=(); command -v ffmpeg >/dev/null || need+=(ffmpeg); command -v bc >/dev/null || need+=(bc); command -v fc-cache >/dev/null || need+=(fontconfig)
python3 -c "import cairo" 2>/dev/null || need+=(libcairo2-dev pkg-config python3-dev gcc)
if [ ${#need[@]} -gt 0 ]; then A="-o Acquire::http::Timeout=15 -o Acquire::Retries=4"; $S apt-get $A update -qq; $S apt-get $A install -y -qq "${need[@]}" >/dev/null; fi
miss=$(python3 - <<'P'
import importlib.util as u
print(*[p for m,p in (('cairo','pycairo'),('numpy','numpy'),('PIL','pillow'),('scipy','scipy'),('soundfile','soundfile')) if not u.find_spec(m)])
P
)
[ -z "$miss" ] || python3 -m pip install -q $miss 2>/dev/null || python3 -m pip install -q --break-system-packages $miss
mkdir -p ~/.fonts; find "$R/pipeline/v2/fonts" "$R/covers/fonts" -name "*.ttf" -exec cp --update=none {} ~/.fonts/ \; ; fc-cache -f
for f in Anton Montserrat "JetBrains Mono"; do fc-list | grep -q "$f" || { echo "SETUP FAIL: font $f missing"; exit 1; }; done
python3 -c "import cairo,numpy,PIL,scipy,soundfile"; ffmpeg -version >/dev/null
echo "SETUP OK: ffmpeg, fonts and Python packages ready"
