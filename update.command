#!/bin/bash
# Double-click on a Mac to add the files in new_studies and rebuild the database.
cd "$(dirname "$0")" || exit 1
python3 update.py
echo
read -r -p "Press Return to close this window."
