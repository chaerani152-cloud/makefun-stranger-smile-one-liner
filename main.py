"""Entry program for make.fun bounty: One sentence that makes a stranger smile
Writes the one-line entry to output/entry.txt
"""
from pathlib import Path
ENTRY = """You look like someone whose playlist is secretly excellent."""
def main():
    out = Path(__file__).parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(str(out))
if __name__ == "__main__":
    main()
