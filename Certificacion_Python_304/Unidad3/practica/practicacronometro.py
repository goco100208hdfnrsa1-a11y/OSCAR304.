from datetime import datetime,timedelta
ahora= datetime.now()
ahora_apagado = ahora.replace(hour=22, minute=0, second=0, microsecond=0)
if ahora_apagado <=ahora:
    ahora_apagado += timedelta(days=1)
    segundos = int((ahora_apagado - ahora).total_seconds())