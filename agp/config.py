"""Load and query ``platforms.yaml``."""

from __future__ import annotations

import re

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

DEFAULT_CONFIG = Path(__file__).resolve().parent.parent / "platforms.yaml"
DOC_TYPES = ("terms", "developer_terms", "robots", "ai_policy")


@dataclass
class Document:
    platform: str
    doc_type: str
    url: str
    verify: bool = False
    note: str = ""


@dataclass
class Platform:
    id: str
    name: str
    owner: str
    sector: str
    documents: list[Document] = field(default_factory=list)
    ota_service: str | None = None
    ota_collection: str | None = None
    aliases: list[str] = field(default_factory=list)

    def docs(self, doc_type: str | None = None) -> list[Document]:
        return [d for d in self.documents if doc_type is None or d.doc_type == doc_type]


def _parse_doc(platform_id: str, doc_type: str, raw: Any) -> list[Document]:
    items = raw if isinstance(raw, list) else [raw]
    docs = []
    for item in items:
        if isinstance(item, str):
            docs.append(Document(platform_id, doc_type, item))
        elif isinstance(item, dict) and "url" in item:
            docs.append(
                Document(
                    platform_id,
                    doc_type,
                    item["url"],
                    bool(item.get("verify", False)),
                    str(item.get("note", "")),
                )
            )
        else:
            raise ValueError(f"{platform_id}.{doc_type}: entry needs a 'url' ({item!r})")
    return docs


def load_platforms(path: str | Path | None = None) -> dict[str, Platform]:
    """Return ``{platform_id: Platform}`` from the YAML config."""
    data = yaml.safe_load(Path(path or DEFAULT_CONFIG).read_text("utf-8"))
    platforms: dict[str, Platform] = {}
    for pid, spec in (data.get("platforms") or {}).items():
        docs: list[Document] = []
        for doc_type in DOC_TYPES:
            if spec.get(doc_type):
                docs.extend(_parse_doc(pid, doc_type, spec[doc_type]))
        ota = spec.get("open_terms_archive") or {}
        platforms[pid] = Platform(
            id=pid,
            name=spec.get("name", pid),
            owner=spec.get("owner", ""),
            sector=spec.get("sector", ""),
            documents=docs,
            ota_service=ota.get("service"),
            ota_collection=ota.get("collection"),
            aliases=[str(a) for a in spec.get("aliases", [])],
        )
    return platforms


def urls_to_verify(platforms: dict[str, Platform]) -> list[Document]:
    return [d for p in platforms.values() for d in p.documents if d.verify]


def _alias_key(text: str) -> str:
    text = re.sub(r"\(.*?\)", " ", str(text)).lower()
    text = text.replace("&", "and")
    return re.sub(r"[^a-z0-9]+", "", text)


def platform_aliases(platforms: dict[str, Platform]) -> dict[str, str]:
    """Map normalised names, ids and extra aliases to platform ids."""
    aliases: dict[str, str] = {}
    for p in platforms.values():
        for name in (p.id, p.name, *p.aliases):
            aliases.setdefault(_alias_key(name), p.id)
    return aliases


def canonical_platform(value: str, platforms: dict[str, Platform] | None = None) -> str:
    """Return the ``platforms.yaml`` id for a display name such as
    ``"Meta (Facebook/Instagram/WhatsApp)"`` or ``"Financial Times"``;
    unknown names are returned as a lower-case slug."""
    if platforms is None:
        platforms = _default_platforms()
    key = _alias_key(value)
    return platform_aliases(platforms).get(key, key)


_DEFAULT: dict[str, Platform] | None = None


def _default_platforms() -> dict[str, Platform]:
    global _DEFAULT
    if _DEFAULT is None:
        try:
            _DEFAULT = load_platforms()
        except FileNotFoundError:
            _DEFAULT = {}
    return _DEFAULT
