#!/bin/bash

set -euo pipefail

IMAGE=go60-zmk-config-docker
BRANCH="${1:-v26.09}" # same ZMK tag as .github/workflows/build.yml

docker build -t "$IMAGE" .
docker run --rm -v "$PWD:/config" -e UID="$(id -u)" -e GID="$(id -g)" -e BRANCH="$BRANCH" "$IMAGE"

# Layer images that match this firmware, in imgs_layers/.
"$(dirname "$0")/scripts/draw-layers.sh"
