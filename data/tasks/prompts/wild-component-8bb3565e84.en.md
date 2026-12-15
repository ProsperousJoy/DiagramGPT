Model the following as a UML component diagram.

## Structure of the codebase

Main library `libhyperon.rlib` is written in Rust language, it contains core
API which can be used from other Rust projects. Source code of the library is
divided on three crates located under [./hyperon-common](./hyperon-common),
[./hyperon-atom](./hyperon-atom) and [./lib](./lib) directories. It is a plain
Rust project which can be built and tested using Cargo tool.

[./hyperon-common](./hyperon-common) crate contains different utility
different collection and reference implementations.
[./hyperon-atom](./hyperon-atom) crate contains core API which can be imported by
third-party built-in modules providers. [./lib](./lib) crate contains MeTTa
atomspace and interpreter implementations.

In order to provide API for platforms and languages other than Rust there is a
C API export library `libhyperonc`. Source code of the library is located under
[./c](./c) directory. The library contains Rust C API bindings and depends on
`libhyperon.rlib` library. Native library is compiled using Cargo, C headers
are generated using cbindgen tool.

Source code of the Python integration library is located under
[./python](./python) directory. It contains two main parts. First part is a
native Python library `libhyperonpy` which is written using
[pybind11](https://github.com/pybind/pybind11), it converts Python API calls
into C API calls and vice versa. Second part is a Python library `hyperon`
which uses `libhyperonpy` as a proxy for a C API calls.

All components which depend on `libhyperonc` are built using
[CMake](https://cmake.org/) build tool in order to manage dependencies
automatically.

The diagram below demonstrates main components and dependencies between them:
