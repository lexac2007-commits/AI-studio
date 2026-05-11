"""
Конфигурация AIStudio Backend
"""
import os
from pathlib import Path

# Базовая директория проекта
BASE_DIR = Path(__file__).parent.parent

# Директории хранения
STORAGE_DIR = BASE_DIR / "storage"
MEMORY_DIR = BASE_DIR / "memory"
PROJECTS_DIR = STORAGE_DIR / "projects"

# Создаём директории если не существуют
STORAGE_DIR.mkdir(exist_ok=True)
MEMORY_DIR.mkdir(exist_ok=True)
PROJECTS_DIR.mkdir(exist_ok=True)

# ChromaDB настройки
CHROMA_DB_PATH = str(MEMORY_DIR / "chroma_db")

# SQLite настройки
SQLITE_DB_PATH = str(MEMORY_DIR / "aistudio.db")

# Ollama настройки
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "qwen2.5")

# API настройки
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# Instagram API (опционально)
INSTAGRAM_CLIENT_ID = os.getenv("INSTAGRAM_CLIENT_ID", "")
INSTAGRAM_CLIENT_SECRET = os.getenv("INSTAGRAM_CLIENT_SECRET", "")
INSTAGRAM_ACCESS_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN", "")

# Стадии pipeline
PIPELINE_STAGES = [
    "IDEA",
    "SCRIPT", 
    "ART",
    "MUSIC",
    "PRODUCTION",
    "POSTING",
    "ANALYTICS"
]

# Агенты системы
AGENTS = {
    "trend_hunter": {
        "name": "Trend Hunter",
        "role": "Контент-креативщик",
        "emoji": "🎯",
        "stage": "IDEA"
    },
    "director": {
        "name": "Director",
        "role": "Режиссёр-сценарист",
        "emoji": "🎬",
        "stage": "SCRIPT"
    },
    "art_director": {
        "name": "Art Director",
        "role": "Арт-директор",
        "emoji": "🎨",
        "stage": "ART"
    },
    "music_editor": {
        "name": "Music Editor",
        "role": "Музыкальный редактор",
        "emoji": "🎵",
        "stage": "MUSIC"
    },
    "instagram_manager": {
        "name": "Instagram Manager",
        "role": "Менеджер публикаций",
        "emoji": "📱",
        "stage": "POSTING"
    },
    "it_specialist": {
        "name": "IT Specialist",
        "role": "Системный администратор",
        "emoji": "🔧",
        "stage": "SYSTEM"
    },
    "memory_manager": {
        "name": "Memory Manager",
        "role": "Система памяти",
        "emoji": "💾",
        "stage": "MEMORY"
    }
}
