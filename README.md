# 🎵 Sistema Musical Wi-Fi

Sistema desenvolvido em Python para sincronização e reprodução de faixas musicais em múltiplos dispositivos conectados na mesma rede Wi-Fi.

O projeto foi criado para resolver um problema real: permitir que diferentes integrantes de um grupo musical ou trio escutem suas respectivas vozes (1º Tenor, 2º Tenor, Barítono e Playback) em celulares diferentes ao mesmo tempo, com controle centralizado.

---

## 🚀 Funcionalidades

- Reprodução individual por faixa
- Reprodução simultânea em múltiplos dispositivos
- Controle centralizado
- Iniciar todos
- Pausar todos
- Parar todos
- Interface web responsiva
- Comunicação em tempo real
- Funcionamento em rede local (Wi-Fi)

---

## 🛠 Tecnologias utilizadas

- Python
- Flask
- Flask-SocketIO
- HTML5
- CSS3
- JavaScript
- Socket.IO

---


## ⚙ Instalação

Clone o repositório:

```bash
git clone https://github.com/SEU-USUARIO/sistema-musical.git
```

Entre na pasta:

```bash
cd sistema-musical
```

Instale as dependências:

```bash
pip install flask flask-socketio simple-websocket
```

Execute:

```bash
python app.py
```

---

## 📱 Como usar

1. Conecte todos os dispositivos no mesmo Wi-Fi

2. Execute o servidor:

```bash
python app.py
```

3. Abra no celular:

```text
http://IP_DO_SERVIDOR:5000
```

Exemplo:

```text
http://10.0.0.106:5000
```

4. Escolha a faixa desejada

5. Clique em:

- Carregar áudio
- Testar áudio
- Iniciar todos

---

## 💡 Desafios encontrados

Durante o desenvolvimento foram enfrentados desafios relacionados a:

- Sincronização entre dispositivos
- Reprodução simultânea
- Comunicação em tempo real
- Alinhamento de faixas musicais
- Controle remoto via rede local

---

## 🔮 Melhorias futuras

- Aplicativo Android
- QR Code automático para conexão
- Controle individual de volume
- Sincronização mais precisa
- Upload de novas músicas
- Painel administrativo
- Suporte a múltiplos grupos musicais

---

## 👨‍💻 Autor

Carlos Daniel Araujo Santos

Estudante de Bacharelado em Sistemas de Informação — IFNMG Campus Januária

LinkedIn:
(Adicionar link)

GitHub:
(Adicionar link)