#!/bin/bash
set -e

VERSION=3.8.1
ARCHIVE=libaom-${VERSION}.tar.gz
URL=https://storage.googleapis.com/aom-releases/${ARCHIVE}
SRC_DIR=aom-${VERSION}

cd source

if [ ! -f "$ARCHIVE" ]; then
    echo "⬇️  Downloading $ARCHIVE from official storage"
    wget "$URL"
else
    echo "✅ Archive already exists: $ARCHIVE"
fi

if [ -d "$SRC_DIR" ]; then
    echo "🧹 Removing existing source directory: $SRC_DIR"
    rm -rf "$SRC_DIR"
fi

echo "📦 Extracting $ARCHIVE"
tar -xf "$ARCHIVE"
mv "libaom-${VERSION}" "$SRC_DIR"

echo "✅ libaom source is ready in: $SRC_DIR"

