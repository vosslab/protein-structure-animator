#!/usr/bin/env bash
# Run from the repository root. Preserve existing inputs, including changed deposits.
set -euo pipefail
mkdir -p output/inputs
while read -r digest filename; do
	if [[ ! -f "$filename" ]]; then
		curl --fail --location --proto '=https' --remove-on-error \
			"https://files.rcsb.org/download/${filename##*/}" -o "$filename"
	fi
done < examples/showcase/inputs.sha256
shasum -a 256 -c examples/showcase/inputs.sha256
