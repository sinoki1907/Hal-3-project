# TLI Portfolio Telegram Bot

Telegram üzerinden portfolio bilgilerinizi sunan interaktif bir bot.

## Özellikler

- **Hakkımda** - Kişisel bilgiler ve bio
- **Yetenekler** - Teknik beceriler listesi
- **Projeler** - GitHub projeleri ve açıklamaları
- **İletişim** - İletişim bilgileri
- Inline butonlarla kolay navigasyon

## Kurulum

1. Bağımlılıkları yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

2. `.env` dosyası oluşturun:
   ```bash
   cp .env.example .env
   ```

3. [BotFather](https://t.me/BotFather) üzerinden bot token alın ve `.env` dosyasına ekleyin.

4. `config.py` dosyasındaki portfolio bilgilerini kendi bilgilerinizle güncelleyin.

5. Botu başlatın:
   ```bash
   python bot.py
   ```

## Komutlar

| Komut | Açıklama |
|-------|----------|
| `/start` | Botu başlat |
| `/about` | Hakkımda |
| `/skills` | Yetenekler |
| `/projects` | Projeler |
| `/contact` | İletişim |
| `/help` | Yardım |
