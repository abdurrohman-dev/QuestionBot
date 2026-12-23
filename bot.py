
import asyncio
import os
import random
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN", "9066889123:AAEASNktj6F8-Ud_nhBxYnQKkb9mcURrDaU")

QUESTIONS_PER_TEST = 30

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Format: (savol, [variantlar], to'g'ri javob indeksi)
tests = {
    "history": [
        ("Amir Temur qachon tug‘ilgan?", ["1336", "1405", "1220", "1441"], 0),
        ("O‘zbekiston mustaqilligi qachon e’lon qilingan?", ["1991", "1992", "1989", "1995"], 0),
        ("Amir Temur davlatining poytaxti qaysi shahar?", ["Buxoro", "Samarqand", "Xiva", "Toshkent"], 1),
        ("Mirzo Ulug‘bek rasadxonasi qaysi shaharda joylashgan?", ["Samarqand", "Buxoro", "Qarshi", "Termiz"], 0),
        ("Al-Xorazmiy qaysi fanning asoschisi hisoblanadi?", ["Kimyo", "Algebra", "Biologiya", "Geografiya"], 1),
        ("Buyuk Ipak yo‘li qaysi hududlarni bog‘lagan?", ["Osiyo va Yevropa", "Amerika va Afrika", "Avstraliya va Osiyo", "Afrika va Antarktida"], 0),
        ("Zahiriddin Muhammad Bobur asos solgan davlat qaysi?", ["Safaviylar", "Boburiylar", "Usmonlilar", "Shayboniylar"], 1),
        ("O‘zbekiston Konstitutsiyasi qaysi yili qabul qilingan?", ["1990", "1991", "1992", "1993"], 2),
        ("Ikkinchi jahon urushi qaysi yili boshlangan?", ["1914", "1939", "1941", "1945"], 1),
        ("Birinchi jahon urushi qaysi yili boshlangan?", ["1912", "1914", "1916", "1918"], 1),
        ("Ibn Sinoning mashhur tibbiy asari qaysi?", ["Tib qonunlari", "Hind ma’lumi", "Boburnoma", "Shohnoma"], 0),
        ("“Boburnoma” asarining muallifi kim?", ["Navoiy", "Bobur", "Beruniy", "Ulug‘bek"], 1),
        ("Alisher Navoiy qaysi shaharda tug‘ilgan?", ["Samarqand", "Buxoro", "Hirot", "Toshkent"], 2),
        ("O‘zbekistonda Mustaqillik kuni qachon nishonlanadi?", ["1 sentabr", "9 may", "21 mart", "8 dekabr"], 0),
        ("Konstitutsiya kuni qachon nishonlanadi?", ["1 sentabr", "8 dekabr", "31 dekabr", "1 may"], 1),
        ("Xorazmshohlar davlatining qadimiy poytaxti qaysi?", ["Urganch (Gurganj)", "Samarqand", "Buxoro", "Marv"], 0),
        ("Chingizxonning Movarounnahrga bosqini qaysi yilda boshlangan?", ["1219", "1405", "1500", "1100"], 0),
        ("Amir Temur qaysi yilda vafot etgan?", ["1336", "1405", "1370", "1441"], 1),
        ("Temuriylar davlatining asoschisi kim?", ["Bobur", "Amir Temur", "Shayboniyxon", "Ulug‘bek"], 1),
        ("“Sohibqiron” laqabi kimga tegishli?", ["Amir Temur", "Bobur", "Navoiy", "Ulug‘bek"], 0),
        ("Abu Rayhon Beruniy qaysi hududda tug‘ilgan?", ["Kat (Xorazm)", "Buxoro", "Samarqand", "Marg‘ilon"], 0),
        ("O‘zbekistonning poytaxti qaysi shahar?", ["Samarqand", "Toshkent", "Buxoro", "Namangan"], 1),
        ("O‘zbekiston Respublikasining birinchi Prezidenti kim?", ["Shavkat Mirziyoyev", "Islom Karimov", "Mirzo Ulug‘bek", "Abdulla Qodiriy"], 1),
        ("“O‘tkan kunlar” romanining muallifi kim?", ["Cho‘lpon", "Abdulla Qodiriy", "Hamza", "Oybek"], 1),
        ("Mirzo Ulug‘bekning mashhur astronomik asari qaysi?", ["Ziji Ko‘ragoniy", "Boburnoma", "Hayrat ul-abror", "Qutadg‘u bilig"], 0),
        ("Jaloliddin Manguberdi qaysi davlatning so‘nggi hukmdori bo‘lgan?", ["Xorazmshohlar davlati", "Samoniylar", "Qoraxoniylar", "G‘aznaviylar"], 0),
        ("Samoniylar davlatining poytaxti qaysi shahar edi?", ["Buxoro", "Samarqand", "Xiva", "Qo‘qon"], 0),
        ("Qo‘qon xonligi qaysi yilda tashkil topgan?", ["1709", "1500", "1800", "1600"], 0),
        ("Ikkinchi jahon urushi qaysi yili tugagan?", ["1943", "1944", "1945", "1946"], 2),
        ("“Devonu lug‘otit turk” asarining muallifi Mahmud Qoshg‘ariy. Bu asar nima haqida?", ["Turkiy tillar lug‘ati", "Tibbiyot", "Astronomiya", "Matematika"], 0),
    ],
    "english": [
        ("What is the past form of go?", ["Goed", "Went", "Gone", "Going"], 1),
        ("She ___ a student.", ["am", "are", "is", "be"], 2),
        ("What is the opposite of “big”?", ["Small", "Tall", "Large", "Huge"], 0),
        ("I ___ breakfast every day.", ["eats",

O'razmetov:
"eat", "eating", "ate"], 1),
        ("What is the plural of “child”?", ["Childs", "Childes", "Children", "Childrens"], 2),
        ("He ___ to school yesterday.", ["go", "goes", "went", "going"], 2),
        ("What is the past form of “see”?", ["Seen", "Saw", "Seed", "Sawed"], 1),
        ("They ___ playing football now.", ["is", "am", "are", "be"], 2),
        ("Which word is a colour?", ["Apple", "Blue", "Chair", "Run"], 1),
        ("I have ___ apple.", ["a", "an", "the", "some"], 1),
        ("What is the comparative form of “good”?", ["Gooder", "Better", "Best", "More good"], 1),
        ("What is the superlative form of “tall”?", ["Taller", "Tallest", "Most tall", "Tallier"], 1),
        ("There ___ two books on the table.", ["is", "am", "are", "be"], 2),
        ("Which word is a synonym of “happy”?", ["Sad", "Glad", "Angry", "Tired"], 1),
        ("She ___ TV now.", ["watch", "watches", "is watching", "watched"], 2),
        ("What is the past participle of “write”?", ["Wrote", "Written", "Writed", "Writing"], 1),
        ("How ___ brothers do you have?", ["much", "many", "long", "old"], 1),
        ("What is the capital of the UK?", ["Paris", "London", "Berlin", "Madrid"], 1),
        ("I ___ him yesterday.", ["see", "seen", "saw", "seeing"], 2),
        ("What is the opposite of “hot”?", ["Warm", "Cold", "Sunny", "Dry"], 1),
        ("My mother ___ cooking.", ["like", "likes", "liking", "liked to"], 1),
        ("Which word is a verb?", ["Table", "Quickly", "Run", "Happy"], 2),
        ("If it rains, I ___ at home.", ["stay", "will stay", "stayed", "staying"], 1),
        ("She is ___ than her sister.", ["tall", "taller", "tallest", "more tall"], 1),
        ("What is the plural of “man”?", ["Mans", "Men", "Manes", "Mens"], 1),
        ("We ___ to the park last Sunday.", ["go", "goes", "went", "gone"], 2),
        ("Which sentence is correct?", ["He don't like tea", "He doesn't like tea", "He not like tea", "He doesn't likes tea"], 1),
        ("___ you speak English?", ["Do", "Does", "Is", "Are"], 0),
        ("What is the past form of “buy”?", ["Buyed", "Bought", "Boughten", "Buys"], 1),
        ("I am interested ___ music.", ["on", "at", "in", "for"], 2),
    ],
    "chemistry": [
        ("Suvning formulasi qaysi?", ["CO2", "H2O", "O2", "NaCl"], 1),
        ("Kislorod belgisi qaysi?", ["K", "H", "O", "N"], 2),
        ("Osh tuzining formulasi qaysi?", ["NaCl", "KCl", "CaCO3", "NaOH"], 0),
        ("Oltinning kimyoviy belgisi qaysi?", ["Ag", "Au", "Fe", "Gd"], 1),
        ("Temirning kimyoviy belgisi qaysi?", ["Fe", "Ir", "In", "I"], 0),
        ("Vodorodning tartib raqami nechchi?", ["1", "2", "3", "4"], 0),
        ("Karbonat angidrid formulasi qaysi?", ["CO", "CO2", "C2O", "O2"], 1),
        ("Havoning asosiy qismini qaysi gaz tashkil qiladi?", ["Kislorod", "Azot", "Karbonat angidrid", "Argon"], 1),
        ("Neytral eritmaning pH qiymati nechaga teng?", ["0", "7", "10", "14"], 1),
        ("Natriyning kimyoviy belgisi qaysi?", ["S", "So", "Na", "N"], 2),
        ("Sulfat kislota formulasi qaysi?", ["HCl", "H2SO4", "HNO3", "H3PO4"], 1),
        ("Xlorid kislota formulasi qaysi?", ["HCl", "H2SO4", "HNO3", "NaOH"], 0),
        ("Qaysi biri inert (nodir) gaz?", ["Kislorod", "Geliy", "Azot", "Xlor"], 1),
        ("Kimyoviy elementlar davriy qonunini kim kashf etgan?", ["Mendeleyev", "Nyuton", "Lomonosov", "Darvin"], 0),
        ("Uglerodning tartib raqami nechchi?", ["4", "6", "8", "12"], 1),
        ("Kaliyning kimyoviy belgisi qaysi?", ["P", "Po", "K", "Pt"], 2),
        ("Ammiak formulasi qaysi?", ["NH3", "NO2", "N2", "HNO3"], 0),
        ("Kislota lakmus qog‘ozini qanday rangga bo‘yaydi?", ["Ko‘k", "Qizil", "Yashil", "Sariq"], 1),
        ("Oddiy sharoitda suyuq holatdagi metall qaysi?", ["Temir", "Simob", "Mis", "Alyuminiy"], 1),
        ("Metan formulasi qaysi?", ["C2H6", "CH4", "C3H8", "C2H4"], 1),
        ("Yonishni qo‘llab-quvvatlovchi gaz qaysi?", ["Azot", "Kislorod", "Geliy", "Argon"], 1),
        ("Kalsiyning kimyoviy belgisi qaysi?", ["Ca", "C", "Cl", "Cu"], 0),
        ("Xlorning kimyoviy

O'razmetov:
belgisi qaysi?", ["Ch", "Cl", "C", "Cr"], 1),
        ("Neytral atomda protonlar soni nimaga teng?", ["Neytronlar soniga", "Elektronlar soniga", "Massa soniga", "Valentlikka"], 1),
        ("NaOH qaysi moddalar sinfiga kiradi?", ["Kislota", "Ishqor (asos)", "Tuz", "Oksid"], 1),
        ("Zang qaysi metallning oksidi?", ["Mis", "Temir", "Rux", "Qo‘rg‘oshin"], 1),
        ("Olmos qaysi elementdan tuzilgan?", ["Uglerod", "Kremniy", "Fosfor", "Oltingugurt"], 0),
        ("Kumushning kimyoviy belgisi qaysi?", ["Ag", "Au", "Al", "Ar"], 0),
        ("Suvning molyar massasi taxminan qancha (g/mol)?", ["16", "18", "20", "32"], 1),
        ("Qaysi biri galogen?", ["Natriy", "Xlor", "Kalsiy", "Neon"], 1),
    ],
    "biology": [
        ("Inson yuragi nechta kameradan iborat?", ["2", "3", "4", "5"], 2),
        ("Fotosintezda nima ajraladi?", ["Kislorod", "Azot", "Vodorod", "Metan"], 0),
        ("Qonda kislorodni qaysi hujayralar tashiydi?", ["Leykotsit", "Eritrotsit", "Trombotsit", "Plazma"], 1),
        ("O‘simliklarning yashil rangini beruvchi pigment qaysi?", ["Xlorofill", "Gemoglobin", "Melanin", "Karotin"], 0),
        ("Inson hujayrasida nechta xromosoma bor?", ["23", "44", "46", "48"], 2),
        ("Gaz almashinuvi qaysi organda sodir bo‘ladi?", ["Jigar", "O‘pka", "Buyrak", "Oshqozon"], 1),
        ("Inson tanasining eng katta organi qaysi?", ["Jigar", "Teri", "Yurak", "Miya"], 1),
        ("Katta yoshli odamda nechta suyak bor?", ["206", "201", "310", "180"], 0),
        ("Hujayraning “energiya stansiyasi” qaysi organoid?", ["Yadro", "Mitoxondriya", "Ribosoma", "Vakuola"], 1),
        ("Fotosintez uchun o‘simlik havodan nimani oladi?", ["Kislorod", "Karbonat angidrid", "Azot", "Vodorod"], 1),
        ("Insulin qaysi bez tomonidan ishlab chiqariladi?", ["Jigar", "Me’da osti bezi", "Buyrak", "Qalqonsimon bez"], 1),
        ("Qaysi hayvon sutemizuvchi?", ["Delfin", "Baliq", "Qurbaqa", "Ilon"], 0),
        ("Quyosh nuri ta’sirida teridan qaysi vitamin hosil bo‘ladi?", ["A", "C", "D", "K"], 2),
        ("Irsiy axborot hujayraning qaysi qismida saqlanadi?", ["Yadroda", "Vakuolada", "Hujayra devorida", "Sitoplazmada"], 0),
        ("Hasharotlarning oyoqlari nechta?", ["4", "6", "8", "10"], 1),
        ("Qaysi hayvon o‘txo‘r?", ["Sher", "Sigir", "Bo‘ri", "Burgut"], 1),
        ("Asab tizimining markaziy organi qaysi?", ["Bosh miya", "Yurak", "Jigar", "O‘pka"], 0),
        ("O‘simliklar changlanishida asosan kimlar ishtirok etadi?", ["Hasharotlar", "Baliqlar", "Qurbaqalar", "Ilonlar"], 0),
        ("Katta yoshli odamda nechta tish bo‘ladi?", ["28", "30", "32", "36"], 2),
        ("Yurakdan qon olib chiqadigan tomirlar qanday ataladi?", ["Arteriya", "Vena", "Kapillyar", "Limfa"], 0),
        ("Bir xil hujayralar hosil qiluvchi bo‘linish turi qaysi?", ["Mitoz", "Meyoz", "Urug‘lanish", "Fotosintez"], 0),
        ("O‘z oziqasini o‘zi hosil qiluvchi organizmlar qanday ataladi?", ["Avtotroflar", "Geterotroflar", "Parazitlar", "Yirtqichlar"], 0),
        ("Evolyutsiya nazariyasining muallifi kim?", ["Charlz Darvin", "Isaak Nyuton", "Grigor Mendel", "Lui Paster"], 0),
        ("Genetika fanining asoschisi kim hisoblanadi?", ["Grigor Mendel", "Charlz Darvin", "Karl Linney", "Jan Lamark"], 0),
        ("O‘simlikda suvni tuproqdan qaysi qismi shimadi?", ["Ildiz", "Barg", "Gul", "Meva"], 0),
        ("Qurbaqa qaysi sinfga mansub?", ["Reptiliyalar", "Amfibiyalar", "Qushlar", "Baliqlar"], 1),
        ("Gemoglobin tarkibida qaysi element bor?", ["Temir", "Kalsiy", "Natriy", "Mis"], 0),
        ("Qonni filtrlab, siydik hosil qiluvchi organ qaysi?", ["Buyrak", "Jigar", "Yurak", "Ichak"], 0),
        ("Tirik organizmning eng kichik tuzilish va hayot birligi nima?", ["Hujayra", "To‘qima", "Organ", "Organlar tizimi"], 0),
        ("Qaysi biri o‘simlik emas?", ["Qo‘ziqorin", "Terak", "Qarag‘ay", "Paporotnik"], 0),
    ],
}

subjects = {
    "history": "📜 Tarix",
    "english": "🇬🇧 Ingliz tili",
    "chemistry": "🧪 Kimyo",
    "biology": "🧬 Biologiya",
}

users = {}


def subject_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[

O'razmetov:
[InlineKeyboardButton(text=name, callback_data=f"subject:{key}")]
        for key, name in subjects.items()
    ])


def build_questions(subject):
    """Savollarni aralashtiradi, variantlarni ham aralashtiradi."""
    pool = random.sample(tests[subject], k=min(QUESTIONS_PER_TEST, len(tests[subject])))
    result = []
    for q, options, correct in pool:
        correct_text = options[correct]
        shuffled = options[:]
        random.shuffle(shuffled)
        result.append((q, shuffled, shuffled.index(correct_text)))
    return result


async def show_question(message, user_id):
    data = users[user_id]
    questions = data["questions"]
    i = data["index"]

    if i >= len(questions):
        score = data["score"]
        total = len(questions)
        percent = score / total * 100

        await message.answer(
            "🏆 TEST YAKUNLANDI!\n\n"
            f"📚 Fan: {subjects[data['subject']]}\n"
            f"📝 Savollar: {total}\n"
            f"✅ To‘g‘ri: {score}\n"
            f"❌ Noto‘g‘ri: {total - score}\n"
            f"📊 Natija: {percent:.0f}%\n\n"
            "Qayta test ishlash uchun /start bosing."
        )
        return

    q, options, correct = questions[i]

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"{chr(65 + j)}) {option}", callback_data=f"answer:{j}")]
        for j, option in enumerate(options)
    ])

    await message.answer(
        f"📝 Savol {i + 1}/{len(questions)}\n\n{q}",
        reply_markup=keyboard
    )


@dp.message(Command("start"))
async def start(message: types.Message):
    users.pop(message.from_user.id, None)

    await message.answer(
        "Assalomu alaykum! 📚\n\n"
        "Test botiga xush kelibsiz!\n"
        "Quyidagi fanlardan birini tanlang:",
        reply_markup=subject_keyboard()
    )


@dp.callback_query(F.data.startswith("subject:"))
async def choose_subject(callback: types.CallbackQuery):
    subject = callback.data.split(":")[1]

    if subject not in tests:
        await callback.answer("Fan topilmadi!")
        return

    question_list = build_questions(subject)

    users[callback.from_user.id] = {
        "subject": subject,
        "questions": question_list,
        "index": 0,
        "score": 0,
        "answered": False,
    }

    await callback.answer()
    await callback.message.edit_reply_markup(reply_markup=None)

    await callback.message.answer(
        f"{subjects[subject]} tanlandi!\n"
        f"Testdagi savollar: {len(question_list)} ta."
    )

    await show_question(callback.message, callback.from_user.id)


@dp.callback_query(F.data.startswith("answer:"))
async def answer(callback: types.CallbackQuery):
    user_id = callback.from_user.id

    if user_id not in users:
        await callback.answer("Avval /start bosing!", show_alert=True)
        return

    data = users[user_id]

    if data["answered"]:
        await callback.answer("Bu savolga javob berilgan!")
        return

    i = data["index"]

    if i >= len(data["questions"]):
        await callback.answer("Test tugagan!")
        return

    data["answered"] = True  # qayta bosishdan himoya

    selected = int(callback.data.split(":")[1])
    question, options, correct = data["questions"][i]

    if selected == correct:
        data["score"] += 1
        result = "✅ To‘g‘ri javob!"
    else:
        result = f"❌ Noto‘g‘ri!\nTo‘g‘ri javob: {options[correct]}"

    data["index"] += 1
    data["answered"] = False

    await callback.answer(result, show_alert=True)
    await callback.message.edit_reply_markup(reply_markup=None)

    await show_question(callback.message, user_id)


async def main():
    print("Bot ishga tushdi!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
