# Se ejecuta al abrir Mqueen.exe, antes que main.py. Un .exe sin consola no tiene dónde escribir
# los mensajes de error: aquí se mandan a %TEMP%\Mqueen_errores.txt para poder revisarlos.
import faulthandler
import os
import sys
import tempfile

if sys.stdout is None or sys.stderr is None:
    registro = open(os.path.join(tempfile.gettempdir(), "Mqueen_errores.txt"), "w", encoding="utf-8", buffering=1)
    if sys.stdout is None:
        sys.stdout = registro
    if sys.stderr is None:
        sys.stderr = registro
    # También anota los cierres bruscos (errores fuera de Python, por ejemplo de Qt)
    faulthandler.enable(registro)
