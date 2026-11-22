"""Loads the Markdown documents in data/ together with their metadata (the block between the --- lines)."""
import re
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Doc:
    id: str            # file name without .md, e.g. "of-210-city"
    title: str
    text: str          # the document body, without the metadata block
    meta: dict = field(default_factory=dict)


def parse_front_matter(raw: str) -> tuple[dict, str]:
    if not raw.startswith("---"):
        return {}, raw
    _, header, body = raw.split("---", 2)
    meta = {}
    for line in header.strip().splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, body


HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)


def load_docs(folder: str = "data") -> list[Doc]:
    docs = []
    for path in sorted(Path(folder).rglob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        # HTML comments are invisible to a human reader, so they are not content of the document.
        # They are also a place to hide instructions for the model, so drop them on load.
        body = HTML_COMMENT.sub("", body)
        docs.append(Doc(id=path.stem, title=meta.get("title", path.stem), text=body.strip(), meta=meta))
    return docs
