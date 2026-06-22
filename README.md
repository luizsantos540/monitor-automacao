# Automated System & Crypto Monitor / Monitor Automatizado de Sistema e Criptomoedas

<p align="center">
  <a href="#en-us-english">English</a> | 
  <a href="#pt-br-português">Português</a>
</p>

---

EN-US (English)

An automated background monitoring script written in Python that tracks hardware performance metrics while concurrently fetching active cryptocurrency market valuations from external web APIs. It communicates directly with the OS layer to trigger real-time notification alerts using customizable cooldown states.

This is the fourth project in my personal portfolio, built to demonstrate background task automation, system state evaluation, and desktop environment integration.

 🚀 Features

- **Hardware Analytics:** Continuous tracking of system CPU usage and virtual RAM metrics.
- **Web Data Synchronization:** Real-time data ingestion targeting cryptocurrency market assets through public REST endpoints.
- **Desktop Alert Integration:** Native system notifications using the OS notification engine to dispatch visual telemetry data.
- **Notification Cooldown Logic:** Custom state-tracking algorithms using UNIX timestamps to prevent notification flooding and system performance overhead.

 🛠️ Technologies Used

- **Python 3**
- **PSUtil Library** (Process and system utilities handler)
- **Plyer Library** (Platform-independent desktop notification wrapper)
- **Requests Library** (HTTP request protocol handler)
- **Git & GitHub**

 📖 What I Learned From This Project

- **State Machinery & Cooldowns:** Developing delta-time logging algorithms (`time.time()`) to enforce throttle limits on automated alerts.
- **Concurrent Scope Monitoring:** Structuring continuous operational execution blocks (`while True`) to evaluate local metrics alongside external cloud network data.
- **Operating System Interoperability:** Interfacing Python runtime abstractions directly with the host machine's notification sub-systems.

🔧 How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/luizsantos540/monitor-automacao.git

Navigate to the project directory:

Bash
cd monitor-automacao

Install dependencies:

Bash
pip install psutil plyer requests

Run the script:

Bash
python main.py

--
PT-BR (Português)
Um script automatizado de monitoramento em segundo plano desenvolvido em Python que rastreia métricas de desempenho de hardware ao mesmo tempo em que consome cotações do mercado de criptomoedas via APIs externas. O sistema interage diretamente com a camada do sistema operacional para disparar alertas visuais em tempo real utilizando lógicas de controle de repetição.

Este é o quarto projeto do meu portfólio pessoal, projetado para demonstrar automação de tarefas em segundo plano, avaliação de estados do sistema e integração com o ambiente de desktop.

🚀 Funcionalidades
Métricas de Hardware: Monitoramento contínuo do uso de processamento da CPU e consumo de memória RAM.

Sincronização com a Web: Captura de dados em tempo real sobre ativos do mercado financeiro por meio de endpoints REST públicos.

Integração de Alertas Desktop: Despacho de notificações nativas integradas ao sistema operacional para exibição de telemetria visual.

Lógica de Cooldown de Alertas: Algoritmos de controle baseados em timestamps UNIX para evitar o disparo massivo de pop-ups e sobrecarga visual.

🛠️ Technologies Used / Tecnologias Utilizadas
Python 3

Biblioteca PSUtil (Manipulador de processos e utilitários do sistema)

Biblioteca Plyer (Interface multiplataforma para notificações de desktop)

Biblioteca Requests (Cliente HTTP para comunicação web)

Git & GitHub

📖 O que Aprendi com Este Projeto
Máquinas de Estado & Cooldowns: Desenvolvimento de algoritmos de controle de tempo delta (time.time()) para aplicar limites de repetição em execuções automatizadas.

Monitoramento de Escopos Concorrentes: Estruturação de loops contínuos de execução (while True) capazes de avaliar métricas do host local em paralelo a dados em nuvem.

Interoperabilidade com Sistemas Operacionais: Acoplamento de scripts Python diretamente aos subsistemas internos de janelas do usuário.

🔧 Como Executar
Clone este repositório:

Bash
git clone https://github.com/luizsantos540/monitor-automacao.git

Acesse o diretório do projeto:

Bash
cd monitor-automacao

Instale as dependências:

Bash
pip install psutil plyer requests

Execute o script:

Bash
python main.py