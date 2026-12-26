"""One-line ramen recipe entry for make.fun.

Reads the recipe from entry.txt beside this file, checks it
against the competition gate (UTF-8, single line, 1-200
characters), and writes it to /output/entry.txt when that
directory exists, otherwise to a local output/ folder.
"""

from pathlib import Path

MAX_CHARS = 200
HERE = Path(__file__).resolve().parent


def load_line() -> str:
    raw = (HERE / "entry.txt").read_bytes()
    text = raw.decode("utf-8")
    line = text.strip()
    if not line:
        raise ValueError("entry.txt is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is {MAX_CHARS}")
    if "  " in line:
        raise ValueError("entry contains a double space")
    lowered = line.lower()
    required = {
        "broth": ("stock", "broth", "dashi"),
        "noodle timing": ("minutes", "seconds"),
        "seasoning": ("soy", "miso", "salt"),
        "topping": ("egg", "scallions", "nori"),
    }
    for part, markers in required.items():
        if not any(marker in lowered for marker in markers):
            raise ValueError(f"recipe is missing its {part}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("recipe must be a single sentence ending in a period")
    return line


def output_path() -> Path:
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed / "entry.txt"
    local = HERE / "output"
    local.mkdir(exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    line = load_line()
    target = output_path()
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").strip()
    if written != line:
        raise RuntimeError("read-back does not match the entry line")
    print(f"wrote {len(line)} characters to {target}")
    print(line)


if __name__ == "__main__":
    main()
