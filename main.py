import time
from plyer import notification
import psutil
import requests


def checar_sistema(ultimo_alerta):
    uso_cpu = psutil.cpu_percent(interval=1)
    uso_memoria = psutil.virtual_memory().percent

    print(f"[MONITOR] CPU: {uso_cpu}% | Memoria RAM: {uso_memoria}%")

    limite = 80.0
    tempo_atual = time.time()

    if uso_cpu > limite or uso_memoria > limite:
        if tempo_atual - ultimo_alerta > 60:
            disparar_alerta("Alerta de Hardware", f"CPU: {uso_cpu}% | RAM: {uso_memoria}%")
            return tempo_atual

    return ultimo_alerta


def checar_bitcoin():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        resposta = requests.get(url)
        dados = resposta.json()
        preco = dados.get("bitcoin", {}).get("usd")

        print(f"[MERCADO] Bitcoin: ${preco:,} USD")

    except Exception:
        print("[ERRO] Nao foi possivel obter a cotacao do Bitcoin.")


def disparar_alerta(titulo, mensagem):
    notification.notify(title=titulo, message=mensagem, app_name="Monitor", timeout=5)


print("Iniciando monitoramento completo...")
timestamp_alerta = 0

try:
    while True:
        timestamp_alerta = checar_sistema(timestamp_alerta)
        checar_bitcoin()
        print("-" * 40)
        time.sleep(10)
except KeyboardInterrupt:
    print("\nMonitoramento encerrado.")