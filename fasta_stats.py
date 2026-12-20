from pathlib import Path

path = input("FASTA file path: ").strip().strip('"')
try:
    data = Path(path).read_text(encoding="utf-8")
except (OSError, UnicodeError) as error:
    raise SystemExit(f"Could not read file: {error}")
records = []
for line in data.splitlines():
    line = line.strip()
    if line.startswith(">"):
        records.append([line[1:].strip() or "Unnamed", 0])
    elif line and records and not line.startswith(";"):
        records[-1][1] += len("".join(line.split()))
if not records:
    raise SystemExit("No FASTA records found.")
for name, length in records:
    print(f"{name}: {length} residues")
lengths = [length for _, length in records]
print(f"\nSequences: {len(records)}")
print(f"Shortest: {min(lengths)} | Longest: {max(lengths)}")
print(f"Average: {sum(lengths) / len(lengths):.1f}")
