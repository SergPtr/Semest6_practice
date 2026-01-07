"""
config.py - настройки программы
Загружает ключи из файла .env
"""

import os
from dotenv import load_dotenv

# Загружаем настройки из .env файла
load_dotenv()


class Config:
    """Хранит настройки программы"""
    
    # Токен Telegram бота
    TOKEN = os.getenv("BOT_TOKEN")
    
    # Ключ для GigaChat
    GIGACHAT_AUTH_KEY = os.getenv("GIGACHAT_AUTH_KEY")
    
    @staticmethod
    def validate():
        """Проверяем наличие ключей"""
        if not Config.TOKEN:
            print("ОШИБКА: Нет BOT_TOKEN")
        
        if not Config.GIGACHAT_AUTH_KEY:
            print("ОШИБКА: Нет GIGACHAT_AUTH_KEY")