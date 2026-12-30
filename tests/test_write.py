"""The write API: writable fields and ``Subsystem.write``."""

import math
from typing import Any

import pytest
from modbus_connection.mock import MockModbusUnit, WriteEvent
from modbus_connection.model import enum, gauge, integer

from thermia_genesis.subsystem import (
    Between,
    Field,
    MemberOf,
    Subsystem,
    between,
    coil,
    discrete_input,
    holding_register,
    input_register,
    member_of,
)
from thermia_genesis.v17_1.enums import ImmersionHeater, OperationalMode
from thermia_genesis.v17_1.heat import Heat
from thermia_genesis.v17_1.heat_pump_unit import HeatPumpUnit


class Settings(Subsystem):
    """A subsystem with writable settings."""

    enable = coil(9, writable=True)
    set_point = holding_register(gauge(5, 0.01, writable=between(10, 40), unit="°C"))
    limit = holding_register(gauge(125, 0.1, writable=between(0, 3276.7), unit="kW"))
    mode = holding_register(enum(0, OperationalMode, writable=member_of(OperationalMode)))
    control = holding_register(integer(124, signed=False, writable=between(0, 3)))
    unchecked = holding_register(gauge(7, 0.1, writable=True))
    reading = holding_register(gauge(6, 0.01, unit="°C"))
    measured = input_register(gauge(12, 0.01, writable=True, unit="°C"))
    shown = input_register(gauge(13, 0.01, writable=between(10, 40), unit="°C"))
    alarm = discrete_input(4)


class MoreSettings(Settings):
    """A later firmware that extends the settings."""


async def test_write_encodes_the_value_into_its_register(mock_modbus_unit: MockModbusUnit) -> None:
    settings = Settings(mock_modbus_unit)

    await settings.write(Settings.set_point, 22.5)

    assert mock_modbus_unit.holding[5] == 2250


async def test_write_sets_a_coil(mock_modbus_unit: MockModbusUnit) -> None:
    mock_modbus_unit.coil[9] = False
    settings = Settings(mock_modbus_unit)

    await settings.write(Settings.enable, True)  # noqa: FBT003

    assert mock_modbus_unit.coil[9] is True


async def test_write_refuses_a_read_only_field(mock_modbus_unit: MockModbusUnit) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(AttributeError, match="read-only"):
        await settings.write(Settings.reading, 22.0)
    assert 6 not in mock_modbus_unit.holding


async def test_write_refuses_a_field_of_another_subsystem(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(
        AttributeError, match="Settings has no field enable_fixed_system_supply_set_point"
    ):
        await settings.write(Heat.enable_fixed_system_supply_set_point, True)  # noqa: FBT003


@pytest.mark.parametrize("value", [9.99, 40.01])
async def test_between_refuses_a_value_out_of_range(
    mock_modbus_unit: MockModbusUnit, value: float
) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(ValueError, match=r"set_point must be from 10 to 40, got"):
        await settings.write(Settings.set_point, value)
    assert 5 not in mock_modbus_unit.holding


@pytest.mark.parametrize(("value", "word"), [(10, 1000), (40, 4000)])
async def test_between_includes_its_bounds(
    mock_modbus_unit: MockModbusUnit, value: float, word: int
) -> None:
    settings = Settings(mock_modbus_unit)

    await settings.write(Settings.set_point, value)

    assert mock_modbus_unit.holding[5] == word


async def test_member_of_writes_a_member(mock_modbus_unit: MockModbusUnit) -> None:
    settings = Settings(mock_modbus_unit)

    await settings.write(Settings.mode, OperationalMode.STANDBY)

    assert mock_modbus_unit.holding[0] == 2


async def test_member_of_refuses_a_value_outside_the_enum(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(ValueError, match="mode must be one of OFF, STANDBY, ON_AUTO, got 7"):
        await settings.write(Settings.mode, 7)  # type: ignore[misc]
    assert 0 not in mock_modbus_unit.holding


def test_writable_tells_which_fields_can_be_written() -> None:
    assert Settings.set_point.writable
    assert Settings.enable.writable
    assert not Settings.reading.writable


def test_assigning_a_writable_field_points_to_write(mock_modbus_unit: MockModbusUnit) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(AttributeError, match=r"set_point can't be assigned; use await .*write"):
        settings.set_point = 22.0  # type: ignore[assignment]


async def test_write_refuses_a_value_its_register_cant_hold(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(ValueError, match=r"unchecked .*does not fit"):
        await settings.write(Settings.unchecked, 6553.6)
    assert 7 not in mock_modbus_unit.holding


@pytest.mark.parametrize("value", [math.nan, math.inf, -math.inf])
async def test_write_refuses_a_value_that_is_not_finite(
    mock_modbus_unit: MockModbusUnit, value: float
) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(ValueError, match="unchecked must be a finite number"):
        await settings.write(Settings.unchecked, value)


@pytest.mark.parametrize(
    ("field", "value", "resolution"),
    [
        (Settings.set_point, 21.555, "0.01"),
        (Settings.limit, 0.04, "0.1"),
        (Settings.control, 2.9, "1"),
    ],
)
async def test_write_refuses_a_value_finer_than_its_register(
    mock_modbus_unit: MockModbusUnit, field: Field[Any], value: float, resolution: str
) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(ValueError, match=f"must be a multiple of {resolution}, got {value}"):
        await settings.write(field, value)
    assert mock_modbus_unit.holding == {}


async def test_write_accepts_a_float_that_is_a_whole_multiple(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    settings = Settings(mock_modbus_unit)

    await settings.write(Settings.limit, 0.3)
    await settings.write(Settings.control, 2.0)  # type: ignore[misc]

    assert mock_modbus_unit.holding[125] == 3
    assert mock_modbus_unit.holding[124] == 2


async def test_write_refuses_a_bool_for_a_register(mock_modbus_unit: MockModbusUnit) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(TypeError, match="control takes a number, got True"):
        await settings.write(Settings.control, True)  # noqa: FBT003
    assert 124 not in mock_modbus_unit.holding


async def test_write_refuses_anything_but_a_bool_for_a_coil(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(TypeError, match="enable takes a bool, got 'false'"):
        await settings.write(Settings.enable, "false")  # type: ignore[misc]
    assert 9 not in mock_modbus_unit.coil


def test_input_register_is_never_writable() -> None:
    assert not Settings.measured.writable


async def test_write_sends_nothing_for_a_field_of_another_subsystem(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    writes: list[WriteEvent] = []
    mock_modbus_unit.on_write(writes.append)
    settings = Settings(mock_modbus_unit)

    with pytest.raises(AttributeError):
        await settings.write(Heat.comfort_wheel_setting, 22.0)
    assert writes == []


async def test_field_keeps_its_value_until_the_next_update(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    mock_modbus_unit.holding[5] = 2200
    settings = Settings(mock_modbus_unit)
    await settings.components["holding"].async_update()

    await settings.write(Settings.set_point, 21.5)
    assert settings.set_point == 22.0
    await settings.components["holding"].async_update()

    assert settings.set_point == 21.5


async def test_subclass_writes_a_field_it_inherits(mock_modbus_unit: MockModbusUnit) -> None:
    settings = MoreSettings(mock_modbus_unit)

    await settings.write(MoreSettings.set_point, 22.5)

    assert mock_modbus_unit.holding[5] == 2250


@pytest.mark.parametrize(("field", "value"), [(Settings.limit, 1e308), (Settings.control, 10**400)])
async def test_write_refuses_a_value_too_big_to_check(
    mock_modbus_unit: MockModbusUnit, field: Field[Any], value: float
) -> None:
    settings = Settings(mock_modbus_unit)

    with pytest.raises(ValueError, match=rf"{field.name} "):
        await settings.write(field, value)
    assert mock_modbus_unit.holding == {}


async def test_between_says_its_range_with_negative_bounds(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    class Limits(Subsystem):
        low_alarm = holding_register(gauge(68, 0.01, writable=between(-15, -5), unit="°C"))

    limits = Limits(mock_modbus_unit)

    with pytest.raises(ValueError, match=r"low_alarm must be from -15 to -5, got -20"):
        await limits.write(Limits.low_alarm, -20)


def test_a_range_validator_says_its_bounds() -> None:
    assert Settings.set_point.validator == Between(10, 40)
    assert (Settings.set_point.validator.low, Settings.set_point.validator.high) == (10, 40)


def test_a_member_validator_says_its_enum() -> None:
    assert Settings.mode.validator == MemberOf(OperationalMode)
    assert Settings.mode.validator.enum is OperationalMode


@pytest.mark.parametrize("field", [Settings.enable, Settings.unchecked, Settings.reading])
def test_a_field_without_a_validator_has_none(field: Field[Any]) -> None:
    assert field.validator is None


@pytest.mark.parametrize(
    ("field", "resolution"),
    [(Settings.set_point, 0.01), (Settings.limit, 0.1), (Settings.control, 1), (Settings.mode, 1)],
)
def test_a_register_says_its_resolution(field: Field[Any], resolution: float) -> None:
    assert field.resolution == resolution


@pytest.mark.parametrize("field", [Settings.enable, Settings.alarm])
def test_a_bit_has_no_resolution(field: Field[Any]) -> None:
    assert field.resolution is None


def test_a_field_that_cannot_be_written_has_no_validator() -> None:
    # An input register is never writable, whatever its declaration says.
    assert Settings.shown.validator is None


def test_between_refuses_bounds_the_wrong_way_round() -> None:
    with pytest.raises(ValueError, match="low 40 is above high 10"):
        between(40, 10)


async def test_write_sets_the_immersion_heater_and_refuses_an_unknown_value(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    unit = HeatPumpUnit(mock_modbus_unit)

    await unit.write(HeatPumpUnit.enabled_immersion_heater, ImmersionHeater.INTERNAL)
    with pytest.raises(ValueError, match="enabled_immersion_heater"):
        await unit.write(HeatPumpUnit.enabled_immersion_heater, 1)  # type: ignore[misc]

    assert mock_modbus_unit.holding[321] == 2


@pytest.mark.parametrize(
    ("field", "value", "expected"),
    [
        (Settings.set_point, 21.554, 21.55),
        (Settings.set_point, 21.556, 21.56),
        (Settings.limit, 0.04, 0.0),
        (Settings.limit, 0.26, 0.3),
        (Settings.control, 2.9, 3),
        (Settings.control, -0.4, 0),
    ],
)
def test_round_snaps_a_value_to_the_register_step(
    field: Field[Any], value: float, expected: float
) -> None:
    rounded = field.round(value)

    assert rounded == expected
    field.check(rounded)


@pytest.mark.parametrize("value", [0.0, 0.1 + 0.2, 21.349999, 1e6 / 3, -7.77, 31.4159])
@pytest.mark.parametrize("field", [Settings.set_point, Settings.limit, Settings.control])
def test_round_always_gives_a_value_check_accepts(field: Field[Any], value: float) -> None:
    field.check(field.round(value))


def test_round_keeps_the_offset_of_the_register() -> None:
    offset = Field("holding", gauge(1, 0.5, offset=0.25, writable=True))

    assert offset.round(10.4) == 10.25
    offset.check(offset.round(10.4))


@pytest.mark.parametrize("value", [math.nan, math.inf])
def test_round_refuses_a_value_that_is_not_finite(value: float) -> None:
    with pytest.raises(ValueError, match="must be a finite number"):
        Settings.set_point.round(value)


def test_round_refuses_a_bool_and_a_coil() -> None:
    with pytest.raises(TypeError, match="control takes a number, got True"):
        Settings.control.round(True)  # noqa: FBT003
    with pytest.raises(TypeError, match="enable takes a number, got False"):
        Settings.enable.round(False)  # noqa: FBT003


def test_round_refuses_a_discrete_input() -> None:
    with pytest.raises(TypeError, match=r"alarm takes a number, got 0\.7"):
        Settings.alarm.round(0.7)


@pytest.mark.parametrize("value", [1e307, 10**400])
def test_round_turns_a_value_too_big_to_round_into_a_value_error(value: float) -> None:
    with pytest.raises(ValueError, match="too big"):
        Settings.set_point.round(value)


@pytest.mark.parametrize(
    ("field", "value", "kind"),
    [
        (Settings.control, 2.9, int),
        (Settings.set_point, 21.554, float),
        (Settings.limit, 0.26, float),
    ],
)
def test_round_gives_an_int_for_a_whole_number_register(
    field: Field[Any], value: float, kind: type
) -> None:
    # A register of whole numbers gets an int, not a float that happens to be whole.
    assert type(field.round(value)) is kind
