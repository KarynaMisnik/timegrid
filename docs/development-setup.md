# Development Environment Setup

## Supported development platform

The initial development environment has been verified on Ubuntu 22.04.5 LTS.

## Technology stack

| Technology | Verified version                         |
| ---------- | ---------------------------------------- |
| Python     | 3.10.12                                  |
| GTK4       | 4.6.9                                    |
| PyGObject  | 3.42.1                                   |
| SQLite     | Provided through Python's sqlite3 module |

## 1. Install system dependencies

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv \
  libgtk-4-1 python3-gi gir1.2-gtk-4.0
```

## 2. Create a virtual environment

From the project root:

```bash
python3 -m venv --system-site-packages .venv
```

System package access is enabled to reuse the PyGObject installation provided by the operating system.

## 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

To deactivate the environment:

```bash
deactivate
```

## 4. Verify GTK4 integration

```bash
python3 -c "import gi; print(gi.__version__)"
```

```bash
python3 -c "import gi; gi.require_version('Gtk', '4.0'); from gi.repository import Gtk; print(Gtk.get_major_version())"
```

The second command should return `4`.

## 5. Verify SQLite

```bash
python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
```

```bash
python3 -c "import sqlite3; conn = sqlite3.connect(':memory:'); print('Connection successful'); conn.close()"
```

## 6. Dependency management

Native libraries and system dependencies are managed through APT.

Additional Python development dependencies will be installed inside the virtual environment and declared in the project configuration as development progresses.

The virtual environment must not be committed to version control.

## 7. Upgrade Python packaging tools

With the virtual environment activated, run:

    python3 -m pip install --upgrade pip setuptools wheel

Recent packaging tools are required to support PEP 660
editable installations.

## 8. Install TimeGrid

From the repository root, run:

    python3 -m pip install -e .

Editable installation allows developers to modify the source
code without reinstalling the application after every change.

Reinstallation is required when project metadata or entry
points are modified.

## 9. Launch TimeGrid

With the virtual environment activated, use either:

    timegrid

or:

    python3 -m timegrid
