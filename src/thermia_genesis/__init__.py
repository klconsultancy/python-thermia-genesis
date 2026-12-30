"""Async library for Thermia heat pumps on the Genesis platform via Modbus."""

from importlib.metadata import version

from thermia_genesis._dump import dump
from thermia_genesis._pump import GROUPS, SUBSYSTEMS, ThermiaGenesis
from thermia_genesis.firmware import FirmwareVersion

__all__ = [
    "GROUPS",
    "SUBSYSTEMS",
    "FirmwareVersion",
    "ThermiaGenesis",
    "__version__",
    "dump",
]

__version__ = version("thermia-genesis")
