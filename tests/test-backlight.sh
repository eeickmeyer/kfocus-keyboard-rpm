#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
    echo "Usage: KDIR=/path/to/kernel/build sh $0 PATH_TO_UPSTREAM_SOURCE" >&2
    exit 2
fi

source_dir=$(CDPATH= cd -- "$1" && pwd)
kernel_build=${KDIR:-/lib/modules/$(uname -r)/build}

if [ ! -d "$kernel_build" ]; then
    echo "Kernel build directory not found: $kernel_build" >&2
    exit 1
fi

make -C "$kernel_build" M="$source_dir" modules
