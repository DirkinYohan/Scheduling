import subprocess
import psutil
import time

p1 = subprocess.Popen(["python", "procesos.py", "BAJA"])
p2 = subprocess.Popen(["python", "procesos.py", "ALTA"])


time.sleep(1)

proc1 = psutil.Process(p1.pid)
proc2 = psutil.Process(p2.pid)


proc1.cpu_affinity([0])
proc2.cpu_affinity([0])


proc1.nice(psutil.IDLE_PRIORITY_CLASS)

proc2.nice(psutil.REALTIME_PRIORITY_CLASS)

print(f"PID {p1.pid} → BAJA prioridad (CPU 0)")
print(f"PID {p2.pid} → TIEMPO REAL (CPU 0)")

p1.wait()
p2.wait()

print("\n✔ Comparación finalizada (mismo núcleo)")