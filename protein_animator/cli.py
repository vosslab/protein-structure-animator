"""Common arguments for standalone animation builders."""

import argparse
import pathlib


def renderer(description: str) -> pathlib.Path:
	parser = argparse.ArgumentParser(description=description)
	parser.add_argument('--illustrate', type=pathlib.Path, required=True)
	binary = parser.parse_args().illustrate.resolve()
	if not binary.is_file():
		parser.error(f'Cannot find the native renderer at {binary}')
	return binary
