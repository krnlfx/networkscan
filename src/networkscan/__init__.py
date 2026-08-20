"""NetworkScan: Lists active hosts on a local subnet and their open ports."""

__version__ = "1.0.0"

from .core import run
from .cli import main

__all__ = ["main", "run", "__version__"]