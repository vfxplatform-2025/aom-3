# -*- coding: utf-8 -*-
name = "aom"
version = "3.8.1"

description = "AV1 codec library (libaom)"

build_requires = ["cmake-3.26.5", "gcc-11.5.0"]

variants = []

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib64")
    env.PKG_CONFIG_PATH.prepend("{root}/lib64/pkgconfig")
