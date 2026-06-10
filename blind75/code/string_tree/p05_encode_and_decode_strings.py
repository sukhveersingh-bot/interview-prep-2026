"""LeetCode 271 — Encode and Decode Strings."""
from typing import List


class Codec:
    def encode(self, strs: List[str]) -> str:
        parts: list[str] = []
        for s in strs:
            parts.append(f"{len(s)}#{s}")
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result: list[str] = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            i = j + 1
            result.append(s[i : i + length])
            i += length
        return result


if __name__ == "__main__":
    codec = Codec()
    original = ["hello", "world", "with#hash", ""]
    encoded = codec.encode(original)
    assert codec.decode(encoded) == original
    assert codec.decode(codec.encode([])) == []
    assert codec.decode(codec.encode(["a"])) == ["a"]
    assert codec.decode(codec.encode(["", ""])) == ["", ""]
    print("p05_encode_and_decode_strings.py: all tests passed")
