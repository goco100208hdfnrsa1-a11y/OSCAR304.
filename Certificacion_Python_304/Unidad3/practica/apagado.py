import subprocess
from datetime import datetime,timedelta
from math import ceil
ahora = datetime.now()
ahora_apagado =ahora.replace(hour=22, minute=0, second=0, microsecond=0)
if ahora_apagado <= ahora:
    ahora_apagado +=timedelta(days=1)
    segundos = ceil((ahora_apagado - ahora).total_seconds())
    subprocess.run(["shutdown", "/s", "/t", str(segundos)],check=True)
    print(f"Apagado programado para el {ahora_apagado:%d/%m/%Y a las %H:%M}.")