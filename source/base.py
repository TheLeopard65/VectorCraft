from .utils import console

def print_config(args):
    """Display the effective configuration (non-default flags) in a clean format."""
    config_items = [
        ("-m/--module", "Module", "module"),
        ("--db", "Database", "db"),
        ("--type", "Type", "type"),
        ("--context", "Context", "context"),
        ("--platform", "Platform", "platform"),
        ("--random", "Random selection", "random"),
        ("--count", "Limit count", "count"),
        ("--encode", "Encoding", "encode"),
        ("--obfuscate", "Obfuscation", "obfuscate"),
        ("--export", "Export format", "export"),
        ("--output", "Output file", "output"),
    ]

    active = []
    for flag, label, attr in config_items:
        val = getattr(args, attr, None)
        if val is not None and val is not False:
            if attr == "random" and val == 1 and args.random == 1:
                active.append(f"{label}: {val} (default: 1)")
            else: active.append(f"{label}: {val}")

    if not active: console.print("[yellow]No active flags (using defaults)[/]")
    else:
        console.print("[bold cyan]## Active Configuration:[/]")
        for item in active: console.print(f"  +--> {item}")

    console.print("------------------------------------------------------------")
