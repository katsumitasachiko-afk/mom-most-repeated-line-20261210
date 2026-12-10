"""Export the selected sentence as the Make Fun entry artifact."""

import os
from pathlib import Path
import sys


def main() -> int:
    source = Path(__file__).resolve().with_name("sentence.txt")
    try:
        with source.open("r", encoding="utf-8", newline="") as handle:
            sentence = handle.read().rstrip("\r\n")
    except (OSError, UnicodeError) as error:
        print(f"Gagal membaca {source}: {error}", file=sys.stderr)
        return 1

    character_count = len(sentence)
    if not 1 <= character_count <= 200:
        print(
            f"Gate gagal: panjang harus 1-200 karakter Unicode; terbaca {character_count}.",
            file=sys.stderr,
        )
        return 1
    if not sentence.strip():
        print("Gate gagal: kalimat tidak boleh hanya whitespace.", file=sys.stderr)
        return 1
    if "\n" in sentence or "\r" in sentence:
        print("Gate gagal: kalimat harus satu baris tanpa newline di tengah.", file=sys.stderr)
        return 1

    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        byte_count = destination.write_bytes(sentence.encode("utf-8"))
    except OSError as error:
        print(f"Gagal menulis {destination}: {error}", file=sys.stderr)
        return 1

    print(f"Ditulis: {character_count} karakter, {byte_count} byte UTF-8 ke {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
