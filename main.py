import os
from pathlib import Path


def entry_text():
    parts = []
    parts.append("You press one finger ")
    parts.append("into my soil, ")
    parts.append("nod like a doctor, ")
    parts.append("then prescribe yourself ")
    parts.append("another week ")
    parts.append("of doing nothing.")
    return "".join(parts)


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    text = entry_text()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
