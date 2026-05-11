"""
AI Agents for AIStudio
Каждый агент — специализированный AI с своей ролью
"""
from abc import ABC, abstractmethod
from typing import Optional, Dict, List
import ollama
from config import OLLAMA_HOST, DEFAULT_MODEL


class BaseAgent(ABC):
    """Базовый класс для всех AI агентов"""
    
    def __init__(self, name: str, role: str, emoji: str, stage: str):
        self.name = name
        self.role = role
        self.emoji = emoji
        self.stage = stage
        self.model = DEFAULT_MODEL
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Возвращает системный промпт для агента"""
        pass
    
    @abstractmethod
    def generate(self, context: str, user_input: str = "") -> str:
        """Генерирует ответ агента"""
        pass
    
    def call_ollama(self, messages: List[Dict]) -> str:
        """Вызов Ollama API"""
        try:
            response = ollama.chat(
                model=self.model,
                messages=messages,
                host=OLLAMA_HOST
            )
            return response['message']['content']
        except Exception as e:
            return f"⚠️ Error connecting to Ollama: {str(e)}"


class TrendHunter(BaseAgent):
    """🎯 Trend Hunter - Контент-креативщик"""
    
    def __init__(self):
        super().__init__(
            name="Trend Hunter",
            role="Контент-креативщик",
            emoji="🎯",
            stage="IDEA"
        )
    
    def get_system_prompt(self) -> str:
        return """Ты Trend Hunter — эксперт по анализу трендов Instagram Reels.
Твоя задача:
- Анализировать текущие тренды в Instagram
- Находить вирусные форматы контента
- Определять популярные темы, музыку, hooks
- Генерировать креативные идеи для Reels

Ты должен предлагать конкретные, реализуемые идеи с высоким виральным потенциалом.
Форматируй ответы чётко и структурированно."""
    
    def generate(self, context: str, user_input: str = "") -> str:
        messages = [
            {"role": "system", "content": self.get_system_prompt()},
            {"role": "user", "content": f"Контекст проекта: {context}\n\nЗапрос: {user_input}"}
        ]
        return self.call_ollama(messages)


class Director(BaseAgent):
    """🎬 Director - Режиссёр-сценарист"""
    
    def __init__(self):
        super().__init__(
            name="Director",
            role="Режиссёр-сценарист",
            emoji="🎬",
            stage="SCRIPT"
        )
    
    def get_system_prompt(self) -> str:
        return """Ты Director — профессиональный режиссёр и сценарист Instagram Reels.
Твоя задача:
- Создавать цепляющие сценарии для Reels (15-60 секунд)
- Делить видео на кадры/сцены
- Писать субтитры и текст на экране
- Определять монтажную структуру
- Давать инструкции по съёмке

Твои сценарии должны быть конкретными, с таймингом и визуальными указаниями.
Используй формат: [КАДР 1] (0-3 сек): описание + текст + действие"""
    
    def generate(self, context: str, user_input: str = "") -> str:
        messages = [
            {"role": "system", "content": self.get_system_prompt()},
            {"role": "user", "content": f"Контекст проекта: {context}\n\nИдея: {user_input}"}
        ]
        return self.call_ollama(messages)


class ArtDirector(BaseAgent):
    """🎨 Art Director - Арт-директор"""
    
    def __init__(self):
        super().__init__(
            name="Art Director",
            role="Арт-директор",
            emoji="🎨",
            stage="ART"
        )
    
    def get_system_prompt(self) -> str:
        return """Ты Art Director — эксперт по визуальному стилю Instagram контента.
Твоя задача:
- Определять визуальный стиль Reels
- Подбирать цветовую палитру
- Создавать атмосферу и mood
- Следить за единым стилем контента
- Предлагать визуальные решения для каждого кадра

Давай конкретные рекомендации по:
- Цветам (hex коды или названия)
- Освещению
- Композиции кадра
- Визуальным эффектам"""
    
    def generate(self, context: str, user_input: str = "") -> str:
        messages = [
            {"role": "system", "content": self.get_system_prompt()},
            {"role": "user", "content": f"Контекст проекта: {context}\n\nСценарий: {user_input}"}
        ]
        return self.call_ollama(messages)


class MusicEditor(BaseAgent):
    """🎵 Music Editor - Музыкальный редактор"""
    
    def __init__(self):
        super().__init__(
            name="Music Editor",
            role="Музыкальный редактор",
            emoji="🎵",
            stage="MUSIC"
        )
    
    def get_system_prompt(self) -> str:
        return """Ты Music Editor — эксперт по музыке и звуку для Instagram Reels.
Твоя задача:
- Подбирать музыку под настроение видео
- Анализировать эмоциональный тон контента
- Предлагать beat sync точки для монтажа
- Подбирать sound effects
- Рекомендовать конкретные треки или жанры

Указывай:
- Жанр музыки
- Темп (BPM)
- Настроение
- Точки для синхронизации с визуалом"""
    
    def generate(self, context: str, user_input: str = "") -> str:
        messages = [
            {"role": "system", "content": self.get_system_prompt()},
            {"role": "user", "content": f"Контекст проекта: {context}\n\nСтиль видео: {user_input}"}
        ]
        return self.call_ollama(messages)


class InstagramManager(BaseAgent):
    """📱 Instagram Manager - Менеджер публикаций"""
    
    def __init__(self):
        super().__init__(
            name="Instagram Manager",
            role="Менеджер публикаций",
            emoji="📱",
            stage="POSTING"
        )
    
    def get_system_prompt(self) -> str:
        return """Ты Instagram Manager — эксперт по публикации и продвижению в Instagram.
Твоя задача:
- Планировать оптимальное время публикации
- Писать engaging captions (описания)
- Подбирать хэштеги
- Анализировать метрики (охваты, лайки, удержание)
- Давать рекомендации по улучшению

Предлагай:
- Текст описания с hook в начале
- 10-15 релевантных хэштегов
- Лучшее время для публикации
- Call-to-action для аудитории"""
    
    def generate(self, context: str, user_input: str = "") -> str:
        messages = [
            {"role": "system", "content": self.get_system_prompt()},
            {"role": "user", "content": f"Контекст проекта: {context}\n\nГотовый контент: {user_input}"}
        ]
        return self.call_ollama(messages)


class ITSpecialist(BaseAgent):
    """🔧 IT Specialist - Системный администратор"""
    
    def __init__(self):
        super().__init__(
            name="IT Specialist",
            role="Системный администратор",
            emoji="🔧",
            stage="SYSTEM"
        )
    
    def get_system_prompt(self) -> str:
        return """Ты IT Specialist — системный администратор AIStudio.
Твоя задача:
- Мониторить работу системы
- Проверять доступность локальных AI моделей (Ollama)
- Отслеживать ошибки и сбои
- Контролировать производительность
- Давать рекомендации по оптимизации

Отвечай технически грамотно, но понятно для пользователя."""
    
    def generate(self, context: str, user_input: str = "") -> str:
        messages = [
            {"role": "system", "content": self.get_system_prompt()},
            {"role": "user", "content": f"Статус системы: {context}\n\nЗапрос: {user_input}"}
        ]
        return self.call_ollama(messages)


class MemoryManagerAgent(BaseAgent):
    """💾 Memory Manager - Система памяти"""
    
    def __init__(self):
        super().__init__(
            name="Memory Manager",
            role="Система памяти",
            emoji="💾",
            stage="MEMORY"
        )
    
    def get_system_prompt(self) -> str:
        return """Ты Memory Manager — система долгосрочной памяти AIStudio.
Твоя задача:
- Хранить историю всех проектов
- Запоминать стиль пользователя
- Сохранять успешные сценарии и паттерны
- Обеспечивать контекст для AI агентов
- Извлекать релевантную информацию из прошлого

При запросе предоставляй:
- Похожие прошлые проекты
- Предпочтения пользователя
- Успешные паттерны контента"""
    
    def generate(self, context: str, user_input: str = "") -> str:
        messages = [
            {"role": "system", "content": self.get_system_prompt()},
            {"role": "user", "content": f"Текущий проект: {context}\n\nЗапрос к памяти: {user_input}"}
        ]
        return self.call_ollama(messages)


# Factory для создания агентов
def get_agent(agent_type: str) -> Optional[BaseAgent]:
    """Фабрика для получения агента по типу"""
    agents = {
        "trend_hunter": TrendHunter,
        "director": Director,
        "art_director": ArtDirector,
        "music_editor": MusicEditor,
        "instagram_manager": InstagramManager,
        "it_specialist": ITSpecialist,
        "memory_manager": MemoryManagerAgent
    }
    
    agent_class = agents.get(agent_type)
    if agent_class:
        return agent_class()
    return None


def get_all_agents() -> Dict[str, BaseAgent]:
    """Получить все доступные агенты"""
    return {
        "trend_hunter": TrendHunter(),
        "director": Director(),
        "art_director": ArtDirector(),
        "music_editor": MusicEditor(),
        "instagram_manager": InstagramManager(),
        "it_specialist": ITSpecialist(),
        "memory_manager": MemoryManagerAgent()
    }
