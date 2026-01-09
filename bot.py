import telebot
from telebot import types
import random
from datetime import datetime

# ===== SOZLAMALAR =====
TOKEN = "7626191628:AAGfiXFVxhm0RfLI0dItYdhxMMTB9bBOJGw"
PASS_PERCENT = 60
QUESTIONS_PER_TEST = 10

bot = telebot.TeleBot(TOKEN)

# ===== USER HOLATI =====
user_state = {}

# ===== SAVOLLAR (QIYIN + ARALASH) =====
questions = [
    {
        "q": "FOB shartida yuk portdagi kema bortiga chiqgan bolsa va shikastlansa. Kim javobgar?",
        "options": ["Sotuvchi", "Xaridor", "Transport egasi", "Kema kapitani"],
        "answer": "Xaridor"
    },
    {
        "q": "CIF shartida yuk sug‘urtasini kim to‘laydi?",
        "options": ["Xaridor", "Sotuvchi", "Agent", "Transportchi"],
        "answer": "Sotuvchi"
    },
    {
       "q": "DDP shartida bojxona rasmiylashtiruvi kim zimmasida?",
       "options": ["Sotuvchi", "Xaridor", "Transportchi", "Broker"],
       "answer": "Sotuvchi"
    },
    {
        "q": "DAP shartida bojxona rasmiylashtiruvi kim zimmasida?",
        "options": ["Sotuvchi", "Xaridor", "Transportchi", "Broker"],
        "answer": "Xaridor"
    },
    {
        "q": "1 m³ yuk 750 kg bo‘lsa, bu qanday yuk?",
        "options": ["Yengil yuk", "Oddiy yuk", "Og‘ir yuk", "Hajmli yuk"],
        "answer": "Og‘ir yuk"
    },
    {
        "q": "Packing List hujjati nimani bildiradi?",
        "options": ["Yuk tarkibi va qadoqlanishi", "To‘lov summasi va uni qadoqlanishi", "Zavod mijozga tayyorlagan price", "Qanday transportda ketyapkanligi haqida malumot"],
        "answer": "Yuk tarkibi va qadoqlanishi"
    },
    {
        "q": "Invoice hujjatining asosiy vazifasi nima?",
        "options": ["Yuk joylashuvi va sonlari", "Moliyaviy hisob-faktura", "Transport jadvali va narxlari", "yuklarni turlari va izoxlar"],
        "answer": "Moliyaviy hisob-faktura"
    },
    {
        "q": "LCL yuklarda xavf qaysi bosqichda yuqori?",
        "options": ["Zavoddan chiqishda", "Portdan chiqishda", "Yetkazib berishda", "Konsolidatsiya omborida"],
        "answer": "Konsolidatsiya omborida"
    },
    {
        "q": "FCL yukning asosiy afzalligi nimada?",
        "options": ["Arzonligi", "Tez rasmiylashuv", "Kamroq shikastlanish xavfi", "Sug‘urta talab qilinmaydi"],
        "answer": "Kamroq shikastlanish xavfi"
    },
    {
        "q": "Invoice da HS Code noto‘g‘ri ko‘rsatilsa nima bo‘lishi mumkin?",
        "options": ["Yuk haqida malumot berilmaydi", "Transport bekor bo‘ladi", "Jarima yoki qayta rasmiylashtirish", "Yuk qaytariladi"],
        "answer": "Jarima yoki qayta rasmiylashtirish"
    },
    {
        "q": "ETA nimani bildiradi?",
        "options": ["Jo‘nab ketish vaqti", "Yuk keladigan kun", "Narx malum bolgan vaqt", "Yetib kelish vaqti"],
        "answer": "Yetib kelish vaqti"
    },
    {
        "q": "Logistikada demurraj nimani anglatadi?",
        "options": ["Konteyner kechikish jarimasi", "Sug‘urta to‘lovi olinmaganda ishlatilinadi", "Broker haqi va uni undurish", "Transport narxi oshganda"],
        "answer": "Konteyner kechikish jarimasi"
    },
    {
        "q": "FOB (Free On Board) nimani anglatadi?",
        "options": [
            "Sotuvchi yukni kema bortigacha yetkazib beradi",
            "Xaridor barcha xarajatlarni to‘laydi",
            "Sotuchi tomonidan yuk portgacha yetkaziladi",
            "Sug‘urta majburiy bo‘ladi va uni sotuvchi qiladi"
        ],
        "answer": "Sotuvchi yukni kema bortigacha yetkazib beradi"
    },
    {
        "q": "CIF shartida sotuvchining majburiyati qaysi?",
        "options": [
            "Faqat transport",
            "Transport va sug‘urta",
            "Transport va bojxona",
            "Transport va Certificate"
        ],
        "answer": "Transport va sug‘urta"
    },
    {
        "q": "DAP (Delivered At Place) nimani bildiradi?",
        "options": [
            "Yuk portda topshiriladi",
            "Yuk xaridor manziliga yetkaziladi",
            "Yuk zavodda topshiriladi",
            "Yuk bojxonadan o‘tkazilmaydi"
        ],
        "answer": "Yuk xaridor manziliga yetkaziladi"
    },
    {
        "q": "DDP shartining asosiy farqi nimada?",
        "options": [
            "Xaridor boj to‘laydi",
            "Sotuvchi barcha xarajat va bojlarni to‘laydi",
            "Sug‘urta talab qilinmaydi",
            "Faqat portgacha yetkaziladi"
        ],
        "answer": "Sotuvchi barcha xarajat va bojlarni to‘laydi"
    },
    {
        "q": "ETA (Estimated Time of Arrival) nimani bildiradi?",
        "options": [
            "Jo‘nab ketish vaqti",
            "Yuk hajmi",
            "Yetib kelish taxminiy vaqti",
            "Transport turi"
        ],
        "answer": "Yetib kelish taxminiy vaqti"
    },
    {
        "q": "ETD (Estimated Time of Departure) nimani bildiradi?",
        "options": [
            "Jo‘nab ketish taxminiy vaqti",
            "Yetib kelish vaqti",
            "Omborga kirish vaqti",
            "Sug‘urta muddati"
        ],
        "answer": "Jo‘nab ketish taxminiy vaqti"
    },
    {
        "q": "CBM logistikada nimani anglatadi?",
        "options": [
            "Yuk vazni",
            "Kub metr",
            "Yuk soni",
            "Konteyner turi"
        ],
        "answer": "Kub metr (hajm)"
    },
    {
        "q": "LCL nima?",
        "options": [
            "To‘liq konteyner va 2ta transport bilan kelsa",
            "Bir nechta mijoz yuklari bitta furada",
            "Bir nechta mijoz yuklari bitta konteynerda",
            "Bir mijozni konteyneri bir necha joydan yuklansa",
        ],
        "answer": "Bir nechta mijoz yuklari bitta konteynerda"
    },
    {
        "q": "FCL nima?",
        "options": [
            "Qisman konteyner yuklansa bitta joydan",
            "Bitta Furada 2ta mijozni yuki bolsa",
            "To‘liq konteyner bitta mijoz uchun",
            "To`liq fura bitta mijoz uchun"
        ],
        "answer": "To‘liq konteyner bitta mijoz uchun"
    },
    {
        "q": "Packing List hujjati nimani ko‘rsatadi?",
        "options": [
            "Narxlar va mesta sonlari",
            "Yuk tarkibi va qadoqlanishi",
            "Yuklarni turlari va sugurta narxlari",
            "Yuklarni to`liq malumotlari narxlari bilan"
        ],
        "answer": "Yuk tarkibi va qadoqlanishi"
    },
    {
        "q": "Invoice (hisob-faktura) nima?",
        "options": [
            "Transport hujjati",
            "Moliyaviy hujjat",
            "Sug‘urta hujjati",
            "Ombor hujjati"
        ],
        "answer": "Moliyaviy hujjat"
    },
    {
        "q": "HS Code nimaga xizmat qiladi?",
        "options": [
            "Transport turini tanlash",
            "Sug‘urta hisoblash",
            "Bojxona tasnifi uchun",
            "Yukni markalash va narxini xisoblash"
        ],
        "answer": "Bojxona tasnifi uchun"
    },
    {
        "q": "Demurraj nima?",
        "options": [
            "Konteynerda yuk kelganda yuklarni yoqolgani",
            "Konteyner portda kechikkanlik jarimasi",
            "Broker xizmatini korsatishda yoqotish",
            "Transport narxi oshib ketsa"
        ],
        "answer": "Konteyner portda kechikkanlik jarimasi"
    },
    {
        "q": "Detention nimani anglatadi?",
        "options": [
            "Konteynerni vaqtida qaytarmaslik jarimasi",
            "Ombor haqi oshib ketsa",
            "Konteyner kelganda sug‘urta jarimasi",
            "Konteyner ichida xavfli yuk bolsa"
        ],
        "answer": "Konteynerni vaqtida qaytarmaslik jarimasi"
    },
    {
        "q": "Transit time nimani bildiradi?",
        "options": [
            "Bojxona rasmiylashtirish vaqti",
            "Yuk yo‘lda bo‘ladigan vaqt",
            "Omborda turish vaqti",
            "Temir yo`lda stansiyada konteyner qolgan vaqt"
        ],
        "answer": "Yuk yo‘lda bo‘ladigan vaqt"
    },
    {
        "q": "Yuk zichligi qanday hisoblanadi?",
        "options": [
            "m³ / kg",
            "dona / kg",
            "kg / m³",
            "narx / kg"
        ],
        "answer": "kg / m³"
    },
    {
        "q": "Heavy cargo qachon hisoblanadi?",
        "options": [
            "Zichlik xavfli darajada bolsa",
            "Zichlik 400 kg/m³ dan yuqori",
            "Nogabarit yuk bolsa",
            "Zichlik 650 kg/m³ dan yuqori"
        ],
        "answer": "Zichlik 650 kg/m³ dan yuqori"
    },
    {
        "q": "POD (Proof of Delivery) nima?",
        "options": [
            "Yuk yetkazib berilganini tasdiqlovchi hujjat",
            "Yuk jo‘natish porti",
            "Sug‘urta sertifikati",
            "To‘lov kvitansiyasi"
        ],
        "answer": "Yuk yetkazib berilganini tasdiqlovchi hujjat"
    },
    {
        "q": "POL (Port of Loading) nimani bildiradi?",
        "options": [
            "Yuk tushirish porti",
            "Bojxonadan yuklash",
            "Yuk yuklangan port",
            "chegara ga olib kelish"
        ],
        "answer": "Yuk yuklangan port"
    },
    {
        "q": "Logistikada konsolidatsiya nima?",
        "options": [
            "Yuklarni ajratish va yukni qodoqlashda ishlatilinadigan texnikalar",
            "Yuklarni omborda sug‘urta qilish",
            "Bir nechta yukni bitta konteynerga jamlash",
            "Bojxona tekshiruvidan o`tqazish"
        ],
        "answer": "Bir nechta yukni bitta konteynerga jamlash"
    }
]

# ===== LOG =====
def log_result(user, score, total, percent, status):
    with open("results.log", "a", encoding="utf-8") as f:
        t = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{t} | {user.id} | {user.first_name} | {score}/{total} | {percent}% | {status}\n")

# ===== SAVOL YUBORISH =====
def send_question(chat_id):
    data = user_state[chat_id]
    q = data["questions"][data["step"]]

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for opt in q["options"]:
        kb.add(opt)   # ❗ faqat to‘liq matn

    bot.send_message(
        chat_id,
        f"❓ Savol {data['step']+1}/{len(data['questions'])}\n\n{q['q']}",
        reply_markup=kb
    )

# ===== START =====
@bot.message_handler(commands=["start"])
def start(message):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add("📝 Testdan o‘tish")

    user_state[message.chat.id] = {
        "mode": None,
        "step": 0,
        "score": 0,
        "questions": random.sample(questions, QUESTIONS_PER_TEST)
    }

    bot.send_message(
        message.chat.id,
        "🚚 Buraq Logistics test botiga xush kelibsiz!\n\n🔑 Bu bot ishlashidan maqsad Logistika boyicha o`z bilimlaringizni sinovdan o`tqazib va o`zingiz ustingizda ishlashda nimalarga etibor berishingiz kerakligini bilib olish.\n\n"
        f"📝 Test: {QUESTIONS_PER_TEST} ta savol\n"
        f"✅ O‘tish: {PASS_PERCENT}%\n\n"
        f"Vaqt chegaralangan 2minut (10ta savol uchun)\n\n" 
        f"Boshlash uchun tugmani bosing👇",
        reply_markup=kb
    )

# ===== ASOSIY HANDLER =====
@bot.message_handler(func=lambda m: True)
def handle(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if chat_id not in user_state:
        return

    data = user_state[chat_id]

    if text == "📝 Testdan o‘tish":
        data["mode"] = "test"
        data["step"] = 0
        data["score"] = 0
        data["questions"] = random.sample(questions, QUESTIONS_PER_TEST)
        send_question(chat_id)
        return

    if data["mode"] == "test":
        correct = data["questions"][data["step"]]["answer"]

        if text == correct:
            data["score"] += 1
            bot.send_message(chat_id, "✅ To‘g‘ri")
        else:
            bot.send_message(chat_id, f"❌ Noto‘g‘ri. To‘g‘ri javob: {correct}")

        data["step"] += 1

        if data["step"] < len(data["questions"]):
            send_question(chat_id)
        else:
            percent = int((data["score"] / len(data["questions"])) * 100)
            status = "🎉 TESTDAN O‘TDI" if percent >= PASS_PERCENT else "❌ TESTDAN O‘TMADI"

            log_result(message.from_user, data["score"], len(data["questions"]), percent, status)

            kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
            kb.add("📝 Testdan o‘tish")

            bot.send_message(
                chat_id,
                f"📊 TEST NATIJASI\n"
                f"Savollar: {len(data['questions'])}\n"
                f"To‘g‘ri: {data['score']}\n"
                f"Foiz: {percent}%\n\n"
                f"{status}",
                reply_markup=kb
            )

# ===== BOTNI ISHGA TUSHURISH =====
bot.polling(non_stop=True, interval=3, timeout=60)
