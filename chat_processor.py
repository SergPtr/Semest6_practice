"""
chat_processor.py - обработка сообщений
Передает вопросы в GigaChat
"""

from gigachat_api import GigaChatAPI


class ChatProcessor:
    """Обрабатывает вопросы пользователя"""
    
    def __init__(self):
        # Подключаемся к GigaChat
        self.giga = GigaChatAPI()
    
    async def process_question(self, question: str) -> str:
        """Обработать вопрос пользователя"""
        
        # Добавляем контекст математики
        math_question = f"""
Ты - преподаватель математики. Подготовь ответ в контексте вопроса студента и соответсвтующих тем по алгебре, геометрии. 
Если вопрос не по математике, то отвечать на него не нужно, а только вежлево попросить студента уточнить тему из разделов математики.
Студент спрашивает: "{question}"

        """
        
        # Получаем ответ от GigaChat
        answer = await self.giga.ask(math_question)
        
        # Форматируем ответ
        formatted = f"<b>📚 Ответ:</b>\n\n{answer}"
        
        # Если ответ слишком длинный - обрезаем
        if len(formatted) > 4000:
            formatted = formatted[:4000] + "..."
        
        return formatted