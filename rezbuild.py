# -*- coding: utf-8 -*-
import os, sys, shutil, subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True)

def clean_build_dir(build_path):
    if os.path.exists(build_path):
        print(f"🧹 Cleaning build directory (preserving .rxt/.json): {build_path}")
        for item in os.listdir(build_path):
            if item.endswith(".rxt") or item.endswith(".json"):
                print(f"🔒 Preserving {item}")
                continue
            p = os.path.join(build_path, item)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)

def clean_install_dir(install_path):
    if os.path.exists(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path)

def ensure_source(version, source_path):
    src = os.path.join(source_path, "source", f"aom-{version}")
    if not os.path.isdir(src):
        print("🔁 Source missing. Running get_source.sh...")
        run_cmd(f"bash get_source.sh", cwd=source_path)
    else:
        print(f"✅ Source present: {src}")
    return src

def copy_license(src, install_root):
    for fname in ("LICENSE", "COPYING"):
        p = os.path.join(src, fname)
        if os.path.isfile(p):
            dst = os.path.join(install_root, "LICENSE")
            print(f"📄 Copying {fname} → {dst}")
            shutil.copy(p, dst)
            break

def copy_package_py(source_path, install_path):
    src = os.path.join(source_path, "package.py")
    dst = os.path.join(install_path, "package.py")
    print(f"📄 Copying package.py → {dst}")
    shutil.copy(src, dst)

def write_build_marker(build_path):
    marker = os.path.join(build_path, "build.rxt")
    print(f"📝 Touching build marker: {marker}")
    open(marker, "a").close()

def build(source_path, build_path, install_path, targets):
    version       = os.environ.get("REZ_BUILD_PROJECT_VERSION", "3.8.1")
    src           = ensure_source(version, source_path)
    install_root  = f"/core/Linux/APPZ/packages/aom/{version}" if "install" in targets else install_path
    build_subdir  = os.path.join(build_path, "aom-build")

    clean_build_dir(build_path)
    if "install" in targets:
        clean_install_dir(install_root)

    os.makedirs(build_subdir, exist_ok=True)

    # Configure & build
    cmake_cmd = (
        f"cmake {src} "
        f"-DCMAKE_INSTALL_PREFIX={install_root} "
        "-DENABLE_SHARED=ON -DENABLE_TESTS=OFF -DENABLE_DOCS=OFF "
        "-DCMAKE_POSITION_INDEPENDENT_CODE=ON -DCMAKE_BUILD_TYPE=Release"
    )
    run_cmd(cmake_cmd, cwd=build_subdir)
    run_cmd("make -j$(nproc)", cwd=build_subdir)

    if "install" in targets:
        run_cmd("make install", cwd=build_subdir)
        copy_license(src, install_root)
        copy_package_py(source_path, install_root)

    # variant.json & build marker
    write_build_marker(build_path)
    print("✅ AOM (libaom) build completed.")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )

