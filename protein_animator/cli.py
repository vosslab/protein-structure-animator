"""Common arguments for standalone animation builders."""

import argparse
import pathlib


def renderer(description: str, option: str = '--illustrate') -> pathlib.Path:
	parser = argparse.ArgumentParser(description=description)
	parser.add_argument(option, dest='binary', type=pathlib.Path, required=True)
	binary = parser.parse_args().binary.resolve()
	if not binary.is_file():
		parser.error(f'Cannot find the native renderer at {binary}')
	return binary
