#!/usr/bin/env bash
# BAR-E2 piece runner. Usage: bash run_e2.sh <run dir> <pieces file> <piece name>   (from <LAB>/e2)
# Runs one walk piece in <run dir> with the pinned evaluator/walker copies; resumable (the walker resumes from its
# checkpoint); every invocation appends a SHA256 header line to the piece log, then the walker output.
set -u
RD=$1; PF=$2; NAME=$3
PATHSTR=$(awk -F'\t' -v n="$NAME" '$1==n {print $2}' "$PF")
[ -n "$PATHSTR" ] || { echo "no such piece $NAME"; exit 1; }
cd "$RD" || exit 1
H1=$(sha256sum cert_core_ec.py | cut -d' ' -f1); H2=$(sha256sum cert_wind_ec.py | cut -d' ' -f1)
echo "SHA256 cert_core_ec.py=$H1 cert_wind_ec.py=$H2" >> "$NAME.log"
if [ -f "$NAME.json" ]; then echo "already done" >> "$NAME.log"; exit 0; fi
ECDBN_FORM=11a python <MEMCAP> 2 python cert_wind_ec.py "$NAME" 19 50 1/2 "$PATHSTR" 30 25 >> "$NAME.log" 2>&1
rc=$?
echo "exit $rc" >> "$NAME.log"
exit $rc
