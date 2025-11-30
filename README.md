# TimeGrid

A native Linux desktop application for personal time management through an interactive weekly timetable.

## Project status

Under active development. Currently establishing the application foundation.

## Planned features

- Interactive weekly timetable
- Adjustable task duration
- Task completion tracking
- Optional subtasks and notes
- Inline task expansion
- Weekly navigation
- Local data persistence
- Offline functionality

## Technology stack

- Python 3.10+
- GTK4
- PyGObject
- SQLite
- GTK CSS

## Project structure

```text
src/timegrid/
├── __init__.py
├── __main__.py
├── application.py
├── models/
├── repositories/
├── resources/
├── services/
└── ui/

tests/
docs/
pyproject.toml
```

## Development setup

Follow the [development environment setup guide](docs/development-setup.md).

## Running the application

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the application in editable mode:

```bash
python3 -m pip install -e .
```

Launch TimeGrid:

```bash
timegrid
```

Alternatively:

```bash
python3 -m timegrid
```

## Author

Karyna Misnik

## License

This project is licensed under the [MIT License](LICENSE).
