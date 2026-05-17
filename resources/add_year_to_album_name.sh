#!/bin/zsh
# Change metadata from specified files: modify album name to name of parent dir
# Example usage:
# $ ./add_year_to_album_name.sh .


set -euo pipefail

# Change the current directory to the one specified in the argument
cd $1

# Set the search pattern for finding files to be modified
pattern="**/*.m4a"

for filepath in $~pattern
do
    echo "Editing $filepath..."
    albumname="$(basename "$(dirname "$filepath")")"

    if [ $albumname = '.' ]; then
        echo "Could not infer album name. Perhaps you set the working directory to an album folder, instead of a parent folder containing album folders. Exiting."
        exit 1
    fi

    # echo "Album name is $albumname"

    exiftool -album="$albumname" -overwrite_original "$filepath"
done

