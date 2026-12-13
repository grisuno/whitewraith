"""Volatility 3 plugin: scan process memory for CVM v2 modules (magic CVM\\x04).

Usage (once volatility3 is installed):
    vol -f dump.lime -r ww.rules --plugin-dirs rules/volatility wwcvmscan
"""

from __future__ import annotations

from typing import Generator, List, Tuple

from volatility3.framework import interfaces, renderers
from volatility3.framework.configuration import requirements
from volatility3.framework.renderers import format_hints, TreeGrid
from volatility3.framework.symbols import intermed
from volatility3.plugins.windows import pslist

MAGIC = b"CVM\x04"


class WWCvmScan(interfaces.plugins.PluginInterface):
    """Scan process address spaces for CVM v2 module magic."""

    _required_framework_version = (2, 0, 0)
    _version = (1, 0, 0)

    @classmethod
    def get_requirements(cls) -> List[interfaces.configuration.RequirementInterface]:
        return [
            requirements.ModuleRequirement(
                name="kernel",
                description="Windows kernel",
                architectures=["Intel64"],
            ),
            requirements.VersionRequirement(
                name="pslist", component=pslist.PsList, version=(3, 0, 0)
            ),
        ]

    def _scan_process(self, proc) -> Generator[Tuple[int, int, str], None, None]:
        layer_name = proc.add_process_layer()
        layer = self.context.layers[layer_name]
        chunk = 1 << 20
        overlap = len(MAGIC) - 1
        carried = b""
        for offset in range(0, layer.maximum_address, chunk):
            data = layer.read(offset, chunk, pad=True)
            blob = carried + data
            pos = blob.find(MAGIC)
            while pos >= 0:
                yield (proc.UniqueProcessId, offset + pos - len(carried), "CVM v2 module")
                pos = blob.find(MAGIC, pos + 1)
            carried = blob[-overlap:]

    def _generator(self):
        for proc in pslist.PsList.list_processes(
            context=self.context,
            layer_name=self.config["kernel"].layer_name,
            symbol_table=self.config["kernel"].symbol_table_name,
        ):
            try:
                for pid, addr, kind in self._scan_process(proc):
                    yield (0, (pid, format_hints.Hex(addr), kind))
            except Exception:
                continue

    def run(self):
        return renderers.TreeGrid(
            [("PID", int), ("Offset", format_hints.Hex), ("Kind", str)],
            self._generator(),
        )
