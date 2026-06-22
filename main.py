import time
from plyer import notification
import psutil


def checar_sistema(ultimo_alerta):
    uso_cpu = psutil.cpu_percent(interval=1)
    uso_memoria = psutil.virtual_memory().percent

    print(f"[MONITOR] CPU: {uso_cpu}% | Memoria RAM: {uso_memoria}%")

    limite = 80.0
    tempo_atual = time.time()

    if uso_cpu > limite or uso_memoria > limite:
        if tempo_atual - ultimo_alerta > 60:
            disparar_alerta(uso_cpu, uso_memoria)
            return tempo_atual

    return ultimo_alerta


def disparar_alerta(cpu, memoria):
    notification.notify(
        title="Alerta de Hardware",
        message=f"CPU: {cpu}% | RAM: {memoria}%",
        app_name="Monitor",
        timeout=5,
    )


print("Iniciando monitoramento...")
timestamp_alerta = 0

try:
    while True:
        timestamp_alerta = checar_sistema(timestamp_alerta)
        time.sleep(5)
except KeyboardInterrupt:
    print("\nMonitoramento encerrado.")