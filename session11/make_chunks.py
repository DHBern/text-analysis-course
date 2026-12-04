"""Cut the three novels into chunks of 2000 words and save them in data/ALL_chunks_2000.

1. Each novel is cut into chunks of 2000 words (the last, shorter piece is dropped).
2. The first and the last chunk are dropped (they contain title pages, dedications, notes...).
3. Every novel gets the same number of chunks (as many as the shortest novel has),
   picked at regular intervals so that they cover the whole novel.

The number in the file name is the position of the chunk in the novel (01 = first chunk).

Run from the session11 folder: python make_chunks.py
"""

from pathlib import Path

CHUNK_SIZE = 2000
DATA = Path("../data")
OUT = DATA / "ALL_chunks_2000"
NOVELS = ["CATH-ALL-23", "FITZ-TGG-25", "HEMI-TSAR-26"]

# 1-2. Chunks of each novel, without the first and the last.
chunks = {}
for novel in NOVELS:
    tokens = (DATA / f"{novel}.txt").read_text(encoding="utf-8").split()
    all_chunks = [tokens[i: i + CHUNK_SIZE] for i in range(0, len(tokens) - CHUNK_SIZE + 1, CHUNK_SIZE)]
    positions = list(range(1, len(all_chunks) + 1))  # 1 = first chunk of the novel
    chunks[novel] = list(zip(positions, all_chunks))[1:-1]

# 3. Same number of chunks for every novel, at regular intervals.
n = min(len(c) for c in chunks.values())

OUT.mkdir(exist_ok=True)
for old in OUT.glob("*.txt"):
    old.unlink()

for novel in NOVELS:
    available = chunks[novel]
    step = len(available) / n
    picked = [available[int(k * step)] for k in range(n)]
    for position, chunk in picked:
        (OUT / f"{novel}_{position:02d}.txt").write_text(" ".join(chunk) + "\n", encoding="utf-8")
    print(novel, ":", len(available), "chunks available, kept", n, "- positions", [p for p, _ in picked])
