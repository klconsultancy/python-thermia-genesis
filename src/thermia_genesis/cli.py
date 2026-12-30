"""The ``thermia-genesis`` command: read a pump and write what it holds as JSON.

The command only reads; it never writes to the pump.
"""

import argparse
import asyncio
import json
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from modbus_connection.cli_helper import add_connection_args, connect_from_args
from modbus_connection.exceptions import ModbusError

from thermia_genesis._dump import dump
from thermia_genesis._pump import MAX_BLOCK_SIZE, MIN_BLOCK_SIZE


async def _dump_from_args(args: argparse.Namespace) -> dict[str, Any]:
    connection = await connect_from_args(args)
    try:
        return await dump(connection.for_unit(args.unit), max_block_size=args.max_block_size)
    finally:
        await connection.close()


def _block_size(text: str) -> int:
    """Parse ``--max-block-size``: an integer the library accepts."""
    msg = f"must be {MIN_BLOCK_SIZE}-{MAX_BLOCK_SIZE}"
    try:
        size = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(msg) from None
    if not MIN_BLOCK_SIZE <= size <= MAX_BLOCK_SIZE:
        raise argparse.ArgumentTypeError(msg)
    return size


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command; return the exit status."""
    parser = argparse.ArgumentParser(
        prog="thermia-genesis", description="Read a Thermia Genesis heat pump over Modbus."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    dump_parser = commands.add_parser(
        "dump", help="read every register and write JSON (for bug reports and test fixtures)"
    )
    add_connection_args(dump_parser)
    dump_parser.add_argument(
        "--unit", type=int, default=1, help="Modbus unit id (default: 1; ignored on TCP)"
    )
    dump_parser.add_argument(
        "--max-block-size",
        type=_block_size,
        default=MAX_BLOCK_SIZE,
        help=f"most addresses per read, {MIN_BLOCK_SIZE}-{MAX_BLOCK_SIZE} "
        f"(default: {MAX_BLOCK_SIZE}); lower it for a pump that fails on long reads",
    )
    dump_parser.add_argument(
        "-o", "--output", type=Path, default=None, help="write to this file instead of stdout"
    )
    args = parser.parse_args(argv)
    try:
        result = asyncio.run(_dump_from_args(args))
    except ModbusError as err:
        sys.stderr.write(f"thermia-genesis: {err}\n")
        return 1
    text = json.dumps(result, indent=2) + "\n"
    if args.output is None:
        sys.stdout.write(text)
    else:
        args.output.write_text(text, encoding="utf-8")
    # The dump is written either way; a space that failed is in it under "failed".
    return 1 if result["failed"] else 0
