import asyncio
from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, ContextTypes, filters

TOKEN = "8735637059:AAE7qBr-h1ouMO2yMMqTXGPqy6kEswHhPwc"
TIMEOUT = 60

tasks = {}
chat_managers = {}
chat_teamleads = {}

async def set_manager(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    chat_id = update.message.chat_id
    user_id = update.message.from_user.id

    chat_managers[chat_id] = user_id

    await context.bot.send_message(
        chat_id=chat_id,
        text="Ти менеджер цього чату ✅"
    )

async def set_teamlead(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    chat_id = update.message.chat_id
    user_id = update.message.from_user.id

    chat_teamleads[chat_id] = user_id

    await context.bot.send_message(
        chat_id=chat_id,
        text="Ти тімлід цього чату 🔥"
    )

async def check_reply(chat_id, context):
    await asyncio.sleep(TIMEOUT)

    teamlead_id = chat_teamleads.get(chat_id)
    if teamlead_id:
        await context.bot.send_message(
            chat_id,
            f"⚠️ <a href='tg://user?id={teamlead_id}'>Тімлід</a>, менеджер не відповів!",
            parse_mode="HTML"
        )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    user_id = update.message.from_user.id
    chat_id = update.message.chat_id
    manager_id = chat_managers.get(chat_id)

    if manager_id and user_id == manager_id:
        if chat_id in tasks:
            tasks[chat_id].cancel()
        return

    if chat_id in tasks:
        tasks[chat_id].cancel()

    task = asyncio.create_task(check_reply(chat_id, context))
    tasks[chat_id] = task

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("setmanager", set_manager))
    app.add_handler(CommandHandler("setteamlead", set_teamlead))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

    app.run_polling()

if __name__ == "__main__":
    main()