# Kod odpowiedzialny za komunikację z systemem CLIPS,
# wczytuje pliki .clp z bazy wiedzy (plik templates.clp wczytywany jako pierwszy definiuje
# szablon faktu ui-state w którym zapisywany jest bieżący wynik),
# zapisuje odpowiedzi użytkownika jako fakty 
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

import clips


StateType = Literal["question", "conclusion"]
SelectionMode = Literal["single", "multiple"]


@dataclass(frozen=True)
class UIState:
    type: StateType
    id: str
    selection_mode: SelectionMode = "single"
    options: tuple[str, ...] = field(default_factory=tuple)


class ExpertSystemEngine:
    def __init__(self, knowledge_dir: Path) -> None:
        self.knowledge_dir = knowledge_dir
        self._env = clips.Environment()
        self._history: list[tuple[str, list[str]]] = []
        self._current_state: UIState | None = None
        self.load_knowledge()

    def load_knowledge(self) -> None:
        if not self.knowledge_dir.is_dir():
            raise FileNotFoundError(
                f"Katalog bazy wiedzy nie istnieje: {self.knowledge_dir}"
            )

        clp_files = sorted(self.knowledge_dir.glob("*.clp"))
        if not clp_files:
            raise FileNotFoundError(
                f"Brak plikow *.clp w katalogu: {self.knowledge_dir}"
            )

        ordered_files = sorted(
            clp_files,
            key=lambda p: (0 if p.name == "templates.clp" else 1, p.name),
        )

        self._env.clear()
        for path in ordered_files:
            self._env.load(str(path))

    def start(self) -> UIState:
        self._history.clear()
        self._env.reset()
        self._env.run()
        self._current_state = self._read_ui_state()
        return self._current_state

    def submit_answer(self, question_id: str, selected_options: list[str]) -> UIState:
        if self._current_state is None or self._current_state.type != "question":
            raise RuntimeError("Brak aktywnego pytania do odpowiedzi.")
        if question_id != self._current_state.id:
            raise ValueError(
                f"Niezgodne ID pytania: otrzymano '{question_id}', "
                f"oczekiwano '{self._current_state.id}'."
            )
        if not selected_options:
            raise ValueError("Nalezy wybrac co najmniej jedna opcje.")

        unique_options = list(dict.fromkeys(selected_options))
        if self._current_state.selection_mode == "single" and len(unique_options) != 1:
            raise ValueError(
                f"Pytanie '{question_id}' wymaga wyboru dokladnie jednej opcji."
            )

        allowed = set(self._current_state.options)
        invalid = [opt for opt in unique_options if opt not in allowed]
        if invalid:
            raise ValueError(
                f"Niedozwolone opcje dla pytania '{question_id}': {invalid}"
            )

        self._history.append((question_id, unique_options))
        self._retract_ui_states()
        for option in unique_options:
            self._env.assert_string(f"({question_id} {option})")

        self._env.run()
        self._current_state = self._read_ui_state()
        return self._current_state

    def go_back(self) -> UIState:
        if self._history:
            self._history.pop()

        self._env.reset()
        for qid, options in self._history:
            for option in options:
                self._env.assert_string(f"({qid} {option})")

        self._env.run()
        self._current_state = self._read_ui_state()
        return self._current_state

    def can_go_back(self) -> bool:
        return len(self._history) > 0

    def history(self) -> list[tuple[str, list[str]]]:
        return [(qid, list(opts)) for qid, opts in self._history]

    def _retract_ui_states(self) -> None:
        to_retract = [
            fact for fact in self._env.facts() if fact.template.name == "ui-state"
        ]
        for fact in to_retract:
            fact.retract()

    def _read_ui_state(self) -> UIState:
        states = [
            fact for fact in self._env.facts() if fact.template.name == "ui-state"
        ]
        if len(states) != 1:
            raise RuntimeError(
                f"Oczekiwano dokladnie 1 faktu ui-state po wnioskowaniu, "
                f"znaleziono: {len(states)}."
            )

        fact = states[0]
        state_type = str(fact["type"])
        state_id = str(fact["id"])
        selection_mode = str(fact["selection-mode"])
        options = tuple(str(opt) for opt in fact["options"])

        if state_type not in ("question", "conclusion"):
            raise RuntimeError(f"Nieznany typ ui-state: '{state_type}'.")
        if selection_mode not in ("single", "multiple"):
            raise RuntimeError(f"Nieznany tryb wyboru ui-state: '{selection_mode}'.")

        return UIState(
            type=state_type,
            id=state_id,
            selection_mode=selection_mode,
            options=options,
        )
