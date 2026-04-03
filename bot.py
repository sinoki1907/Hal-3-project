"""TLI Portfolio Telegram Bot."""

import logging
import os

from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

from config import MESSAGES, PORTFOLIO

load_dotenv()

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def get_main_keyboard() -> InlineKeyboardMarkup:
    """Ana menü klavyesi."""
    keyboard = [
        [
            InlineKeyboardButton("📋 Hakkımda", callback_data="about"),
            InlineKeyboardButton("🛠 Yetenekler", callback_data="skills"),
        ],
        [
            InlineKeyboardButton("📂 Projeler", callback_data="projects"),
            InlineKeyboardButton("📬 İletişim", callback_data="contact"),
        ],
        [InlineKeyboardButton("ℹ️ Yardım", callback_data="help")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_back_keyboard() -> InlineKeyboardMarkup:
    """Geri butonu klavyesi."""
    keyboard = [[InlineKeyboardButton("🔙 Ana Menü", callback_data="start")]]
    return InlineKeyboardMarkup(keyboard)


def format_welcome() -> str:
    return MESSAGES["welcome"].format(
        name=PORTFOLIO["name"],
        bio=PORTFOLIO["bio"],
    )


def format_about() -> str:
    return MESSAGES["about"].format(
        name=PORTFOLIO["name"],
        title=PORTFOLIO["title"],
        bio=PORTFOLIO["bio"],
    )


def format_skills() -> str:
    skills_list = "\n".join(f"• {skill}" for skill in PORTFOLIO["skills"])
    return MESSAGES["skills"].format(skills_list=skills_list)


def format_projects() -> str:
    lines = []
    for p in PORTFOLIO["projects"]:
        lines.append(
            f"*{p['name']}*\n"
            f"  {p['description']}\n"
            f"  Teknoloji: {p['tech']}\n"
            f"  🔗 [GitHub]({p['url']})\n"
        )
    return MESSAGES["projects"].format(projects_list="\n".join(lines))


def format_contact() -> str:
    contact = PORTFOLIO["contact"]
    contact_list = ""
    if "github" in contact:
        contact_list += f"🐙 [GitHub]({contact['github']})\n"
    if "email" in contact:
        contact_list += f"📧 {contact['email']}\n"
    return MESSAGES["contact"].format(contact_list=contact_list)


SECTION_FORMATTERS = {
    "start": (format_welcome, get_main_keyboard),
    "about": (format_about, get_back_keyboard),
    "skills": (format_skills, get_back_keyboard),
    "projects": (format_projects, get_back_keyboard),
    "contact": (format_contact, get_back_keyboard),
    "help": (lambda: MESSAGES["help"], get_back_keyboard),
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """'/start' komutu."""
    await update.message.reply_text(
        format_welcome(),
        parse_mode="Markdown",
        reply_markup=get_main_keyboard(),
    )


async def command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Komut handler'ı (about, skills, projects, contact, help)."""
    cmd = update.message.text.lstrip("/").split("@")[0]
    if cmd in SECTION_FORMATTERS:
        fmt, kb = SECTION_FORMATTERS[cmd]
        await update.message.reply_text(
            fmt(), parse_mode="Markdown", reply_markup=kb()
        )


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Inline buton callback'i."""
    query = update.callback_query
    await query.answer()
    data = query.data

    if data in SECTION_FORMATTERS:
        fmt, kb = SECTION_FORMATTERS[data]
        await query.edit_message_text(
            fmt(), parse_mode="Markdown", reply_markup=kb()
        )


def main() -> None:
    """Botu başlat."""
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        logger.error("TELEGRAM_BOT_TOKEN bulunamadı! .env dosyasını kontrol edin.")
        return

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    for cmd in ("about", "skills", "projects", "contact", "help"):
        app.add_handler(CommandHandler(cmd, command_handler))
    app.add_handler(CallbackQueryHandler(button_callback))

    logger.info("Bot başlatılıyor...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
