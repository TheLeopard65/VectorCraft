import json
import csv
from .utils import safe_write_file, console

def export_json(payloads, filename):
    safe_write_file(filename, json.dumps(payloads, indent=4))
    console.print(f"[green][+] Exported JSON to {filename}[/]")

def export_txt(payloads, filename):
    content = ""
    for p in payloads:
        content += f"Type: {p['type']}\n"
        content += f"Payload: {p['payload']}\n"
        content += f"Description: {p['description']}\n"
        if 'database' in p: content += f"Database: {p['database']}\n"
        content += "-" * 50 + "\n"
    safe_write_file(filename, content)
    console.print(f"[green][+] Exported TXT to {filename}[/]")

def export_csv(payloads, filename):
    # Determine all possible keys across payloads
    fieldnames = set()
    for p in payloads:
        fieldnames.update(p.keys())
    fieldnames = sorted(fieldnames)
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(payloads)
    console.print(f"[green][+] Exported CSV to {filename}[/]")
