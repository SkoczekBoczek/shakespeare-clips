# Regułowy system ekspercki rekomendujący sztukę Williama Shakespeare'a

## Środowisko i wersje

- **Python:** 3.14.6 (3.12+)
- **Silnik wnioskowania:** CLIPS poprzez bibliotekę clipspy (1.0.6)
- **GUI:** wbudowana biblioteka standardowa tkinter

## Autorzy
- Nikodem Witkowski 164099
- Jakub Stasierski 163992

## Uruchomienie
```
python -m pip install -r requirements.txt
python main.py
```

## Architektura projektu

- `knowledge/` - baza wiedzy w języku CLIPS (`*.clp`):
  - `templates.clp` - definicja szablonu komunikacyjnego `ui-state`
  - `questions.clp` - reguły kontekstowe zadawania pytań oraz wnioskowania pośredniego
  - `recommendations.clp` - reguły produkcji
- `resources/` - pliki zasobowe JSON (`en.json`, `pl.json`) przechowujące treści pytań oraz tekst z GUI
- `app/` - warstwa aplikacji w Pythonie:
  - `engine.py` - wrapper na `clipspy` ładujący pliki `*.clp`
  - `i18n.py` - loader i dynamiczne przełączanie języka EN/PL z plików JSON
  - `gui.py` - interfejs użytkownika Tkinter
