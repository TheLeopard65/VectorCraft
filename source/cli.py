import argparse
import json
import sys
import random
from typing import List, Dict, Any
from datetime import datetime

from .encoder import encode_payload
from .exporter import export_json, export_txt, export_csv
from .obfuscator import obfuscate_payload
from .utils import log_info, log_debug, log_error, console
from .base import print_config
from modules import xss, sqli, cmdi, ssti

VERSION = "2.0.0"
DETAILS = """
- Educational Payload Generation Framework (Simulation Only)
- This tool generates SAFE & NON-EXECUTING payload templates
- for defensive security research & laboratory environments.
------------------------------------------------------------
"""

class CustomHelpFormatter(argparse.RawTextHelpFormatter): pass

def run_cli(argv=None):
    parser = argparse.ArgumentParser(
        prog="vectorcraft",
        formatter_class=lambda prog: CustomHelpFormatter(prog, max_help_position=65),
        usage=argparse.SUPPRESS,
        description=DETAILS,
        add_help=False
    )

    # General Options
    general = parser.add_argument_group("[#] General Options")
    general.add_argument('-h', '--help', action='help', default=argparse.SUPPRESS, help='Show this help message and exit')
    general.add_argument("--list-modules", action="store_true", help="List available modules and exit")
    general.add_argument("--info", metavar="MODULE", help="Show detailed info about a module (xss, sqli, cmdi, ssti)")

    # Core Options
    core = parser.add_argument_group("[#] Core Options")
    core.add_argument("-m", "--module", choices=["xss", "sqli", "cmdi", "ssti"], help="To select the type of payloads you need")
    core.add_argument("--db", choices=["mysql", "postgres", "mssql", "mariadb", "sqlite3", "oracle"], help="Specify backend database (only for SQLi Module). If omitted, all databases are included.")
    core.add_argument("--random", metavar="N", type=int, nargs='?', const=1, help="Select N random payloads. Overrides filters except --module and --db.")
    core.add_argument("--count", type=int, help="Limit number of output payloads (useful with --random)")

    # Filter Options
    filters_group = parser.add_argument_group("[#] Filter Options")
    filters_group.add_argument("--type", help="Specify filter by payload type/subtype.")
    filters_group.add_argument("--context", choices=["html", "javascript", "attribute"], help="Filter by injection context (XSS only)")
    filters_group.add_argument("--platform", choices=["web", "linux", "windows"], help="Specify to filter by target platform")

    # Transformations
    transform = parser.add_argument_group("[#] Transformations")
    transform.add_argument("--encode", choices=["url", "base64", "hex", "rot13"], help="Specify to apply encoding to payloads")
    transform.add_argument("--obfuscate", choices=["comment", "case", "whitespace"], help="Specify to apply obfuscation technique")

    # Export Options
    export = parser.add_argument_group("[#] Export Options")
    export.add_argument("--export", choices=["json", "txt", "csv"], help="Specify the Export format")
    export.add_argument("--output", help="Set custom output filename")
    args = parser.parse_args(argv)

    # Helper for default output filename
    def default_output_filename(module, export_format):
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        return f"{module}_payloads_{timestamp}.{export_format}"

    # Handle info / list-modules first
    if args.list_modules:
        list_modules()
        return
    if args.info:
        show_module_info(args.info)
        return

    # Validate required module
    if not args.module:
        parser.error("the following arguments are required: -m/--module (unless using --list-modules or --info)")

    # Validation logic
    if args.db and args.module != "sqli":
        parser.error("The --db option can only be used with the 'sqli' module.")
    if args.context and args.module != "xss":
        parser.error("The --context option can only be used with the 'xss' module.")
    if args.module == "ssti" and args.context:
        log_info("Note: --context is ignored for SSTI module (use --type instead)")

    print_config(args)

    # Build filters
    filters = {}
    if args.type: filters['type'] = args.type
    if args.context: filters['context'] = args.context
    if args.platform: filters['platform'] = args.platform

    # Generate payloads
    try:
        payloads = generate_payloads(args.module, args.db, filters)
        log_debug(f"Generated {len(payloads)} payloads before transformation")
    except Exception as e:
        log_error(f"Module execution error: {e}")
        sys.exit(1)

    # Random selection
    if args.random is not None:
        if len(payloads) == 0:
            log_error("No payloads to select from.")
            sys.exit(1)
        n = min(args.random, len(payloads))
        payloads = random.sample(payloads, n)
        log_info(f"Selected {n} random payload(s)")
    if args.count:
        payloads = payloads[:args.count]

    # Transformations
    if args.obfuscate:
        payloads = [{**p, "payload": obfuscate_payload(p["payload"], args.obfuscate, args.module)} for p in payloads]
        log_debug("Obfuscation applied")
    if args.encode:
        payloads = [{**p, "payload": encode_payload(p["payload"], args.encode)} for p in payloads]
        log_debug("Encoding applied")

    # Export or print
    if args.export == "json":
        filename = args.output or default_output_filename(args.module, "json")
        export_json(payloads, filename)
    elif args.export == "txt":
        filename = args.output or default_output_filename(args.module, "txt")
        export_txt(payloads, filename)
    elif args.export == "csv":
        filename = args.output or default_output_filename(args.module, "csv")
        export_csv(payloads, filename)
    else:
        console.print("[green][+] Generated Payload Templates:[/]")
        console.print(json.dumps(payloads, indent=2))

def generate_payloads(module: str, db_type: str = None, filters: dict = None) -> list:
    """Dispatch to appropriate module's generate_payloads function."""
    if module == "xss": return xss.generate_payloads(filters=filters)
    elif module == "sqli": return sqli.generate_payloads(db_type=db_type, filters=filters)
    elif module == "cmdi": return cmdi.generate_payloads(filters=filters)
    elif module == "ssti": return ssti.generate_payloads(filters=filters)
    else: return []

def list_modules():
    """Display available modules and payload counts."""
    modules_info = {
        "xss": len(xss.generate_payloads()),
        "sqli": len(sqli.generate_payloads(db_type="mysql")),
        "cmdi": len(cmdi.generate_payloads()),
        "ssti": len(ssti.generate_payloads())
    }
    console.print("[bold cyan]Available Modules:[/]")
    for mod, count in modules_info.items(): console.print(f"  • {mod} - {count} payloads")
    console.print("\nUse --info <module> for details and filter options.")

def show_module_info(module: str):
    """Show detailed information about a module."""
    if module not in ["xss", "sqli", "cmdi", "ssti"]:
        log_error(f"Unknown module: {module}")
        return
    console.print(f"[bold cyan]Module: {module.upper()}[/]")
    if module == "xss":
        console.print("  Filters: --type, --context, --platform")
        console.print("  Contexts: html, javascript, attribute")
    elif module == "sqli":
        console.print("  Filters: --type, --platform, --db (required)")
        console.print("  Databases: mysql, postgres, mssql, mariadb, sqlite3, oracle")
    elif module == "cmdi":
        console.print("  Filters: --type, --platform")
        console.print("  Platforms: linux, windows")
    elif module == "ssti":
        console.print("  Filters: --type, --platform")
        console.print("  Engines: jinja2, twig, freemarker")
    console.print("\nExample usage:")
    console.print(f"  vectorcraft -m {module} --type 'error' --export json")
