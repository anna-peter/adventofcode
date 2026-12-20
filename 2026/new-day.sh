#!/usr/bin/env bash
# Creates a folder for a new day from the templates (Mac/Linux version of new-day.ps1).
# Usage (from the 2026 folder):  ./new-day.sh 2

set -e

if [[ ! "$1" =~ ^[0-9]+$ ]]; then
    echo "Usage: ./new-day.sh <day number>   e.g. ./new-day.sh 2"
    exit 1
fi

day=$((10#$1))   # turns "03" into 3, like the PowerShell [int]
name="dec$day"
here="$(cd "$(dirname "$0")" && pwd)"
dir="$here/$name"

if [[ -e "$dir" ]]; then
    echo "$name already exists, not touching it."
    exit 1
fi

mkdir "$dir"
sed "s/template/$name/g" "$here/template.java" > "$dir/$name.java"
cp "$here/template.py" "$dir/$name.py"
touch "$dir/input.txt" "$dir/test.txt"

echo "Created $name/ - paste your input into $name/input.txt and the example into $name/test.txt"
