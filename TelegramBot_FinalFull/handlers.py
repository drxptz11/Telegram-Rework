"""
Handler functions for the Telegram bot.
Contains all message handlers and callback functions.
"""

import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import CallbackContext
from config import MARKETING_MESSAGE, PAYMENT_URL, PACK_PRICE

logger = logging.getLogger(__name__)

def start_handler(update: Update, context: CallbackContext) -> None:
    """
    Handler for the /start command.
    Sends a marketing message with an inline keyboard button for purchasing.
    """
    try:
        # Create inline keyboard with purchase button
        keyboard = [
            [InlineKeyboardButton("🛒 Comprar pack", url=PAYMENT_URL)]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        # Send the marketing message with the inline keyboard
        update.message.reply_text(
            text=MARKETING_MESSAGE,
            reply_markup=reply_markup,
            parse_mode='HTML'
        )
        
        # Log the interaction
        user = update.effective_user
        logger.info(f"User {user.id} ({user.username}) started the bot")
        
    except Exception as e:
        logger.error(f"Erro no handler /start: {e}")
        # Send error message to user
        update.message.reply_text(
            "❌ Ocorreu um erro. Tente novamente em alguns segundos."
        )

def button_handler(update: Update, context: CallbackContext) -> None:
    """
    Handler for inline keyboard button callbacks.
    Logs button interactions for analytics.
    """
    try:
        query = update.callback_query
        user = update.effective_user
        
        # Answer the callback query to remove the loading state
        query.answer()
        
        # Log the button interaction
        logger.info(f"User {user.id} ({user.username}) clicked button: {query.data}")
        
    except Exception as e:
        logger.error(f"Erro no handler de botão: {e}")

def error_handler(update: Update, context: CallbackContext) -> None:
    """
    Error handler for the bot.
    Logs errors and provides user feedback when possible.
    """
    logger.error(f"Update {update} causou erro: {context.error}")
    
    # Try to send error message to user if update contains a message
    try:
        if update and update.effective_message:
            update.effective_message.reply_text(
                "❌ Ocorreu um erro interno. Nossa equipe foi notificada."
            )
    except Exception as e:
        logger.error(f"Não foi possível enviar mensagem de erro: {e}")
