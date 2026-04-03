"""Bot configuration and portfolio data."""

# Portfolio bilgileri - kendi bilgilerinizle güncelleyin
PORTFOLIO = {
    "name": "TLI Portfolio",
    "title": "Yazılım Geliştirici",
    "bio": (
        "Merhaba! Ben bir yazılım geliştirici olarak web, mobil ve bot geliştirme "
        "alanlarında çalışıyorum. Modern teknolojilerle yenilikçi çözümler üretiyorum."
    ),
    "skills": [
        "Python", "JavaScript", "TypeScript",
        "React", "Node.js", "Django",
        "PostgreSQL", "MongoDB", "Redis",
        "Docker", "Git", "Linux",
    ],
    "projects": [
        {
            "name": "Hal-3 Project",
            "description": "Yapay zeka destekli otomasyon projesi.",
            "tech": "Python, AI/ML",
            "url": "https://github.com/sinoki1907/hal-3-project",
        },
        {
            "name": "Portfolio Bot",
            "description": "Telegram üzerinden portfolio sunan interaktif bot.",
            "tech": "Python, python-telegram-bot",
            "url": "https://github.com/sinoki1907/hal-3-project",
        },
    ],
    "contact": {
        "github": "https://github.com/sinoki1907",
        "email": "sinoki1907@example.com",
    },
}

# Bot mesajları
MESSAGES = {
    "welcome": (
        "👋 *Hoş geldiniz!*\n\n"
        "Ben *{name}* portfolio botuyum.\n"
        "{bio}\n\n"
        "Aşağıdaki butonları kullanarak bilgilerime göz atabilirsiniz."
    ),
    "about": (
        "📋 *Hakkımda*\n\n"
        "*İsim:* {name}\n"
        "*Ünvan:* {title}\n\n"
        "{bio}"
    ),
    "skills": "🛠 *Yetenekler*\n\n{skills_list}",
    "projects": "📂 *Projeler*\n\n{projects_list}",
    "contact": "📬 *İletişim*\n\n{contact_list}",
    "help": (
        "ℹ️ *Komutlar*\n\n"
        "/start - Botu başlat\n"
        "/about - Hakkımda\n"
        "/skills - Yetenekler\n"
        "/projects - Projeler\n"
        "/contact - İletişim\n"
        "/help - Yardım"
    ),
}
