from telegram import Update
from telegram.ext import ContextTypes

from app.keyboards.main_menu import get_main_menu


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "🚔 CAMINHO DA FARDA\n\n"
        "Bem-vindo ao Sistema de Questões!\n\n"
        "Escolha uma opção abaixo:",
        reply_markup=get_main_menu()
    )