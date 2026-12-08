# Se ejecuta al abrir Mqueen.exe, antes que main.py. Un .exe sin consola no tiene dónde escribir
# los mensajes de error; sin esto, traceback.print_exc() fallaría y la red de seguridad no avisaría.
import os
import sys

if sys.stdout is None:
    sys.stdout = open(os.devnull, "w", encoding="utf-8")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w", encoding="utf-8")
