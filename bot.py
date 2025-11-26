from telegram.ext import Application, CommandHandler, MessageHandler, filters
from handlers import start, help_command, status, reset, echo
from storage import load_users

API_KEY = "ключ сюда"


def main():
    load_users()

    app = Application.builder().token(API_KEY).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("reset", reset))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    app.run_polling()


if __name__ == "__main__":
    main()