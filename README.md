# VectorCraft

**Educational Offensive Security Payload Generation Framework (Simulation Only)**

VectorCraft is a CLI tool that generates **safe, non‑executing payload templates** for:
- Cross‑Site Scripting (XSS)
- SQL Injection (SQLi)
- Command Injection (CMDi)
- Server‑Side Template Injection (SSTI)

Designed for **defensive research, training, and lab environments**. All payloads are clearly described and include metadata (context, platform, database, engine, etc.).

---

## Features

- **4 modules**: XSS, SQLi, CMDi, SSTI
- **Rich filtering** – by type (substring), context, platform, database
- **Random payload selection** – pick 1 or N random payloads from the filtered set
- **Transformations** – URL, Base64, Hex, ROT13 encoding; case, whitespace, comment obfuscation
- **Export formats** – JSON, TXT, CSV
- **Active configuration display** – shows exactly which flags are in effect
- **Verbose logging** – for debugging
- **Clean, colourful output** using `rich` library

---

## Requirements

- Python ≥ 3.8
- `pyfiglet` – banner rendering
- `rich` – coloured console output

Install dependencies:
```bash
pip install -r requirements.txt
```

---

## Installation

```bash
git clone https://github.com/Theleopard65/VectorCraft.git
cd VectorCraft
pip install -r requirements.txt
```

Make `vectorcraft.py` executable (optional):
```bash
chmod +x vectorcraft.py
```

---

## Usage

```bash
python vectorcraft.py -m <module> [options]
```

Global flags (before the module options):
- `--verbose` – enable debug logging
- `--no-banner` – suppress the ASCII banner
- `--version` – show version and exit

Use `-h` or `--help` to see all module‑specific options.

---

## Command‑Line Options

| Group                | Flag                  | Description                                                                 |
|----------------------|-----------------------|-----------------------------------------------------------------------------|
| **General**          | `-h, --help`          | Show this help message                                                      |
|                      | `--list-modules`      | List all available modules with payload counts                              |
|                      | `--info MODULE`       | Show detailed info about a module (filters, examples)                       |
| **Core**             | `-m, --module`        | **Required.** Choose: `xss`, `sqli`, `cmdi`, `ssti`                         |
|                      | `--db`                | Filter SQLi by database: `mysql`, `postgres`, `mssql`, `mariadb`, `sqlite3`, `oracle` (omit for all) |
|                      | `--random [N]`        | Pick N random payloads from the filtered set (default N=1)                  |
|                      | `--count N`           | Limit output to first N payloads (after randomisation)                      |
| **Filters**          | `--type TEXT`         | Substring filter on payload type (case‑insensitive)                         |
|                      | `--context`           | XSS context: `html`, `javascript`, `attribute` (XSS only)                   |
|                      | `--platform`          | Target platform: `web`, `linux`, `windows`                                  |
| **Transformations**  | `--encode`            | Encoding: `url`, `base64`, `hex`, `rot13`                                   |
|                      | `--obfuscate`         | Obfuscation: `comment`, `case`, `whitespace`                                |
| **Export**           | `--export`            | Export format: `json`, `txt`, `csv`                                         |
|                      | `--output`            | Custom output filename (auto‑generated if omitted)                          |

> **Note:** SQLi module no longer requires `--db` – omitting it returns payloads for all databases.

---

## Examples

### 1. List available modules
```bash
python vectorcraft.py --list-modules
```

### 2. Show info for the SQLi module
```bash
python vectorcraft.py --info sqli
```

### 3. Generate all XSS payloads (print to console)
```bash
python vectorcraft.py -m xss
```

### 4. SQLi – time‑based blind payloads for Linux, all databases
```bash
python vectorcraft.py -m sqli --type blind --platform linux
```

### 5. SQLi – only Oracle, error‑based
```bash
python vectorcraft.py -m sqli --db oracle --type error
```

### 6. Command injection – Windows only, random 2 payloads
```bash
python vectorcraft.py -m cmdi --platform windows --random 2
```

### 7. XSS – URL encode, obfuscate case, export to CSV with custom name
```bash
python vectorcraft.py -m xss --encode url --obfuscate case --export csv --output my_xss.csv
```

### 8. SSTI – Jinja2 engine, export to JSON
```bash
python vectorcraft.py -m ssti --type Jinja2 --export json
```

### 9. Suppress banner and enable verbose logging
```bash
python vectorcraft.py --no-banner --verbose -m cmdi
```

---

## Project Structure

```
VectorCraft/
├── vectorcraft.py          # Main entry point (banner + CLI dispatch)
├── source/                 # Core modules
│   ├── cli.py              # Argument parsing, main logic
│   ├── base.py             # Active configuration display
│   ├── encoder.py          # Encoding functions
│   ├── exporter.py         # JSON/TXT/CSV export
│   ├── obfuscator.py       # Obfuscation techniques
│   ├── utils.py            # Logging, coloured output, safe file writing
│   └── __init__.py
├── modules/                # Payload generators
│   ├── xss.py
│   ├── sqli.py
│   ├── cmdi.py
│   ├── ssti.py
│   └── __init__.py
├── requirements.txt        # Dependencies
└── README.md
```

---

## Important Notes

- **All payloads are inert** – they are **templates** and **do not execute**.
- This tool is intended **only** for authorised security testing, education, and defensive research.
- The authors assume **no liability** for misuse.

---

## License

Educational use only – not for production or malicious purposes.

---
