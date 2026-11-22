import os

import pytest

import pythondata_cpu_cva6 as cva6


def test_data_location_exists():
    assert os.path.isdir(cva6.data_location)


def test_versions_are_consistent():
    assert cva6.version_tuple == (0, 0, 122)
    assert cva6.data_version_tuple == (0, 0, 10)
    assert cva6.tool_version_tuple == (0, 0, 112)


@pytest.mark.parametrize("path", [
    "core/ariane.sv",
    "core/alu.sv",
    "core/include/ariane_pkg.sv",
    "src_files.yml",
])
def test_data_file_found(path):
    assert os.path.isfile(cva6.data_file(path))


def test_data_file_missing_raises_ioerror():
    with pytest.raises(IOError, match="nope.sv"):
        cva6.data_file("nope.sv")


def test_no_build_artifacts_shipped():
    for root, dirs, _ in os.walk(cva6.data_location):
        assert "verilator_work" not in dirs
        assert "obj_dir" not in dirs
