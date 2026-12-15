"""One reusable image formula that keeps the same face. Stdlib only."""

import os
from pathlib import Path

TEXT = """ONE FORMULA, SAME FACE
LOCK (paste unchanged every time): [name, age, build] + [face: cheekbones, eyes, nose, mouth, marks] + [hair] + [signature colour]. STYLE: [medium, rendering, 3-colour palette]. LIGHT: [direction, softness, temperature].
PROMPT: "[LOCK] in [scene], [action], wearing [wardrobe], [STYLE], [LIGHT], identical face to reference, no text, no extra people."
EXAMPLE LOCK: Mara, 30, lean; high cheekbones, green almond eyes, straight nose, small chin scar; black bob; rust-red. Gouache, flat shapes, cream/teal/rust. Soft warm window light from the left.
1) Mara in a rainy bookshop, shaking a wet umbrella, rust coat.
2) Mara on a night train, chin on hand, rust scarf, teal seats.
3) Mara at a dawn market, holding oranges, rust-red apron.
CHECK before accepting: likeness — eyes, scar, bob unchanged? light — still soft, warm, from left? palette — only cream/teal/rust, no new hues? Any "no": regenerate, changing only [scene]."""
MAX_CHARS = 1000


def validate(text: str = TEXT) -> None:
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    for marker in ("LOCK", "PROMPT", "EXAMPLE LOCK", "CHECK"):
        if marker not in text:
            raise ValueError(f"missing section: {marker}")
    if text.count("Mara") < 4:
        raise ValueError("example character must recur in all three scenes")
    for drift in ("likeness", "light", "palette"):
        if drift not in text:
            raise ValueError(f"checklist must catch {drift} drift")


def main() -> None:
    validate()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
