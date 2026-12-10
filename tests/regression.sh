#!/bin/bash
# Runs the main game tests (each takes 1-5 minutes) and prints a short summary per test.
# Usage: bash tests/regression.sh [test names...]   (default: the main set)
cd "$(dirname "$0")/.."
T=${@:-"s21-battle-pass-jug-fall-instant s22-dynamic-crosshair-air-control s5-falldamage-slots s14-look-down s16b-bullet-audit-instant s8-duos-players-crosshairs s2 s20c-slug-fragments-instant s1 s15b-blitz-survival-walker"}
mkdir -p test-results; bad=0
for t in $T; do
  timeout 900 node tests/run.mjs tests/sim/$t.js > test-results/$t.txt 2>&1; ex=$?
  f=$(grep -E "FAIL|ERR|LOADERR|TOERR" test-results/$t.txt | head -3)
  echo "=== $t (exit $ex)"; [ -n "$f" ] && echo "$f"; tail -n 2 test-results/$t.txt
  { [ $ex -ne 0 ] || [ -n "$f" ]; } && bad=1
done
exit $bad
