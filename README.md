<div align="center">

# LiteX CVA6

**Fixed integration of the CVA6 RISC-V CPU into the LiteX SoC generator**

![Language](https://img.shields.io/badge/Python-16171C?logo=python)
![Language](https://img.shields.io/badge/SystemVerilog-16171C)
![CPU](https://img.shields.io/badge/CPU-CVA6-16171C)
![Library](https://img.shields.io/badge/LiteX-16171C)
[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-16171C)](LICENSE)

</div>

---

LiteX CVA6 is a fixed version of the existing `pythondata-cpu-cva6` package, which provides the CVA6 SystemVerilog sources to LiteX.

The original package could not be used as is to generate a LiteX SoC. This repository contains the corrected sources, packaged under the same `pythondata_cpu_cva6` name, so LiteX picks it up without any change. Most of the integration work was done by the team in charge of the CPU integration in LiteX.

### LITEX SIMULATION (CVA6)

<img width="435" alt="Demo" src="https://user-images.githubusercontent.com/48086737/218577012-4533dbf2-bd4c-4f00-92cf-130594f23355.png">

## Features

**Package**
- CVA6 SystemVerilog sources shipped as Python package data, ready for LiteX
- Same import name as the original package (`pythondata_cpu_cva6`), a drop-in replacement
- Build artifacts (Verilator output) are no longer part of the repository

**Python API**
- `data_location`: absolute path of the SystemVerilog sources
- `data_file(path)`: absolute path of a file inside the sources, raises `IOError` if it does not exist
- `version_str`, `data_version_str`, `data_git_hash`: version information used by LiteX

## Usage

Clone the project into your LiteX installation's root folder and install it in editable mode.

```console
git clone https://github.com/adamhlt/LiteX-CVA6.git pythondata-cpu-cva6
python3 -m pip install --editable pythondata-cpu-cva6
```

You can now run the LiteX simulation with the CVA6 CPU.

```console
litex_sim --cpu-type=cva6
```

> **Note**
> If the original `pythondata-cpu-cva6` package is already installed, uninstall it first so LiteX uses this version.

## Tested with

The simulation boots the LiteX BIOS on CVA6 and reaches the `litex>` prompt with the following setup (Ubuntu on WSL 2).

| Tool | Version |
| --- | --- |
| LiteX | 2022.08 (installed with `litex_setup.py --init --install --tag=2022.08`) |
| Verilator | 5.052 |
| RISC-V GCC | `riscv64-unknown-elf-gcc` 10.2.0 |
| Python | 3.10 |

> **Note**
> The 2022.08 installer does not pin every dependency, so three of them must be set by hand:
> - `pythondata-software-picolibc` at commit `393d106` (picolibc 1.7.7), newer versions no longer provide `newlib/libc.a`
> - `migen` at its September 2022 state
> - `meson==0.64.1`, LiteX 2022.08 rejects Meson 1.x because of a faulty version check

Recent LiteX versions expect a newer CVA6 layout (`core/Flist.cva6`) and are not compatible with this repository.

## Tests

The tests check that the package is importable and that the SystemVerilog sources are found.

```console
python3 -m pip install pytest
python3 -m pytest
```

They also run on every push with GitHub Actions.

## Credits

- [LiteX](https://github.com/enjoy-digital/litex): very powerful SoC generator.
- [Original repository](https://github.com/litex-hub/pythondata-cpu-cva6): initial integration of CVA6 into LiteX.
- [CVA6](https://github.com/openhwgroup/cva6): official repository of the CVA6 CPU.

## License

This project is licensed under the [GNU GPLv3](LICENSE). The CVA6 sources keep their own licenses, see the `LICENSE*` files in `pythondata_cpu_cva6/system_verilog`.
