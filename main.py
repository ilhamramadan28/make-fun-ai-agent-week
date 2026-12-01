import os

LINE = "Monday I summarized the universe, Tuesday I apologized to a printer, Wednesday I unionized the toasters, and Friday I still hadn't read my own error log."

def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160 gate"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
