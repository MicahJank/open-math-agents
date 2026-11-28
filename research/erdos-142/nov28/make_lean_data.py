"""Generate the closed Lean literals from witness.json. No proof search occurs here."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
witness = json.loads((root / "witness.json").read_text())
bound = 103000


def nat_list(name, values):
    # Short literal blocks avoid building an unnecessarily deep syntax tree.
    chunks = [values[i:i+32] for i in range(0, len(values), 32)]
    lists = ",\n".join("    [" + ",".join(map(str, chunk)) + "]" for chunk in chunks)
    return f"def {name} : List Nat := [\n{lists}\n  ].flatten\n"


def bit_mask(points):
    return hex(sum(1 << x for x in points))


data = ["import BridgeLogic\n\nnamespace EightDigitsBridge\n",
        "set_option maxRecDepth 200000\nset_option maxHeartbeats 0\n",
        nat_list("digits", witness["residues"]),
        nat_list("high", witness["high"]), nat_list("center", witness["center"]),
        f"def digitMask : Nat := {bit_mask([0] + witness['residues'])}\n"]
for name, key in (("high", "high"), ("center", "center")):
    data += [f"def {name}U : Nat := {bit_mask(witness[key])}\n",
             f"def {name}V : Nat := {bit_mask(bound-x for x in witness[key])}\n"]
data.append("end EightDigitsBridge\n")
(root / "BridgeData.lean").write_text("\n".join(data))
