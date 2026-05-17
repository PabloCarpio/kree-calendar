"""Punto de entrada de Kree Calendar."""

import sys
import os

# Asegurar que el directorio raíz del proyecto esté en el path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.gui.main_window import MainWindow


def main() -> None:
    """Inicia la aplicación Kree Calendar."""
    try:
        app = MainWindow()
        app.mainloop()
    except Exception as exc:
        print(f"Error fatal al iniciar Kree Calendar: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
