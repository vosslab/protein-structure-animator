#!/usr/bin/env bash
# Run from the repository root.
set -euo pipefail
source source_me.sh && python3 -m protein_animator.inputs examples
