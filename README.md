# manage-music-metadata

Collection of Python scripts for managing the metadata of my music collection.

*I built these scripts for me, but you can have them too.*
Note that the documentation of this repository is very minimal, as I wrote them solely for my own usage.

## Installation

```shell
poetry install
```

## Documentation

### `rename_album_to_parent_folder.py`

As the name implies, this script tries to rename the album tag to the name of the parent folder in which the music file resides.

From the virtual environment, run

```shell
python rename_album_to_parent_folder.py
```

The script is self-documenting; use

```shell
python rename_album_to_parent_folder.py --help
```

to see all options.

### 'Resources' directory

Here I collect some other resources that may be of interest.

- The zsh script `rename_album_to_parent_folder.sh` essentially tries to do the same thing as its Python counterpart. This script is less advanced (no caching) and expects `exiftool` to be present on your $PATH. 
