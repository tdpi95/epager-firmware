"""Reference board rules for the paired-phone messages (protocol.md section 5, Paired phones, since 0.19.0):
BONDS_LIST, BOND_FORGET and BOND_SET_NAME, applied after the codec has validated the message.

The model holds what the platform knows (the bond ids in its order, the bond on the link) and what the board
stores (the names). Used by tools/codegen/vectors.py for bonds.json; the C core with the host harness's fake
bond list must give byte-identical answers.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Board:
    bonds: list[int]                  # bond ids, in the platform's order
    this_phone: int | None            # the bond on the link (None: the link has no bond)
    has_bonds: bool = True            # the bonds feature
    names: dict[int, str] = field(default_factory=dict)
    link: bool = True                 # false once the board ended the link
    stores: int = 0                   # writes of the name table

    def _set_names(self, names: dict[int, str]) -> None:
        if names != self.names:
            self.names = names
            self.stores += 1

    def handle(self, msg: dict) -> dict:
        """The response fields to a decoded request."""
        t, f = msg["type"], msg["fields"]
        if not self.has_bonds:
            return {"status": "UNSUPPORTED"}
        if t == "BONDS_LIST":
            entries: list[dict[str, Any]] = []
            for bid in self.bonds:
                e: dict[str, Any] = {"id": bid}
                if self.names.get(bid):
                    e["name"] = self.names[bid]
                if bid == self.this_phone:
                    e["this_phone"] = True
                entries.append(e)
            return {"status": "OK", "bond": entries} if entries else {"status": "OK"}
        if t == "BOND_SET_NAME":
            if self.this_phone is None or self.this_phone not in self.bonds:
                return {"status": "NOT_FOUND"}
            names = dict(self.names)
            if f["name"]:
                names[self.this_phone] = f["name"]
            else:
                names.pop(self.this_phone, None)
            self._set_names(names)
            return {"status": "OK"}
        if t == "BOND_FORGET":
            bid = f["id"]
            if bid not in self.bonds:
                return {"status": "NOT_FOUND"}
            self.bonds = [b for b in self.bonds if b != bid]
            self._set_names({k: v for k, v in self.names.items() if k != bid})
            if bid == self.this_phone:
                self.this_phone = None
                self.link = False  # after the response
            return {"status": "OK"}
        raise ValueError(t)

    def platform_forget(self, bid: int) -> None:
        """The board lost a bond by itself (its own settings, a fourth phone replacing the oldest): the name goes."""
        self.bonds = [b for b in self.bonds if b != bid]
        if bid == self.this_phone:
            self.this_phone = None
            self.link = False
        self._set_names({k: v for k, v in self.names.items() if k != bid})

    def platform_add(self, bid: int) -> None:
        """A phone bonded (its old name, if it had one under this id, was erased with the old bond)."""
        if bid not in self.bonds:
            self.bonds.append(bid)
