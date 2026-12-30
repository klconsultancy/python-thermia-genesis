"""Read every register a pump has and return it as JSON-ready data."""

from enum import Enum, Flag
from typing import Any

from modbus_connection import ModbusUnit
from modbus_connection.exceptions import ModbusConnectionError, ModbusError, ModbusTimeoutError

from thermia_genesis._pump import (
    ENABLE_COILS,
    GROUPS,
    MAX_BLOCK_SIZE,
    OPTIONAL_PARTS,
    SUBSYSTEMS,
    ThermiaGenesis,
    read_enable_coil,
)


def _json_value(value: object) -> object:
    """Convert a decoded value to JSON: a flag to its member names, an enum to its name."""
    if isinstance(value, Flag):
        return [member.name for member in value]
    if isinstance(value, Enum):
        return value.name
    return value


async def dump(unit: ModbusUnit, *, max_block_size: int = MAX_BLOCK_SIZE) -> dict[str, Any]:
    """Read every register the pump has and return it raw and decoded.

    A register space whose read fails is left out and listed under ``failed``, keyed like
    ``registers``. A lost connection or a timeout propagates.
    """
    pump = ThermiaGenesis(unit, max_block_size=max_block_size)
    await pump.async_ensure_setup()
    raw: dict[str, dict[int, int | bool]] = {}
    failed: dict[str, str] = {}
    for space, name in GROUPS.items():
        try:
            registers = await getattr(pump, name).async_read_raw(notify=False)
        except (ModbusConnectionError, ModbusTimeoutError):
            raise
        except ModbusError as err:
            failed[space] = str(err)
            continue
        for read_space, by_address in registers.items():
            raw.setdefault(read_space, {}).update(by_address)
    # The Enable coils of absent parts too, so a fixture answers them as the pump does.
    coils = raw.setdefault("coil", {})
    for address in ENABLE_COILS:
        if address not in coils and (enabled := await read_enable_coil(unit, address)) is not None:
            coils[address] = enabled
    values: dict[str, dict[str, object]] = {}
    for name in SUBSYSTEMS:
        subsystem = getattr(pump, name)
        if subsystem is None:
            continue
        values[name] = {
            field: _json_value(getattr(subsystem, field))
            for component in subsystem.components.values()
            for field in component.declared_fields
        }
    firmware = pump.firmware_version
    return {
        "firmware": None if firmware is None else str(firmware),
        "parts": {name: getattr(pump, name) is not None for name in OPTIONAL_PARTS},
        "registers": {
            space: {str(address): registers[address] for address in sorted(registers)}
            for space, registers in raw.items()
        },
        "values": values,
        "failed": failed,
    }
