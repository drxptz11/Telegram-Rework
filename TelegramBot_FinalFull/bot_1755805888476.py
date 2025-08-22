from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
import os

# Pega o token das variáveis de ambiente (Secrets)
TOKEN = os.getenv("BOT_TOKEN")

def handle_message(update, context):
    # botão "Comprar pack"
    keyboard = [[InlineKeyboardButton("🛒 Comprar pack", url="https://go.pepperpay.com.br/fsvze")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    mensagem = (
        "Se você tá aqui, é porque quer ver TUDO sem censura, né? 😈\n"
        "Então se prepara, porque aqui eu mostro o que ninguém mais vê…\n\n"
        "💋 Vídeos bem safados, packs quentinhos e exclusivos\n"
        "📸 Bastidores do meu dia a dia + nudes sem filtro\n"
        "🧼 Nada de conteúdo reciclado — é tudo feito pra te deixar duro MESMO\n"
        "🎥 Spoilers das minhas gravações e surpresinhas no PV\n"
        "😈 Sem frescura, sem mimimi, só putaria de qualidade\n\n"
        "⚠️ Proibido para curiosos. Aqui é só pra quem aguenta 🔞\n\n"
        "👉 Entrou, se viciou. Saiu… vai bater arrependido 🍆💦\n\n"
        "🔥 Pack exclusivo disponível!\n\n"
        "💵 Valor: R$ 24,99"
    )

    # Envia foto com a mensagem como legenda
    with open('marketing_image.png', 'rb') as photo:
        update.message.reply_photo(photo=photo, caption=mensagem, reply_markup=reply_markup)
    
    # Envia instruções de pagamento em mensagem separada
    payment_instruction = "Após o pagamento enviar comprovante para @lunapanov"
    update.message.reply_text(payment_instruction)


def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    # Responde a qualquer mensagem de texto
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))
    
    # Também responde ao comando /start
    dp.add_handler(CommandHandler("start", handle_message))
    

    print("🤖 Bot iniciado...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
