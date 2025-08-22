"""
Configuration file for the Telegram marketing bot.
Contains all bot settings, messages, and URLs.
"""

import os

# Bot configuration
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# Payment configuration
PAYMENT_URL = "https://go.pepperpay.com.br/fsvze"
PACK_PRICE = "R$ 24,99"

# Marketing message template
MARKETING_MESSAGE = """Se você tá aqui, é porque quer ver TUDO sem censura, né? 😈
Então se prepara, porque aqui eu mostro o que ninguém mais vê…

💋 Vídeos bem safados, packs quentinhos e exclusivos
📸 Bastidores do meu dia a dia + nudes sem filtro
🧼 Nada de conteúdo reciclado — é tudo feito pra te deixar duro MESMO
🎥 Spoilers das minhas gravações e surpresinhas no PV
😈 Sem frescura, sem mimimi, só putaria de qualidade

⚠️ Proibido para curiosos. Aqui é só pra quem aguenta 🔞

👉 Entrou, se viciou. Saiu… vai bater arrependido 🍆💦

🔥 Pack exclusivo disponível!

💵 Valor: {price}""".format(price=PACK_PRICE)

# Additional bot settings
MAX_MESSAGE_LENGTH = 4096
RETRY_ATTEMPTS = 3
TIMEOUT_SECONDS = 30
