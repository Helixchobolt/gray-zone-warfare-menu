#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed gray-zone-warfare-menu
# neh9-ddd3
