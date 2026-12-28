from collections import Counter
from pathlib import Path
import re
import sys

def count_words(text):
    words = re.findall(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*", text.lower())
    return len(words), Counter(words)

def analyse_file(filename, top_n=10):
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    total, counts = count_words(path.read_text(encoding="utf-8"))
    return total, counts.most_common(top_n)

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else input("Text file path (e.g. sample.txt): ").strip()
    try:
        total, common = analyse_file(filename)
    except FileNotFoundError as exc:
        print(exc)
        print("Please provide a valid text file.")
        return
    except UnicodeDecodeError:
        print("Save the file as UTF-8 text and try again.")
        return
    print("\\nWORD COUNTER REPORT")
    print("Total words:", total)
    print("Most common words:")
    for item, count in common:
        print(f"{item:<20} {count}")
    if not common:
        print("No words found.")

if __name__ == "__main__":
    main()
