"""
gigachat_api.py - работа с GigaChat API
Отправляет и получает данные
"""

import os
import aiohttp
import uuid
from config import Config

# Отключаем SSL проверки
os.environ['CURL_CA_BUNDLE'] = ''
os.environ['REQUESTS_CA_BUNDLE'] = ''


class GigaChatAPI:
    """Работает с API GigaChat"""
    
    def __init__(self):
        self.auth_key = Config.GIGACHAT_AUTH_KEY
        self.access_token = None
    
    async def _get_token(self):
        """Получить токен доступа"""
        url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
        
        headers = {
            "Content-Type": "application/x-www-form-urlencoded",
            "Accept": "application/json",
            "RqUID": str(uuid.uuid4()),
            "Authorization": f"Basic {self.auth_key}"
        }
        
        data = {"scope": "GIGACHAT_API_PERS"}
        
        # Отправляем запрос
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, data=data, ssl=False) as resp:
                result = await resp.json()
                self.access_token = result["access_token"]
    
    async def ask(self, question: str) -> str:
        """Задать вопрос"""
        if not self.access_token:
            await self._get_token()
        
        url = "https://gigachat.devices.sberbank.ru/api/v1/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "GigaChat",
            "messages": [{"role": "user", "content": question}],
            "temperature": 0.7
        }
        
        # Отправляем вопрос
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=data, ssl=False) as resp:
                result = await resp.json()
                return result["choices"][0]["message"]["content"]