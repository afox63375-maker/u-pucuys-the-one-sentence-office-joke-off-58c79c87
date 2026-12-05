# Build progress — u-pucuys-the-one-sentence-office-joke-off-58c79c87

## Lelucon final

> My calendar is so full that my manager booked a meeting to discuss why I have no time, then marked me absent for missing it.

- Karakter: 124 (juga 124 byte — ASCII murni)
- Satu kalimat, satu baris, tanpa trailing newline
- Premis orisinal: kalender penuh → manajer booking meeting untuk membahas "kenapa tidak ada waktu" → menandai saya absen karena melewatkan meeting itu. Belokan ironis; menghindari klise "meeting bisa jadi email", "reply all", printer, kopi.

## Uji lokal

- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py` → exit 0
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py` → exit 0
- Output byte-identik di kedua run
- sha256 (keduanya): `18e4e77b9d45d5fdab77c4a85787e04397898e1260b63f8faa9c2f9bf5eb5742`
- Self-check di main.py: read-back byte-level (UTF-8, ASCII, 1–199 karakter, satu baris, tanpa trailing newline, tepat satu kalimat).

## File

- `main.py` — ditulis dalam 2 pass (tulis + perkuat self-check byte-level)
- `README.md` — 3 badge make.fun di atas
- `LICENSE` — MIT, baris pertama `SPDX-License-Identifier: MIT`
- `prompt.txt` — `Selesaikan 1persatu`, 19 byte, tanpa newline
- `progress.md` — file ini
- `.gitignore` — `kit/` dan `work/`

Git init / commit / repo GitHub TIDAK dilakukan di sini (urusan parent).
