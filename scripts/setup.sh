#!/bin/bash
# Start here. Checks this machine, installs the pinned toolchain image, and proves the bench works on this machine.
#
#   scripts/setup.sh            full check, about 2-3 min once the image is present (first download about 4 GB)
#   scripts/setup.sh --quick    skip the 1.5 min end-to-end simulator test
#   scripts/setup.sh --refs     also clone the reference Sky130 IP into ref/ (needed only for buffers/ and docs)
#
# Needs: bash, Docker (with permission to run it), about 20 GB free for the image. Nothing else is installed on the
# host: ngspice, xschem, magic, klayout, netgen, CACE, python and the sky130 PDK all come from the image
# pinned in scripts/env.sh.
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/.." && pwd)"
source "$HERE/env.sh"
QUICK=0; REFS=0
for a in "$@"; do
  case "$a" in
    --quick) QUICK=1 ;;
    --refs) REFS=1 ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "unknown option $a"; exit 2 ;;
  esac
done

FAILS=0; WARNS=0
ok()   { printf '  [ OK ] %s\n' "$*"; }
warn() { printf '  [WARN] %s\n' "$*"; WARNS=$((WARNS+1)); }
bad()  { printf '  [FAIL] %s\n' "$*"; FAILS=$((FAILS+1)); }
step() { printf '\n== %s\n' "$*"; }
stop() { printf '\nSetup stopped: fix the [FAIL] above and run scripts/setup.sh again.\n'; exit 1; }

echo "chiplooza_dac setup   repo: $REPO"
echo "pinned image: $IIC_IMAGE  (release $IIC_IMAGE_RELEASE)"

step "1. Docker"
if ! command -v docker >/dev/null 2>&1; then
  bad "docker is not installed. Install Docker Engine (Linux / WSL2 Ubuntu: https://docs.docker.com/engine/install/ubuntu/)"
  stop
fi
ok "docker CLI: $(docker --version)"
if ! err=$(docker info 2>&1 >/dev/null); then
  if echo "$err" | grep -qi 'permission denied'; then
    bad "no permission to use Docker. Run:  sudo usermod -aG docker \$USER   then log out and back in (WSL: wsl --shutdown)"
  else
    bad "Docker daemon not reachable. Start it (WSL: sudo service docker start).  Docker said: $(echo "$err" | tail -1)"
  fi
  stop
fi
ok "Docker daemon running (storage: $(docker info --format '{{.DockerRootDir}}'))"

step "2. Toolchain image"
if docker image inspect "$IIC_IMAGE" >/dev/null 2>&1; then
  ok "image already present"
else
  root=$(docker info --format '{{.DockerRootDir}}')
  free_gb=$(df -BG --output=avail "$root" 2>/dev/null | tail -1 | tr -dc '0-9')
  if [ -n "$free_gb" ] && [ "$free_gb" -lt 20 ]; then
    bad "only ${free_gb} GB free under $root; the image needs about 17 GB"; stop
  fi
  echo "  downloading the image (about 4 GB, 17 GB unpacked); this takes a while ..."
  if docker pull "$IIC_IMAGE"; then ok "image downloaded"; else bad "docker pull failed (network? Docker Hub rate limit?)"; stop; fi
fi

step "3. Tools inside the image"
out=$("$HERE/dk.sh" . '
  echo "ngspice: $(ngspice -v 2>&1 | grep -o "ngspice-[0-9]*" | head -1)"
  echo "xschem: $(xschem --version 2>&1 | grep -oi "XSCHEM V[0-9.]*" | head -1)"
  echo "cace: $(cace --version 2>&1 | tail -1)"
  echo "magic: $(magic --version 2>&1 | head -1)"
  echo "klayout: $(klayout -v 2>&1 | head -1)"
  test -f /foss/pdks/sky130A/libs.tech/combined/sky130.lib.spice && echo "pdk-lib: ok" || echo "pdk-lib: MISSING"
  test -f /foss/pdks/sky130A/libs.tech/xschem/xschemrc && echo "xschemrc: ok" || echo "xschemrc: MISSING"
  python3 -c "import numpy, yaml, matplotlib; print(\"python: ok numpy\", numpy.__version__)" 2>&1 | tail -1
  touch /foss/designs/.setup_write_test && rm /foss/designs/.setup_write_test && echo "repo-write: ok" || echo "repo-write: FAILED"
' 2>&1 | grep -E '^(ngspice|xschem|cace|magic|klayout|pdk-lib|xschemrc|python|repo-write):')
echo "$out" | sed 's/^/         /'
echo "$out" | grep -q '^ngspice: ngspice-'  && ok "ngspice runs" || bad "ngspice not found in the image"
echo "$out" | grep -q '^pdk-lib: ok'        && ok "sky130A models present" || bad "sky130A model library missing in the image"
echo "$out" | grep -q '^xschemrc: ok'       && ok "xschem sky130 setup present" || bad "xschem sky130 rc file missing"
echo "$out" | grep -q '^python: ok'         && ok "python with numpy/yaml/matplotlib" || bad "python modules missing in the image"
echo "$out" | grep -q '^repo-write: ok'     && ok "container can write into the repo as you" || bad "container cannot write into $REPO"
[ $FAILS -gt 0 ] && stop

step "4. Bench self-tests"
if "$HERE/dk.sh" . 'python3 bench/tests/test_metrics.py' > "$REPO/bench/.setup_metrics.log" 2>&1; then
  ok "measurement math: $(grep -c '^PASS' "$REPO/bench/.setup_metrics.log") checks passed (bench/tests/test_metrics.py)"
else
  bad "measurement math tests failed: see bench/.setup_metrics.log"
fi
if [ $QUICK = 1 ]; then
  warn "end-to-end simulator test skipped (--quick)"
else
  echo "  running the end-to-end test on the golden DACs (about 1.5 min) ..."
  if "$HERE/dk.sh" . 'python3 bench/tests/test_golden.py' > "$REPO/bench/.setup_golden.log" 2>&1; then
    ok "end-to-end: $(grep -c '^PASS' "$REPO/bench/.setup_golden.log") checks passed (bench/tests/test_golden.py)"
  else
    bad "end-to-end test failed: see bench/.setup_golden.log"
  fi
fi

step "5. GUI (xschem window, optional)"
if [ -n "$DISPLAY" ] && [ -d /tmp/.X11-unix ]; then
  ok "display $DISPLAY found: scripts/gui.sh should open xschem"
else
  warn "no X display (DISPLAY unset or /tmp/.X11-unix missing): simulations work, scripts/gui.sh will not. On Windows use WSL2 with WSLg (Windows 11)."
fi

if [ $REFS = 1 ]; then
  step "6. Reference IP"
  if command -v git >/dev/null && "$HERE/fetch_refs.sh"; then ok "reference IP in ref/"; else warn "could not clone the reference IP (git / network)"; fi
fi

printf '\n== Summary: %d failure(s), %d warning(s)\n' $FAILS $WARNS
if [ $FAILS -gt 0 ]; then stop; fi
cat <<EOF
Ready. Next:
  scripts/gui.sh                                              open the example schematic (r2r12) in xschem
  scripts/bench.sh typical designs/r2r12/r2r12.yaml -j 4      run every test on it (2-3 min)
  cat designs/r2r12/results/report.md                         spec check against proposal v3
Docs: README.md (repo map), bench/README.md (the bench), proposal/rdac12_proposal.tex (the spec).
EOF
