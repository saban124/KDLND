import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Atık sınıflandırma sözlüğü
waste_dict = {
    "cam": "♻️ **Cam Kutusu** — Şişeler, kavanozlar vb.",
    "plastik": "🧴 **Plastik Kutusu** — Pet şişeler, plastik ambalajlar",
    "kağıt": "📄 **Kağıt Kutusu** — Gazeteler, dergiler, karton kutular",
    "metal": "🪙 **Metal Kutusu** — Konserve kutuları, tenekeler",
    "pil": "🔋 **Tehlikeli Atık Kutusu** — Piller, bataryalar",
    "organik": "🍎 **Organik Atık Kutusu** — Yiyecek artıkları, bitkiler",
    "elektronik": "💻 **Elektronik Atık Kutusu** — Bozuk cihazlar, kablolar"
}

@bot.event
async def on_ready():
    print(f"✅ Bot giriş yaptı: {bot.user}")

@bot.command()
async def atik(ctx, *, atik_adi: str):
    atik_adi = atik_adi.lower()

    # Basit kelime eşleştirme
    for anahtar, kutu in waste_dict.items():
        if anahtar in atik_adi:
            await ctx.send(f"{ctx.author.mention} {atik_adi} ➡️ {kutu}")
            return
    
    await ctx.send(f"{ctx.author.mention} Bu atık türü tanınmadı 😕 Lütfen daha genel bir isim deneyin (ör: 'plastik şişe').")

bot.run("BOT_TOKENİNİ_BURAYA_YAZ")
