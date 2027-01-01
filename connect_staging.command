#!/bin/bash
# Double-click on a Mac, once, to connect the staging sheet. update.command then fetches the sets you accepted there.
cd "$(dirname "$0")" || exit 1
python3 update.py --connect
echo
read -r -p "Press Return to close this window."
