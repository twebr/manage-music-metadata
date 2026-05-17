"""This script renames the album metadata field to the parent folder of the file"""

import logging
import time
from pathlib import Path

import click
from tqdm import tqdm
from tqdm.contrib.logging import logging_redirect_tqdm

from util.logger import logger

CACHE_FILE_PATH = "cache.txt"


def get_cached_tracks() -> list[Path]:
    """Get a list of tracks that have already been processed."""
    with open(CACHE_FILE_PATH, "r") as cache_file:
        lines = [Path(line.rstrip()) for line in cache_file]
    return lines


def process_track(track_path: Path) -> None:
    """Process a track, that is, modify the metadata of the provided track."""
    logger.warning(f"pretending to process {track_path}...")
    pass


def add_track_to_cache(relative_track_path: Path) -> None:
    """Add a processed track to the list of cached tracks."""
    with open(CACHE_FILE_PATH, "a") as cache_file:
        cache_file.write(f"{relative_track_path}\n")


def get_tracks(input_directory: Path, pattern: str) -> list[Path]:
    """Get an iterator over the tracks to process from a source directory."""
    return list(input_directory.glob(pattern))


def get_relative_path(path: Path, base_path: Path) -> Path:
    """Get the path part relative to the provided base path."""
    return path.relative_to(base_path)


@click.command()
@click.option(
    "-i",
    "--input",
    "input_directory",
    help="The input directory to process.",
    type=click.Path(exists=True, file_okay=False, dir_okay=True, path_type=Path),
    required=True,
)
@click.option(
    "--pattern",
    type=str,
    help="The globbing pattern to use when searching for files",
    default="**/*.m4a",
)
@click.option(
    "-n", "--no-cache", is_flag=True, help="Disregard the cache and process all files"
)
@click.option(
    "-p", "--pretend", is_flag=True, help="Do not actually write metadata tags to files"
)
def main(input_directory: Path, pattern: str, no_cache: bool, pretend: bool):

    cached_tracks = get_cached_tracks()

    for track_path in tqdm(get_tracks(input_directory, pattern), colour="GREEN"):
        # Get the track path relative to the input directory
        # The cache makes use of relative track paths for matching; this ensures that moving the music library
        # does not invalidate the cache.
        relative_track_path = track_path.relative_to(input_directory)

        # Skip the track if we find it in cache, and we haven't specified to bypass cache
        if relative_track_path in cached_tracks and not no_cache:
            logger.info(f"Skipping {relative_track_path} (found in cache).")
            time.sleep(0.1)
            continue

        if not pretend:
            try:
                process_track(track_path)
                add_track_to_cache(relative_track_path)
                logger.info(f"Successfully modified metadata for {relative_track_path}")
            except:
                logger.error(f"An error occurred processing {relative_track_path}")
                continue
        time.sleep(0.1)

    pass


if __name__ == "__main__":
    # logging.basicConfig(level=logging.INFO)
    # Redirect logger to TQDM output
    # with logging_redirect_tqdm():
    main()
