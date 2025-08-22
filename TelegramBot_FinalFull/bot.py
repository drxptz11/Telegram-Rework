#!/usr/bin/env python3
"""
Telegram Marketing Bot
A Python bot that sends marketing messages with payment links using inline keyboards.
"""

import logging
import os
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler
from handlers import start_handler, button_handler, error_handler

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def main():
    """Main function to start the bot."""
    # Get bot token from environment variables
    token = os.getenv("BOT_TOKEN")
    
    if not token:
        logger.error("BOT_TOKEN environment variable not found!")
        raise ValueError("BOT_TOKEN must be set as an environment variable")
    
    try:
        # Create the Updater and pass it your bot's token
        updater = Updater(token, use_context=True)
        
        # Get the dispatcher to register handlers
        dp = updater.dispatcher
        
        # Add command handlers
        dp.add_handler(CommandHandler("start", start_handler))
        
        # Add callback query handler for button interactions
        dp.add_handler(CallbackQueryHandler(button_handler))
        
        # Add error handler
        dp.add_error_handler(error_handler)
        
        logger.info("🤖 Bot iniciado com sucesso!")
        
        # Start the Bot
        updater.start_polling()
        
        # Run the bot until you press Ctrl-C or the process receives SIGINT,
        # SIGTERM or SIGABRT. This should be used most of the time, since
        # start_polling() is non-blocking and will stop the bot gracefully.
        updater.idle()
        
    except Exception as e:
        logger.error(f"Erro ao iniciar o bot: {e}")
        raise

if __name__ == '__main__':
    main()
