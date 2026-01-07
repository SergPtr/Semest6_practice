"""
telegram_client.py - подключение к Telegram
Принимает и отправляет сообщения
"""

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from config import Config
from chat_processor import ChatProcessor


class TelegramClient:
    """Класс для работы с Telegram"""
    
    def __init__(self):
        # Проверяем настройки
        Config.validate()
        
        # Создаем бота
        self.bot = Bot(
            token=Config.TOKEN,
            default=DefaultBotProperties(parse_mode=ParseMode.HTML)
        )
        
        # Создаем диспетчер
        self.dp = Dispatcher()
        
        # Создаем обработчик чата
        self.chat = ChatProcessor()
        
        # Настраиваем команды
        self._setup_commands()
    
    def _setup_commands(self):
        """Настраиваем команды бота"""
        self.dp.message.register(self._start_handler, Command("start"))
        self.dp.message.register(self._help_handler, Command("help"))
        self.dp.message.register(self._message_handler)
    
    async def _start_handler(self, message: types.Message):
        """Обработка команды /start"""
        text = """
                <b>👋 Привет!</b>

                Я бот для помощи по математике.
                Напиши свой вопрос.
                """
        await message.answer(text)
    
    async def _help_handler(self, message: types.Message):
        """Обработка команды /help"""
        text = """
                <b>📚 Помощь</b>

                Я помогаю с математикой.
                Просто напиши вопрос.
                """
        await message.answer(text)
    
    async def _message_handler(self, message: types.Message):
        """Обработка обычных сообщений"""
        # Пропускаем команды
        if message.text.startswith('/'):
            return
        
        # Пропускаем короткие сообщения
        if len(message.text) < 5:
            return
        
        # Показываем, что бот думает
        thinking = await message.answer("🤔 Думаю...")
        
        # Получаем ответ
        answer = await self.chat.process_question(message.text)
        
        # Удаляем сообщение "Думаю"
        await thinking.delete()
        
        # Отправляем ответ
        await message.answer(answer)
    
    async def run(self):
        """Запуск бота"""
        print("Бот запущен")
        await self.dp.start_polling(self.bot)