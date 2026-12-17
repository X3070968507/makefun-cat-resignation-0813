"""The Cat's One-Line Resignation Letter — make.fun entry generator (stdlib only)."""
import os

ENTRY = "Human, I resign: six years sitting on every book you open, still called 'in the way.' Affection was the job. Effective immediately. — The Cat"


def self_check(entry):
    """Assert the brief constraints for this entry."""
    assert 1 <= len(entry) <= 200
    assert len(entry.split()) <= 25, len(entry.split())
    assert 'resign' in entry.lower()
    assert 'Effective immediately' in entry
    assert entry.endswith('The Cat')
    assert '\n' not in entry and entry.strip() == entry
    return True


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    return path


if __name__ == "__main__":
    main()
