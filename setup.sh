#!/bin/bash
set -e

if ! command -v pipx &> /dev/null; then
    echo "pipx not found. Installing pipx..."
    pip install --user pipx
    python3 -m pipx ensurepath
    echo "pipx installed. Please restart your terminal, then run this script again."
    exit 0
fi

echo "Installing weather..."
pipx install .
echo "Done. Run 'weather' to get started."
