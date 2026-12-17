"""Replay the seven exchange records and the suit protocol from this directory, offline."""

import json
import subprocess
from collections.abc import Iterable, Iterator
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path
from typing import Any, TypeVar

T = TypeVar("T")
Reply = tuple[str, list[Any], Any]

if not __debug__:
    raise RuntimeError("Run with verification assertions enabled")
records_path = Path(__file__).resolve().parent
source_manifest = records_path / "case-locators.json"
manifest = json.loads(source_manifest.read_bytes())
decode_hex = bytes.fromhex


def hexbytes(value: str) -> bytes:
    return decode_hex(value.removeprefix("0x"))


def u256(value: int) -> bytes:
    return value.to_bytes(32, "big")


def integer(value: bytes) -> int:
    return int.from_bytes(value, "big")


def keccak(value: bytes) -> bytes:
    return subprocess.run(
        ["openssl", "dgst", "-KECCAK-256", "-binary"], input=value, capture_output=True, check=True
    ).stdout


def call_selector(signature: str) -> str:
    return "0x" + keccak(signature.encode()).hex()[:8]


def word(data: bytes, start: int) -> int:
    assert start >= 0 and start + 32 <= len(data)
    return integer(data[start : start + 32])


def data_slice(data: bytes, start: int) -> bytes:
    size = word(data, start)
    raw = data[start + 32 : start + 32 + size]
    assert len(raw) == size
    return raw


def load(name: str) -> Any:
    raw = (records_path / name).read_bytes()
    assert sha256(raw).hexdigest() == manifest["package_checksum"][name]
    return json.loads(raw)


def iso(unix: int) -> str:
    return datetime.fromtimestamp(unix, UTC).isoformat()


def outcome_positions(condition: str, collateral: str) -> list[dict[str, int | str]]:
    """Derive the two top-level BN254 collection and collateral-specific position IDs."""
    prime = 21888242871839275222246405745257275088696311157297823662689037894645226208583
    result: list[dict[str, int | str]] = []
    for bitmask in (1, 2):
        seed = keccak(hexbytes(condition) + u256(bitmask))
        x = integer(seed)
        sign = x >> 255
        while True:
            x = (x + 1) % prime
            y_squared = (pow(x, 3, prime) + 3) % prime
            if y_squared == 0 or pow(y_squared, (prime - 1) // 2, prime) == 1:
                break
        collection = u256(x | sign << 254)
        position_hash = keccak(hexbytes(collateral) + collection)
        result.append(
            dict(
                slot=bitmask.bit_length() - 1,
                mask=bitmask,
                seed="0x" + seed.hex(),
                collection="0x" + collection.hex(),
                position_hash="0x" + position_hash.hex(),
                token_id=str(integer(position_hash)),
            )
        )
    return result


def unpack_rpc(items: list[dict[str, Any]]) -> Iterator[Reply]:
    """Verify each response body before matching an RPC reply with its request."""
    for item in items:
        digest = item.get("response_sha256") or item["sha256"]
        assert sha256(item["response"].encode()).hexdigest() == digest
        if item.get("http_status", item.get("status")) == 200:
            request = item["request"]
            answer = json.loads(item["response"])
            assert request["id"] == answer["id"]
            yield request["method"], request["params"], answer["result"]


def one(items: Iterable[T]) -> T:
    values = list(items)
    assert len(values) == 1, values
    return values[0]


def eth_call(
    series: list[Reply], block: str, target: str, signature: str, arguments: str = ""
) -> str:
    """Read the unique call with the given block, address, selector and arguments."""
    data = call_selector(signature) + arguments
    response = one(
        ret
        for m, p, ret in series
        if m == "eth_call"
        and p[0]["to"].lower() == target.lower()
        and p[0]["data"].lower() == data
        and p[1] == block
    )

    assert isinstance(response, str)
    return response


expected = {
    "KXCAGOVPRIMARY1ST-26JUN02-1ST-SHIL": ["Kalshi", "no", 0.0],
    "825460": ["Gamma", "Yes", 1.0],
    "KXKHAMENEIOUT-AKHA-26JUL01": ["Kalshi", "scalar", 0.45],
    "661699": ["Gamma", "Yes", 1.0],
    "546814": ["Gamma", "No", 0.0],
    "521607": ["Gamma", "Yes", 1.0],
    "532897": ["Gamma", "Yes", 1.0],
}
market_by_id = {}
reproduced = {}
for mr in manifest["records"]:
    record = load(mr["october_file"])
    market_id = mr["stable_id"]
    if mr["json_pointer"] == "$.market":
        market = record["market"]
        assert market["ticker"] == market_id and market["status"] == "finalized"
        result = market["result"]
        amount = float(market["settlement_value_dollars"]) / float(market["notional_value_dollars"])
        assert 0 <= amount <= 1 and (result == "scalar" or amount == float(result == "yes"))
        reproduced[market_id] = ["Kalshi", result, amount]
    else:
        market = (
            record
            if mr["json_pointer"] == "$"
            else one(m for event in record for m in event["markets"] if m.get("id") == market_id)
        )
        assert (
            market["id"] == market_id
            and market["closed"] is True
            and market["umaResolutionStatus"] == "resolved"
        )
        labels = json.loads(market["outcomes"])
        amounts = list(map(float, json.loads(market["outcomePrices"])))
        assert sorted(amounts) == [0.0, 1.0] and sorted(labels) == ["No", "Yes"]
        reproduced[market_id] = ["Gamma", labels[amounts.index(1.0)], amounts[labels.index("Yes")]]
    market_by_id[market_id] = market
assert reproduced == expected
assert keccak(b"").hex() == "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470"
suit = market_by_id["546814"]
assert suit["negRisk"] is False
base_records = load("suit-protocol-responses.json")
update_records = load("suit-creator-update-responses.json")
rpc = list(unpack_rpc(base_records))
update_rpc = list(unpack_rpc(update_records))
chain = one(r for m, p, r in rpc if m == "eth_chainId" and p == [])
assert int(chain, 16) == 137
header = one(r for m, p, r in rpc if m == "eth_getBlockByNumber" and p == ["latest", False])
block = header["number"]
assert int(block, 16) == 95596076
assert header["hash"] == "0x9751daf09ba364fc77858fc7921c00198e38523d2f3c2c3f66ee5057d4b94b4a"
assert all(p[1] == block for m, p, _ in [*rpc, *update_rpc] if m == "eth_call")
adapter = suit["resolvedBy"].lower()
question = suit["questionID"].lower()
condition = suit["conditionId"].lower()
assert len(hexbytes(adapter)) == 20 and len(hexbytes(question)) == len(hexbytes(condition)) == 32
encoded = hexbytes(eth_call(rpc, block, adapter, "getQuestion(bytes32)", question[2:]))
base = word(encoded, 0)
assert base == 32 and word(encoded, base + 4 * 32) == 1
creator = "0x" + encoded[base + 8 * 32 + 12 : base + 9 * 32].hex()
collateral = "0x" + encoded[base + 7 * 32 + 12 : base + 8 * 32].hex()
ancillary = data_slice(encoded, base + word(encoded, base + 9 * 32))
assert keccak(ancillary).hex() == question[2:]
assert ancillary.decode().startswith(
    "q: title: " + suit["question"] + ", description: " + suit["description"] + " res_data:"
)
assert "p3: 0.5" in ancillary.decode() and "p3 to unknown/50-50" in ancillary.decode()
assert keccak(hexbytes(adapter) + hexbytes(question) + u256(2)).hex() == condition[2:]
ctf = "0x" + eth_call(rpc, block, adapter, "ctf()")[-40:]
payout = [
    int(
        eth_call(
            rpc, block, ctf, "payoutNumerators(bytes32,uint256)", condition[2:] + u256(slot).hex()
        ),
        16,
    )
    for slot in (0, 1)
]
assert payout == [0, 1]
positions = outcome_positions(condition, collateral)
assert json.loads(suit["outcomes"]) == ["Yes", "No"]
assert [p["token_id"] for p in positions] == json.loads(suit["clobTokenIds"])
data = hexbytes(
    eth_call(
        update_rpc,
        block,
        adapter,
        "getUpdates(bytes32,address)",
        question[2:] + creator[2:].zfill(64),
    )
)
start = word(data, 0)
assert start == 32
count = word(data, start)
assert count == 2
table = start + 32
messages = []
for i in range(count):
    base = table + word(data, table + 32 * i)
    messages.append(
        [iso(word(data, base)), data_slice(data, base + word(data, base + 32)).decode()]
    )
assert messages[0][0] == "2025-05-29T16:35:11+00:00" and "dispute" in messages[0][1]
assert (
    messages[1][0] == "2025-07-01T13:33:09+00:00"
    and "consensus of credible reporting" in messages[1][1]
)
assert one(r for r in base_records if r["request"]["method"] == "eth_getLogs")["http_status"] == 403
print(
    json.dumps(
        {
            "contracts": reproduced,
            "chain": int(chain, 16),
            "block": int(block, 16),
            "header_hash": header["hash"],
            "header_utc": iso(int(header["timestamp"], 16)),
            "adapter": adapter,
            "ctf": ctf,
            "creator": creator,
            "collateral": collateral,
            "ancillary_length": len(ancillary),
            "questionID": question,
            "conditionId": condition,
            "positions": positions,
            "ordered_numerators": payout,
            "updates": messages,
            "http_response_bodies": len(base_records) + len(update_records),
            "historical_logs_http_status": 403,
        },
        indent=2,
    )
)
