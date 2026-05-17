"""This script renames the album metadata field to the parent folder of the file"""

from pathlib import Path

import click
import music_tag
from tqdm import tqdm

from util.logger import logger

CACHE_FILE_PATH = Path("cache.txt")


def get_cached_tracks() -> list[Path]:
    """Get a list of tracks that have already been processed."""

    if not CACHE_FILE_PATH.exists():
        CACHE_FILE_PATH.touch()

    with open(CACHE_FILE_PATH, "r") as cache_file:
        lines = [Path(line.rstrip()) for line in cache_file]
    return lines


def process_track(track_path: Path) -> None:
    """Process a track, that is, modify the metadata of the provided track."""
    f = music_tag.load_file(track_path)
    f["album"] = track_path.parent.name
    f.save()


def add_track_to_cache(relative_track_path: Path) -> None:
    """Add a processed track to the list of cached tracks."""
    with open(CACHE_FILE_PATH, "a") as cache_file:
        cache_file.write(f"{relative_track_path}\n")


def get_tracks(input_directory: Path, pattern: str) -> list[Path]:
    """Get a list of tracks to process from a given input directory."""
    return list(input_directory.glob(pattern))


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
            logger.info(f"Skipping '{relative_track_path}' (found in cache).")
            continue

        if pretend:
            logger.info(f"Pretending to process '{relative_track_path}'.")
        else:
            try:
                process_track(track_path)
                add_track_to_cache(relative_track_path)
                logger.info(
                    f"Successfully modified metadata for '{relative_track_path}'"
                )
            except Exception as e:
                logger.error(
                    f"An error occurred processing '{relative_track_path}': {e}"
                )
                continue

    pass


if __name__ == "__main__":
    # logging.basicConfig(level=logging.INFO)
    # Redirect logger to TQDM output
    # with logging_redirect_tqdm():
    main()
