import time
import os
import sys

tipo = sys.argv[1] if len(sys.argv) > 1 else "DESCONOCIDA"

print(f"[{tipo}] PID: {os.getpid()} iniciado")

inicio = time.time()

resultado = 0
for i in range(1, 120_000_000):
    resultado += i * i

fin = time.time()

print(f"[{tipo}] PID: {os.getpid()} terminó en {fin - inicio:.2f} segundos")