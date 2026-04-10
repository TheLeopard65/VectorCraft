import sys
import logging
from rich.console import Console
from rich.logging import RichHandler

# Logging setup
console = Console()
_logger = logging.getLogger("vectorcraft")
_logger.setLevel(logging.INFO)
_handler = RichHandler(console=console, show_time=False, show_path=False)
_handler.setFormatter(logging.Formatter("%(message)s"))
_logger.addHandler(_handler)

def set_verbose(verbose: bool):
    if verbose: _logger.setLevel(logging.DEBUG)
    else: _logger.setLevel(logging.INFO)

def log_info(msg): _logger.info(msg)
def log_debug(msg): _logger.debug(msg)
def log_error(msg): _logger.error(msg)
def safe_write_file(filename: str, content: str):
    """Write content to file, creating directories if needed."""
    import os
    os.makedirs(os.path.dirname(os.path.abspath(filename)), exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f: f.write(content)
