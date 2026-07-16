#!/bin/bash
set -uo pipefail

mkdir -p /logs/verifier
# pytest /tests/test_outputs.py -q
pytest /tests/test_outputs.py --ctrf=/logs/verifier/ctrf.json
STATUS=$?

if [ $STATUS -eq 0 ]; then
    echo "1" > /logs/verifier/reward.txt
else
    echo "0" > /logs/verifier/reward.txt
fi

exit $STATUS