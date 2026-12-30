from importlib.metadata import version

from modbus_connection.mock import MockModbusUnit

import thermia_genesis


def test_exposes_installed_version() -> None:
    assert thermia_genesis.__version__ == version("thermia-genesis")


def test_exports_what_the_integration_needs(mock_modbus_unit: MockModbusUnit) -> None:
    from thermia_genesis import GROUPS, SUBSYSTEMS, ThermiaGenesis, dump  # noqa: PLC0415

    assert {"GROUPS", "SUBSYSTEMS", "dump"} <= set(thermia_genesis.__all__)
    assert GROUPS == {
        "coil": "coils",
        "discrete": "discrete_inputs",
        "input": "input_registers",
        "holding": "holding_registers",
    }
    assert "heat_pump" in SUBSYSTEMS
    assert callable(dump)
    pump = ThermiaGenesis(mock_modbus_unit)
    assert all(hasattr(pump, name) for name in SUBSYSTEMS)
