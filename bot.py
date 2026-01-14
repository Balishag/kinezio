"""
ТЕЛЕГРАМ-БОТ ДЛЯ КИНЕЗИОЛОГА
С СТАТИЧНЫМ МЕНЮ (кнопки всегда видны)
"""

import logging
import os
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram.constants import ParseMode
from dotenv import load_dotenv

# Загружаем настройки
load_dotenv()

# Импортируем конфиг
import config

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Получаем токены
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
YCLIENTS_URL = os.getenv('YCLIENTS_URL')

# ===================== СОЗДАНИЕ СТАТИЧНОГО МЕНЮ =====================
def get_main_menu():
    """
    Создает статичное меню из кнопок
    Эти кнопки будут ВСЕГДА под сообщением
    """
    # Используем кнопки из конфига
    buttons = config.MENU_BUTTONS.copy()
    
    # Добавляем кнопку "Скрыть меню" в отдельный ряд
    buttons.append(["🚫 Скрыть меню"])
    
    return ReplyKeyboardMarkup(
        buttons,
        resize_keyboard=True,  # Кнопки подстраиваются под экран
        one_time_keyboard=False,  # Меню не скрывается после нажатия
        input_field_placeholder="Выберите раздел:"  # Подсказка в поле ввода
    )

# ===================== КОМАНДА /start =====================
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обработка команды /start
    Показывает приветствие и статичное меню
    """
    user = update.effective_user
    
    welcome_text = f"""
👋 *Добро пожаловать, {user.first_name}!*

Я — *{config.SPIALIST['name']}*, {config.SPECIALIST['title'].lower()}.

*Чем могу помочь:*
• Рассказать о себе и методах работы
• Показать услуги и цены
• Записать вас на прием *онлайн*
• Ответить на частые вопросы

*Используйте кнопки меню ниже ⬇️*
Они всегда доступны для навигации!
"""
    
    # Отправляем сообщение со статичным меню
    await update.message.reply_text(
        welcome_text,
        reply_markup=get_main_menu(),
        parse_mode=ParseMode.MARKDOWN
    )

# ===================== КОМАНДА /menu =====================
async def menu_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Показывает меню, если оно было скрыто
    """
    menu_text = """
*Главное меню*

Выберите интересующий раздел:
"""
    await update.message.reply_text(
        menu_text,
        reply_markup=get_main_menu(),
        parse_mode=ParseMode.MARKDOWN
    )

# ===================== ОБРАБОТКА НАЖАТИЙ КНОПОК =====================
async def handle_button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обработка нажатий на кнопки статичного меню
    """
    user_message = update.message.text
    
    # === КНОПКА "👨‍⚕️ ОБО МНЕ" ===
    if user_message == "👨‍⚕️ Обо мне":
        about_text = f"""
*{config.SPECIALIST['name']}*
{config.SPECIALIST['title']}

*Опыт работы:* {config.SPECIALIST['experience']}

*Основные направления работы:*
• Кинезиологическая диагностика
• Восстановление после травм  
• Коррекция осанки и сколиоза
• Реабилитация после операций
• Мышечно-фасциальная терапия
• Кинезиотейпирование

*Мой подход к лечению:*
✅ *Индивидуальный* — для каждого пациента свой план
✅ *Безопасный* — только проверенные методики
✅ *Комплексный* — работаю с причиной, а не симптомом
✅ *Результативный* — ставим достижимые цели и идем к ним

*Обращайтесь, если у вас:*
• Боли в спине, шее, суставах
• Последствия травм и операций
• Нарушения осанки
• Ограничения движения
• Желание улучшить качество жизни
"""
        
        await update.message.reply_text(
            about_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=get_main_menu()  # Меню остается!
        )
    
    # === КНОПКА "🩺 УСЛУГИ И ЦЕНЫ" ===
    elif user_message == "🩺 Услуги и цены":
        services_text = """
*УСЛУГИ И ЦЕНЫ*

"""
        
        for service in config.SERVICES:
            services_text += f"""
*{service['name']}*
⏱ {service['duration']} • {service['price']}
_{service['desc']}_

"""
        
        services_text += f"""
*График работы:*
• Понедельник - Пятница: {config.SCHEDULE['пн-пт']}
• Суббота: {config.SCHEDULE['суббота']}
• Воскресенье: {config.SCHEDULE['воскресенье']}

*Акции и скидки:*
🎁 Первая консультация со скидкой 20%
🎁 Скидка 10% при оплате курса
🎁 Семейная скидка 15% (для членов семьи)

Для записи нажмите кнопку *📅 Запись онлайн*
"""
        
        await update.message.reply_text(
            services_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=get_main_menu()
        )
    
    # === КНОПКА "📅 ЗАПИСЬ ОНЛАЙН" ===
    elif user_message == "📅 Запись онлайн":
        booking_text = f"""
*ОНЛАЙН-ЗАПИСЬ НА ПРИЕМ*

📌 *Как записаться:*
1. Нажмите кнопку *«Перейти к записи»* ниже
2. Выберите нужную услугу
3. Выберите удобные дату и время
4. Заполните ваши данные
5. Получите подтверждение на email/телефон

⏰ *График работы:*
• Пн-Пт: {config.SCHEDULE['пн-пт']}
• Суббота: {config.SCHEDULE['суббота']}
• Воскресенье: {config.SCHEDULE['воскресенье']}

📍 *Адрес приема:*
{config.SPECIALIST['address']}
{config.SPECIALIST['metro']}

📞 *Телефон для связи:*
{config.SPECIALIST['phone']}

*Нажмите кнопку ниже для перехода к записи:*
"""
        
        # Создаем специальную клавиатуру для записи
        booking_keyboard = ReplyKeyboardMarkup(
            [
                [KeyboardButton("🌐 Перейти к записи", web_app={'url': YCLIENTS_URL})],
                ["📞 Позвонить", "🗺️ Как проехать"],
                ["🔙 Вернуться в меню"]
            ],
            resize_keyboard=True
        )
        
        await update.message.reply_text(
            booking_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=booking_keyboard,
            disable_web_page_preview=True
        )
    
    # === КНОПКА "📍 КОНТАКТЫ" ===
    elif user_message == "📍 Контакты":
        contacts_text = f"""
*КОНТАКТНАЯ ИНФОРМАЦИЯ*

👤 *{config.SPECIALIST['name']}*
{config.SPECIALIST['title']}

📍 *Адрес приема:*
{config.SPECIALIST['address']}
{config.SPECIALIST['metro']} (5 минут пешком)

📞 *Телефон для записи:*
{config.SPECIALIST['phone']}
(Telegram, WhatsApp, звонки)

✉️ *Email:*
{config.SPECIALIST['email']}

📱 *Instagram:*
{config.SPECIALIST['instagram']}

🕐 *График работы:*
• Пн-Пт: {config.SCHEDULE['пн-пт']}
• Суббота: {config.SCHEDULE['суббота']}
• Воскресенье: {config.SCHEDULE['воскресенье']}

*Как добраться:*
🚇 *Метро:* {config.SPECIALIST['metro']}
🚌 *Автобусы:* 123, 456 (ост. "Поликлиника")
🚗 *Парковка:* бесплатная во дворе
♿ *Доступность:* вход для маломобильных пациентов
"""
        
        # Клавиатура для контактов
        contacts_keyboard = ReplyKeyboardMarkup(
            [
                [KeyboardButton("📞 Позвонить", request_contact=True)],
                ["🗺️ Открыть карту", "📅 Записаться онлайн"],
                ["🔙 Вернуться в меню"]
            ],
            resize_keyboard=True
        )
        
        await update.message.reply_text(
            contacts_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=contacts_keyboard
        )
    
    # === КНОПКА "❓ ВОПРОС-ОТВЕТ" ===
    elif user_message == "❓ Вопрос-ответ":
        faq_text = """
*ЧАСТО ЗАДАВАЕМЫЕ ВОПРОСЫ*

❓ *Что такое кинезиология?*
Кинезиология — это наука о движении человека. Мы изучаем, как работают мышцы, суставы и фасции, находим причину проблемы и устраняем её.

❓ *Чем отличается от обычного массажа?*
Кинезиология работает с причиной боли, а не просто снимает симптом. Мы восстанавливаем правильное движение, а не просто разминаем мышцы.

❓ *Как проходит первый прием?*
1. Беседа и сбор анамнеза (15 мин)
2. Диагностика и тестирование (30 мин)
3. Обсуждение плана лечения (15 мин)
4. Первые коррекционные приемы

❓ *Сколько сеансов потребуется?*
Обычно 3-8 сеансов с интервалом 3-7 дней. Точное количество определяется на консультации.

❓ *Это больно?*
Нет, это безболезненные методики. Работаем через легкие движения и точечные воздействия.

❓ *Что взять с собой?*
• Удобную одежду (спортивный костюм)
• Результаты обследований (если есть)
• Снимки МРТ, КТ, рентген

❓ *Работаете по страховке?*
Да, с большинством страховых компаний. Уточняйте у вашего страховщика.

❓ *Можно ли с острой болью?*
Да, есть специальные техники для снятия острой боли.
"""
        
        await update.message.reply_text(
            faq_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=get_main_menu()
        )
    
    # === КНОПКА "🎓 ОБРАЗОВАНИЕ" ===
    elif user_message == "🎓 Образование":
        education_text = """
*ОБРАЗОВАНИЕ И СЕРТИФИКАЦИЯ*

🎓 *Высшее образование:*
• Российский государственный университет физической культуры
• Специальность: "Лечебная физическая культура"
• Дополнительная специальность: "Спортивная медицина"

📜 *Профессиональные сертификаты:*
• Международный сертификат IKC (International Kinesiology College)
• "Прикладная кинезиология" (базовый и продвинутый курс)
• "Кинезиотейпирование в реабилитации" (KTTAP)
• "Миофасциальный релиз: техники и применение"
• "Постуральная коррекция и баланс тела"

📚 *Повышение квалификации:*
• Ежегодные международные конференции по кинезиологии
• Семинары у ведущих российских и зарубежных специалистов
• Авторские курсы по реабилитации

🏆 *Профессиональные достижения:*
• Более 500 успешных реабилитационных программ
• Разработчик индивидуальных программ для спортсменов
• Эксперт в области коррекции осанки
• Автор статей в профессиональных изданиях

💼 *Опыт работы:*
• Частная практика (8 лет)
• Клиника "Здоровое движение" (ведущий специалист)
• Консультант спортивных команд
"""
        
        await update.message.reply_text(
            education_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=get_main_menu()
        )
    
    # === КНОПКА "📞 ПОЗВОНИТЬ" ===
    elif user_message == "📞 Позвонить":
        call_text = f"""
📞 *Телефон для связи:*
{config.SPECIALIST['phone']}

*Доступен в:*
• Обычные звонки
• WhatsApp
• Telegram

*Часы для звонков:*
• Пн-Пт: 9:00 - 19:00
• Сб: 10:00 - 15:00

*Если я на приеме:*
Оставьте сообщение — перезвоню в течение часа.
"""
        
        await update.message.reply_text(
            call_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=get_main_menu()
        )
    
    # === КНОПКА "🗺️ КАК ПРОЕХАТЬ" / "🗺️ ОТКРЫТЬ КАРТУ" ===
    elif user_message in ["🗺️ Как проехать", "🗺️ Открыть карту"]:
        map_text = f"""
*КАК ПРОЕХАТЬ*

📍 *Адрес:* {config.SPECIALIST['address']}

*На общественном транспорте:*
🚇 {config.SPECIALIST['metro']}
• Выход №1 к кинотеатру "Звезда"
• Идите прямо 100 метров
• Желтое 5-этажное здание
• 3-й подъезд, вход со двора
• 2-й этаж, кабинет №205

🚌 *Автобусы:* 123, 456, 789 (ост. "Поликлиника")
🚋 *Трамваи:* 7, 12 (ост. "Улица Лечебная")

*На машине:*
🚗 Бесплатная парковка во дворе
🅿️ Парковочные места для клиентов отмечены табличками
📍 Въезд с ул. Лечебная, шлагбаум — скажите, что к кинезиологу

*На картах:* https://yandex.ru/maps/?text={config.SPECIALIST['address'].replace(' ', '+')}
"""
        
        await update.message.reply_text(
            map_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=get_main_menu()
        )
    
    # === КНОПКА "🔙 ВЕРНУТЬСЯ В МЕНЮ" ===
    elif user_message == "🔙 Вернуться в меню":
        await menu_command(update, context)
    
    # === КНОПКА "🚫 СКРЫТЬ МЕНЮ" ===
    elif user_message == "🚫 Скрыть меню":
        hide_text = """
Меню скрыто. Чтобы вернуть меню, отправьте:
• Команду /menu
• Или слово "меню"
• Или нажмите на значок 🎛️ справа от поля ввода
"""
        await update.message.reply_text(
            hide_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=ReplyKeyboardRemove()  # Убираем клавиатуру
        )
    
    # === КНОПКА "🌐 ПЕРЕЙТИ К ЗАПИСИ" ===
    elif user_message == "🌐 Перейти к записи":
        # Отправляем ссылку на YCLIENTS
        await update.message.reply_text(
            f"Переход к записи: {YCLIENTS_URL}",
            disable_web_page_preview=True
        )
    
    # === ЕСЛИ КНОПКА НЕ РАСПОЗНАНА ===
    else:
        await update.message.reply_text(
            "Используйте кнопки меню для навигации",
            reply_markup=get_main_menu()
        )

# ===================== ОБРАБОТКА ТЕКСТОВЫХ СООБЩЕНИЙ =====================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обработка обычных текстовых сообщений
    """
    user_message = update.message.text.lower()
    
    # Если пишут "меню" или "start"
    if any(word in user_message for word in ['меню', 'menu', 'старт', 'start']):
        await menu_command(update, context)
    
    # Если пишут "привет" и т.д.
    elif any(word in user_message for word in ['привет', 'здравствуй', 'здравствуйте', 'хай', 'hello']):
        await update.message.reply_text(
            f"Привет! Используйте кнопки меню ниже для навигации ⬇️",
            reply_markup=get_main_menu()
        )
    
    # Если спрашивают про запись
    elif any(word in user_message for word in ['запись', 'записаться', 'записатся', 'записи', 'записаться']):
        await update.message.reply_text(
            "Для записи нажмите кнопку *📅 Запись онлайн* в меню",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=get_main_menu()
        )
    
    # Если спрашивают контакты
    elif any(word in user_message for word in ['контакт', 'телефон', 'адрес', 'звонить', 'позвонить']):
        await update.message.reply_text(
            "Контакты в разделе *📍 Контакты* в меню",
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=get_main_menu()
        )
    
    # Если пишут что-то другое
    else:
        # Проверяем, это нажатие кнопки или текст
        if user_message in [
            '👨‍⚕️ обо мне', '🩺 услуги и цены', '📅 запись онлайн',
            '📍 контакты', '❓ вопрос-ответ', '🎓 образование'
        ]:
            # Это нажатие кнопки, но в нижнем регистре
            await handle_button_click(update, context)
        else:
            # Это обычный текст
            await update.message.reply_text(
                "Я понимаю команды и кнопки меню. Нажмите любую кнопку ниже ⬇️",
                reply_markup=get_main_menu()
            )

# ===================== ОБРАБОТКА КОНТАКТОВ =====================
async def handle_contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обработка отправки контакта
    """
    contact = update.message.contact
    await update.message.reply_text(
        f"Спасибо! Ваш номер получен. Я свяжусь с вами в ближайшее время.",
        reply_markup=get_main_menu()
    )

# ===================== ОБРАБОТКА ОШИБОК =====================
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Ловим ошибки, чтобы бот не падал"""
    logger.error(f"Ошибка: {context.error}")
    
    try:
        await update.effective_message.reply_text(
            "Произошла техническая ошибка. Попробуйте снова.",
            reply_markup=get_main_menu()
        )
    except:
        pass

# ===================== ГЛАВНАЯ ФУНКЦИЯ =====================
def main():
    """Запуск бота"""
    print("=" * 50)
    print("🚀 ЗАПУСК БОТА СО СТАТИЧНЫМ МЕНЮ")
    print("=" * 50)
    
    # Проверка токена
    if not TOKEN:
        print("❌ ОШИБКА: Не найден токен в файле .env")
        print("Добавьте строку: TELEGRAM_BOT_TOKEN=ваш_токен")
        return
    
    # Создаем приложение
    print("🔄 Создаю бота...")
    application = Application.builder().token(TOKEN).build()
    
    # Регистрируем обработчики
    print("📝 Регистрирую команды...")
    
    # Команды
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("menu", menu_command))
    application.add_handler(CommandHandler("help", start_command))
    
    # Обработка контактов
    application.add_handler(MessageHandler(filters.CONTACT, handle_contact))
    
    # Обработка текстовых сообщений (включая кнопки)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_button_click))
    
    # Обработка ошибок
    application.add_error_handler(error_handler)
    
    # Запуск
    print("\n" + "=" * 50)
    print("✅ БОТ ЗАПУЩЕН УСПЕШНО!")
    print("=" * 50)
    print("\nТеперь бот будет отвечать на сообщения.")
    print("Меню будет показываться постоянно.")
    print("Для остановки нажмите Ctrl+C\n")
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)

# ===================== ЗАПУСК =====================
if __name__ == '__main__':
    main()