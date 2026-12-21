from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ResourceManager:

    def __init__(self, resources_dir: Path, default_language: str = "en") -> None:
        self.resources_dir = resources_dir
        self._catalogs: dict[str, dict[str, Any]] = {}
        self._load_all()
        if default_language not in self._catalogs:
            available = ", ".join(sorted(self._catalogs))
            raise ValueError(
                f"Nieznany jezyk domyslny '{default_language}'. Dostepne: {available}"
            )
        self.language = default_language

    def _load_all(self) -> None:
        for path in sorted(self.resources_dir.glob("*.json")):
            with path.open("r", encoding="utf-8") as fh:
                data = json.load(fh)
            lang_code = data.get("meta", {}).get("language", path.stem)
            self._catalogs[lang_code] = data

    @property
    def current(self) -> dict[str, Any]:
        return self._catalogs[self.language]

    def set_language(self, lang_code: str) -> None:
        if lang_code not in self._catalogs:
            raise ValueError(f"Brak zasobow dla jezyka: {lang_code}")
        self.language = lang_code

    def available_languages(self) -> list[tuple[str, str]]:
        result: list[tuple[str, str]] = []
        for code in sorted(self._catalogs):
            meta = self._catalogs[code].get("meta", {})
            short = meta.get("short_label", code.upper())
            result.append((code, short))
        return result

    def ui(self, key: str, **kwargs: Any) -> str:
        template = self.current.get("ui", {}).get(key, key)
        return template.format(**kwargs) if kwargs else template

    def question_text(self, question_id: str) -> str:
        return self.current.get("questions", {}).get(question_id, {}).get("text", question_id)

    def option_label(self, question_id: str, option_id: str) -> str:
        return (
            self.current.get("questions", {})
            .get(question_id, {})
            .get("options", {})
            .get(option_id, option_id)
        )

    def conclusion(self, conclusion_id: str) -> dict[str, str]:
        entry = self.current.get("conclusions", {}).get(conclusion_id)
        if not entry:
            return {"title": conclusion_id, "genre": "", "summary": ""}
        return {
            "title": entry.get("title", conclusion_id),
            "genre": entry.get("genre", ""),
            "summary": entry.get("summary", ""),
        }

    def question_keys(self) -> list[str]:
        return list(self.current.get("questions", {}).keys())

    def question_option_keys(self, question_id: str) -> list[str]:
        return list(
            self.current.get("questions", {}).get(question_id, {}).get("options", {}).keys()
        )

    def conclusion_keys(self) -> list[str]:
        return list(self.current.get("conclusions", {}).keys())
