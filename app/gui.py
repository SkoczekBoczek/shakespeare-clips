# Kod definiujący interfejs graficzny z Tkinter

from __future__ import annotations

import tkinter as tk
from typing import Callable

from app.engine import ExpertSystemEngine, UIState
from app.i18n import ResourceManager


PALETTE = {
    "parchment": "#F4ECD8",
    "parchment_card": "#FBF6E9",
    "parchment_result": "#EFE3C6",
    "burgundy_dark": "#4A151B",
    "burgundy": "#6E1B24",
    "burgundy_hover": "#84232E",
    "ivory_text": "#F7E7C4",
    "gold_subtitle": "#D9B982",
    "oak_muted": "#6E4B2A",
    "ink_dark": "#2B1810",
    "ink_body": "#3B2618",
    "btn_bg": "#E5D3AD",
    "btn_hover": "#D9C396",
    "btn_disabled_fg": "#9B8669",
    "checkbox_bg": "#FFFDF7",
    "warning_fg": "#8F2424",
}

FONTS = {
    "banner_title": ("Georgia", 17, "bold"),
    "banner_subtitle": ("Georgia", 10, "italic"),
    "breadcrumb": ("Georgia", 10, "italic"),
    "question": ("Georgia", 15, "bold"),
    "option": ("Georgia", 11),
    "result_tag": ("Georgia", 9, "bold"),
    "result_title": ("Georgia", 20, "bold"),
    "result_genre": ("Georgia", 11, "italic"),
    "result_summary": ("Georgia", 11),
    "trace_heading": ("Georgia", 10, "bold"),
    "trace_item": ("Georgia", 10),
    "button": ("Georgia", 10),
    "button_bold": ("Georgia", 10, "bold"),
    "warning": ("Georgia", 10, "italic"),
    "status": ("Georgia", 9),
}


class FlatButton(tk.Label):

    def __init__(
        self,
        parent: tk.Widget,
        text: str,
        command: Callable[[], None],
        *,
        font: tuple = FONTS["button"],
        bg: str = PALETTE["btn_bg"],
        fg: str = PALETTE["ink_dark"],
        hover_bg: str = PALETTE["btn_hover"],
        disabled_fg: str = PALETTE["btn_disabled_fg"],
        padx: int = 14,
        pady: int = 6,
    ) -> None:
        super().__init__(parent, text=text, font=font, bg=bg, fg=fg, padx=padx, pady=pady, cursor="hand2")
        self._command = command
        self._bg = bg
        self._fg = fg
        self._hover_bg = hover_bg
        self._disabled_fg = disabled_fg
        self._enabled = True
        self._pressed = False

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)

    def _on_enter(self, _event: tk.Event) -> None:
        if self._enabled:
            self.configure(bg=self._hover_bg)

    def _on_leave(self, _event: tk.Event) -> None:
        self._pressed = False
        if self._enabled:
            self.configure(bg=self._bg)

    def _on_press(self, _event: tk.Event) -> None:
        if self._enabled:
            self._pressed = True
            self.configure(bg=self._hover_bg)

    def _on_release(self, event: tk.Event) -> None:
        was_pressed = self._pressed
        self._pressed = False
        if not self._enabled:
            return
        inside = 0 <= event.x <= self.winfo_width() and 0 <= event.y <= self.winfo_height()
        self.configure(bg=self._hover_bg if inside else self._bg)
        if was_pressed and inside:
            self._command()

    def set_text(self, text: str) -> None:
        self.configure(text=text)

    def set_enabled(self, enabled: bool) -> None:
        self._enabled = enabled
        self.configure(
            bg=self._bg,
            fg=self._fg if enabled else self._disabled_fg,
            cursor="hand2" if enabled else "arrow",
        )

    def set_colors(self, *, bg: str, fg: str, hover_bg: str) -> None:
        self._bg = bg
        self._fg = fg
        self._hover_bg = hover_bg
        self.configure(bg=bg, fg=fg if self._enabled else self._disabled_fg)


class ExpertSystemApp:

    def __init__(self, engine: ExpertSystemEngine, resources: ResourceManager) -> None:
        self.engine = engine
        self.resources = resources

        self._root = tk.Tk()
        self._state: UIState | None = None
        self._single_var = tk.StringVar(master=self._root, value="")
        self._multi_vars: dict[str, tk.BooleanVar] = {}
        self._lang_buttons: dict[str, FlatButton] = {}
        self._wrap_labels: list[tk.Widget] = []

        self._configure_window()
        self._build_layout()

    def _configure_window(self) -> None:
        self._root.title(self.resources.ui("window_title"))
        self._root.geometry("680x560")
        self._root.minsize(540, 440)
        self._root.configure(bg=PALETTE["parchment"])
        self._root.bind("<Return>", self._on_enter_key)

    def _build_layout(self) -> None:
        header = tk.Frame(self._root, bg=PALETTE["burgundy_dark"], padx=20, pady=14)
        header.pack(fill="x")

        title_col = tk.Frame(header, bg=PALETTE["burgundy_dark"])
        title_col.pack(side="left", fill="x", expand=True)

        self._banner_title = tk.Label(
            title_col,
            text="",
            font=FONTS["banner_title"],
            bg=PALETTE["burgundy_dark"],
            fg=PALETTE["ivory_text"],
            anchor="w",
        )
        self._banner_title.pack(fill="x")

        self._banner_subtitle = tk.Label(
            title_col,
            text="",
            font=FONTS["banner_subtitle"],
            bg=PALETTE["burgundy_dark"],
            fg=PALETTE["gold_subtitle"],
            anchor="w",
        )
        self._banner_subtitle.pack(fill="x", pady=(2, 0))

        lang_bar = tk.Frame(header, bg=PALETTE["burgundy_dark"])
        lang_bar.pack(side="right", padx=(12, 0))

        for code, short_label in self.resources.available_languages():
            btn = FlatButton(
                lang_bar,
                text=short_label,
                command=lambda c=code: self._switch_language(c),
                font=FONTS["button_bold"],
                padx=12,
                pady=5,
            )
            btn.pack(side="left", padx=(6, 0))
            self._lang_buttons[code] = btn

        main = tk.Frame(self._root, bg=PALETTE["parchment"], padx=24, pady=14)
        main.pack(fill="both", expand=True)

        self._breadcrumb_label = tk.Label(
            main,
            text="",
            font=FONTS["breadcrumb"],
            bg=PALETTE["parchment"],
            fg=PALETTE["oak_muted"],
            anchor="w",
        )
        self._breadcrumb_label.pack(fill="x", pady=(0, 8))

        self._content_frame = tk.Frame(
            main,
            bg=PALETTE["parchment_card"],
            padx=22,
            pady=18,
        )
        self._content_frame.pack(fill="both", expand=True)
        self._content_frame.bind("<Configure>", self._on_content_resize)

        self._warning_label = tk.Label(
            main,
            text="",
            font=FONTS["warning"],
            bg=PALETTE["parchment"],
            fg=PALETTE["warning_fg"],
            anchor="w",
        )
        self._warning_label.pack(fill="x", pady=(8, 0))

        nav = tk.Frame(main, bg=PALETTE["parchment"], pady=10)
        nav.pack(fill="x")

        self._back_btn = FlatButton(
            nav,
            text="",
            command=self._handle_back,
            font=FONTS["button_bold"],
            bg=PALETTE["btn_bg"],
            fg=PALETTE["ink_dark"],
            hover_bg=PALETTE["btn_hover"],
            disabled_fg=PALETTE["btn_disabled_fg"],
            padx=14,
            pady=6,
        )
        self._back_btn.pack(side="left")

        self._restart_btn = FlatButton(
            nav,
            text="",
            command=self._handle_restart,
            font=FONTS["button"],
            bg=PALETTE["btn_bg"],
            fg=PALETTE["ink_dark"],
            hover_bg=PALETTE["btn_hover"],
            padx=14,
            pady=6,
        )
        self._restart_btn.pack(side="left", padx=(8, 0))

        self._next_btn = FlatButton(
            nav,
            text="",
            command=self._handle_next,
            font=FONTS["button_bold"],
            bg=PALETTE["burgundy"],
            fg=PALETTE["ivory_text"],
            hover_bg=PALETTE["burgundy_hover"],
            padx=18,
            pady=6,
        )
        self._next_btn.pack(side="right")

        self._status_label = tk.Label(
            self._root,
            text="",
            font=FONTS["status"],
            bg=PALETTE["parchment"],
            fg=PALETTE["oak_muted"],
            anchor="w",
            padx=24,
            pady=6,
        )
        self._status_label.pack(fill="x", side="bottom")


    def run(self) -> None:
        self._state = self.engine.start()
        self._reset_selection()
        self._render_all()
        self._root.mainloop()

    def _switch_language(self, lang_code: str) -> None:
        if lang_code == self.resources.language:
            return
        warning_shown = bool(self._warning_label.cget("text"))
        self.resources.set_language(lang_code)
        self._render_all(preserve_warning=warning_shown)

    def _reset_selection(self) -> None:
        self._single_var.set("")
        self._multi_vars.clear()
        if self._state and self._state.type == "question":
            if self._state.selection_mode == "multiple":
                for option_id in self._state.options:
                    self._multi_vars[option_id] = tk.BooleanVar(
                        master=self._root,
                        value=False,
                    )

    def _selected_options(self) -> list[str]:
        if self._state is None or self._state.type != "question":
            return []
        if self._state.selection_mode == "multiple":
            return [
                option_id
                for option_id in self._state.options
                if self._multi_vars.get(option_id) and self._multi_vars[option_id].get()
            ]
        choice = self._single_var.get()
        return [choice] if choice else []

    def _clear_warning(self) -> None:
        self._warning_label.configure(text="")

    def _on_enter_key(self, _event: tk.Event) -> None:
        if self._state and self._state.type == "question":
            self._handle_next()

    def _handle_next(self) -> None:
        if self._state is None or self._state.type != "question":
            return
        chosen = self._selected_options()
        if not chosen:
            self._warning_label.configure(text=self.resources.ui("empty_selection_warning"))
            return
        self._clear_warning()
        self._state = self.engine.submit_answer(self._state.id, chosen)
        self._reset_selection()
        self._render_all()

    def _handle_back(self) -> None:
        if not self.engine.can_go_back():
            return
        self._clear_warning()
        self._state = self.engine.go_back()
        self._reset_selection()
        self._render_all()

    def _handle_restart(self) -> None:
        self._clear_warning()
        self._state = self.engine.start()
        self._reset_selection()
        self._render_all()

    def _on_content_resize(self, event: tk.Event) -> None:
        wrap = max(240, event.width - 76)
        for widget in self._wrap_labels:
            if widget.winfo_exists():
                widget.configure(wraplength=wrap)


    def _render_all(self, *, preserve_warning: bool = False) -> None:
        self._root.title(self.resources.ui("window_title"))
        self._banner_title.configure(text=self.resources.ui("banner_title"))
        self._banner_subtitle.configure(text=self.resources.ui("subtitle"))
        self._back_btn.set_text(self.resources.ui("back_button"))
        self._back_btn.set_enabled(self.engine.can_go_back())
        self._restart_btn.set_text(self.resources.ui("restart_button"))
        self._next_btn.set_text(self.resources.ui("next_button"))
        self._warning_label.configure(
            text=self.resources.ui("empty_selection_warning") if preserve_warning else ""
        )

        for code, btn in self._lang_buttons.items():
            is_active = code == self.resources.language
            btn.set_colors(
                bg=PALETTE["parchment"] if is_active else PALETTE["burgundy"],
                fg=PALETTE["ink_dark"] if is_active else PALETTE["ivory_text"],
                hover_bg=PALETTE["parchment"] if is_active else PALETTE["burgundy_hover"],
            )

        for child in self._content_frame.winfo_children():
            child.destroy()
        self._wrap_labels.clear()

        if self._state is not None:
            if self._state.type == "question":
                self._render_question(self._state)
            else:
                self._render_conclusion(self._state)

        self._render_status_bar()

    def _render_question(self, state: UIState) -> None:
        step_num = len(self.engine.history()) + 1
        hint_key = "multiple_hint" if state.selection_mode == "multiple" else "single_hint"
        self._breadcrumb_label.configure(
            text=f"{self.resources.ui('step_counter', step=step_num)} - {self.resources.ui(hint_key)}"
        )
        self._next_btn.pack(side="right")

        wrap = max(280, self._content_frame.winfo_width() - 76)
        question_label = tk.Label(
            self._content_frame,
            text=self.resources.question_text(state.id),
            font=FONTS["question"],
            bg=PALETTE["parchment_card"],
            fg=PALETTE["ink_dark"],
            anchor="w",
            justify="left",
            wraplength=wrap,
        )
        question_label.pack(fill="x", pady=(0, 14))
        self._wrap_labels.append(question_label)

        for option_id in state.options:
            label_text = self.resources.option_label(state.id, option_id)
            if state.selection_mode == "multiple":
                widget: tk.Widget = tk.Checkbutton(
                    self._content_frame,
                    text=label_text,
                    variable=self._multi_vars[option_id],
                    command=self._clear_warning,
                    font=FONTS["option"],
                    bg=PALETTE["parchment_card"],
                    fg=PALETTE["ink_dark"],
                    activebackground=PALETTE["parchment_card"],
                    activeforeground=PALETTE["ink_dark"],
                    selectcolor=PALETTE["checkbox_bg"],
                    anchor="w",
                    justify="left",
                    wraplength=wrap,
                    padx=4,
                    pady=4,
                    bd=0,
                    highlightthickness=0,
                    cursor="hand2",
                )
            else:
                widget = tk.Radiobutton(
                    self._content_frame,
                    text=label_text,
                    variable=self._single_var,
                    value=option_id,
                    tristatevalue="__tristate__",
                    command=self._clear_warning,
                    font=FONTS["option"],
                    bg=PALETTE["parchment_card"],
                    fg=PALETTE["ink_dark"],
                    activebackground=PALETTE["parchment_card"],
                    activeforeground=PALETTE["ink_dark"],
                    selectcolor=PALETTE["checkbox_bg"],
                    anchor="w",
                    justify="left",
                    wraplength=wrap,
                    padx=4,
                    pady=4,
                    bd=0,
                    highlightthickness=0,
                    cursor="hand2",
                )
            widget.pack(fill="x", anchor="w", pady=2)
            self._wrap_labels.append(widget)

    def _render_conclusion(self, state: UIState) -> None:
        step_num = len(self.engine.history())
        self._breadcrumb_label.configure(
            text=f"{self.resources.ui('step_counter', step=step_num)} - {self.resources.ui('mode_conclusion')}"
        )
        self._next_btn.pack_forget()

        conclusion = self.resources.conclusion(state.id)
        wrap = max(280, self._content_frame.winfo_width() - 76)

        result_box = tk.Frame(
            self._content_frame,
            bg=PALETTE["parchment_result"],
            padx=18,
            pady=14,
        )
        result_box.pack(fill="x", pady=(0, 16))

        tk.Label(
            result_box,
            text=self.resources.ui("result_banner"),
            font=FONTS["result_tag"],
            bg=PALETTE["parchment_result"],
            fg=PALETTE["burgundy"],
            anchor="w",
        ).pack(fill="x", pady=(0, 4))

        title_label = tk.Label(
            result_box,
            text=conclusion["title"],
            font=FONTS["result_title"],
            bg=PALETTE["parchment_result"],
            fg=PALETTE["ink_dark"],
            anchor="w",
            justify="left",
            wraplength=wrap,
        )
        title_label.pack(fill="x")
        self._wrap_labels.append(title_label)

        if conclusion["genre"]:
            tk.Label(
                result_box,
                text=conclusion["genre"],
                font=FONTS["result_genre"],
                bg=PALETTE["parchment_result"],
                fg=PALETTE["oak_muted"],
                anchor="w",
            ).pack(fill="x", pady=(2, 8))

        if conclusion["summary"]:
            summary_label = tk.Label(
                result_box,
                text=conclusion["summary"],
                font=FONTS["result_summary"],
                bg=PALETTE["parchment_result"],
                fg=PALETTE["ink_body"],
                anchor="w",
                justify="left",
                wraplength=wrap,
            )
            summary_label.pack(fill="x")
            self._wrap_labels.append(summary_label)

        history = self.engine.history()
        if history:
            tk.Label(
                self._content_frame,
                text=self.resources.ui("trace_heading"),
                font=FONTS["trace_heading"],
                bg=PALETTE["parchment_card"],
                fg=PALETTE["oak_muted"],
                anchor="w",
            ).pack(fill="x", pady=(0, 6))

            for idx, (qid, chosen) in enumerate(history, start=1):
                q_text = self.resources.question_text(qid)
                a_text = ", ".join(self.resources.option_label(qid, opt) for opt in chosen)
                item = tk.Label(
                    self._content_frame,
                    text=f"{idx}. {q_text} -> {a_text}",
                    font=FONTS["trace_item"],
                    bg=PALETTE["parchment_card"],
                    fg=PALETTE["ink_body"],
                    anchor="w",
                    justify="left",
                    wraplength=wrap,
                )
                item.pack(fill="x", pady=1)
                self._wrap_labels.append(item)

    def _render_status_bar(self) -> None:
        if self._state is None:
            mode_label = ""
        elif self._state.type == "conclusion":
            mode_label = self.resources.ui("mode_conclusion")
        elif self._state.selection_mode == "multiple":
            mode_label = self.resources.ui("mode_multiple")
        else:
            mode_label = self.resources.ui("mode_single")

        self._status_label.configure(
            text=(
                f"{self.resources.ui('status_ready')}  |  "
                f"{self.resources.ui('status_mode', mode=mode_label)}"
            )
        )
