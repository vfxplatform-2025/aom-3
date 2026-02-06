# aom 3.8.1 (Major v3)

VFX Platform 2025 compatible build package for aom.

## Package Information

- **Package Name**: aom
- **Version**: 3.8.1
- **Major Version**: 3
- **Repository**: vfxplatform-2025/aom-3
- **Description**: AV1 codec library (libaom)

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
aom/
├── 3.8.1/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/aom/3.8.1`

## Version Strategy

This repository contains **Major Version 3** of aom. Different major versions are maintained in separate repositories:

- Major v3: `vfxplatform-2025/aom-3`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
