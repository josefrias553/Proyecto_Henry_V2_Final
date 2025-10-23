import logging
import sys
from typing import Optional

_DEFAULT_FORMAT = "%(asctime)s %(levelname)s [%(name)s] %(message)s"

def configure_logging(level: int = logging.INFO,
                      fmt: str = _DEFAULT_FORMAT,
                      handler: Optional[logging.Handler] = None) -> None:
    root = logging.getLogger()
    if root.handlers:
        return  # Ya configurado, evita duplicar handlers

    root.setLevel(level)
    handler = handler or logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter(fmt)
    handler.setFormatter(formatter)
    root.addHandler(handler)

def get_logger(name: str) -> logging.Logger:
    # Conveniencia para obtener un logger con el nombre dado.
    return logging.getLogger(name)