"""
Система памяти AIStudio
ChromaDB для векторной памяти + SQLite для структурных данных
"""
import sqlite3
from datetime import datetime
from typing import Optional, List, Dict, Any
import chromadb
from chromadb.config import Settings

from config import CHROMA_DB_PATH, SQLITE_DB_PATH


class MemoryManager:
    """Управление памятью системы"""
    
    def __init__(self):
        self.sqlite_db = SQLITE_DB_PATH
        self.chroma_client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
        self._init_sqlite()
        self._init_chroma()
    
    def _init_sqlite(self):
        """Инициализация SQLite базы данных"""
        conn = sqlite3.connect(self.sqlite_db)
        cursor = conn.cursor()
        
        # Таблица проектов
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                current_stage TEXT DEFAULT 'IDEA',
                status TEXT DEFAULT 'active',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Таблица сообщений/ответов агентов
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agent_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER,
                agent_name TEXT NOT NULL,
                stage TEXT NOT NULL,
                content TEXT NOT NULL,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        ''')
        
        # Таблица пользовательских предпочтений
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                preference_type TEXT NOT NULL,
                preference_key TEXT NOT NULL,
                preference_value TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(preference_type, preference_key)
            )
        ''')
        
        # Таблица аналитики
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analytics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER,
                metric_name TEXT NOT NULL,
                metric_value REAL,
                recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def _init_chroma(self):
        """Инициализация ChromaDB для векторной памяти"""
        # Коллекция для сценариев
        self.scripts_collection = self.chroma_client.get_or_create_collection(
            name="scripts",
            metadata={"description": "Stored Reels scripts"}
        )
        
        # Коллекция для успешных паттернов
        self.patterns_collection = self.chroma_client.get_or_create_collection(
            name="successful_patterns",
            metadata={"description": "Successful content patterns"}
        )
        
        # Коллекция для стиля пользователя
        self.style_collection = self.chroma_client.get_or_create_collection(
            name="user_style",
            metadata={"description": "User style preferences"}
        )
    
    # === Project Operations ===
    
    def create_project(self, name: str, description: str = "") -> int:
        """Создать новый проект"""
        conn = sqlite3.connect(self.sqlite_db)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO projects (name, description) VALUES (?, ?)",
            (name, description)
        )
        project_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return project_id
    
    def get_project(self, project_id: int) -> Optional[Dict]:
        """Получить проект по ID"""
        conn = sqlite3.connect(self.sqlite_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM projects WHERE id = ?", (project_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def update_project_stage(self, project_id: int, stage: str) -> bool:
        """Обновить стадию проекта"""
        conn = sqlite3.connect(self.sqlite_db)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE projects SET current_stage = ?, updated_at = ? WHERE id = ?",
            (stage, datetime.now(), project_id)
        )
        conn.commit()
        conn.close()
        return True
    
    def get_all_projects(self) -> List[Dict]:
        """Получить все проекты"""
        conn = sqlite3.connect(self.sqlite_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM projects ORDER BY updated_at DESC")
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # === Agent Messages ===
    
    def add_agent_message(self, project_id: int, agent_name: str, 
                          stage: str, content: str) -> int:
        """Добавить сообщение от агента"""
        conn = sqlite3.connect(self.sqlite_db)
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO agent_messages 
               (project_id, agent_name, stage, content) 
               VALUES (?, ?, ?, ?)""",
            (project_id, agent_name, stage, content)
        )
        message_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return message_id
    
    def approve_agent_message(self, message_id: int) -> bool:
        """Утвердить сообщение агента"""
        conn = sqlite3.connect(self.sqlite_db)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE agent_messages SET status = 'approved' WHERE id = ?",
            (message_id,)
        )
        conn.commit()
        conn.close()
        return True
    
    def reject_agent_message(self, message_id: int) -> bool:
        """Отклонить сообщение агента"""
        conn = sqlite3.connect(self.sqlite_db)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE agent_messages SET status = 'rejected' WHERE id = ?",
            (message_id,)
        )
        conn.commit()
        conn.close()
        return True
    
    def get_project_messages(self, project_id: int) -> List[Dict]:
        """Получить все сообщения проекта"""
        conn = sqlite3.connect(self.sqlite_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM agent_messages WHERE project_id = ? ORDER BY created_at",
            (project_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    # === User Preferences ===
    
    def save_preference(self, pref_type: str, pref_key: str, pref_value: str):
        """Сохранить предпочтение пользователя"""
        conn = sqlite3.connect(self.sqlite_db)
        cursor = conn.cursor()
        cursor.execute(
            """INSERT OR REPLACE INTO user_preferences 
               (preference_type, preference_key, preference_value, created_at) 
               VALUES (?, ?, ?, ?)""",
            (pref_type, pref_key, pref_value, datetime.now())
        )
        conn.commit()
        conn.close()
    
    def get_preferences(self, pref_type: str) -> Dict[str, str]:
        """Получить предпочтения типа"""
        conn = sqlite3.connect(self.sqlite_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(
            "SELECT preference_key, preference_value FROM user_preferences WHERE preference_type = ?",
            (pref_type,)
        )
        rows = cursor.fetchall()
        conn.close()
        return {row["preference_key"]: row["preference_value"] for row in rows}
    
    # === Vector Memory (ChromaDB) ===
    
    def store_script(self, script_id: str, script_content: str, 
                     metadata: Optional[Dict] = None):
        """Сохранить сценарий в векторную память"""
        self.scripts_collection.add(
            documents=[script_content],
            ids=[script_id],
            metadatas=[metadata or {}]
        )
    
    def search_similar_scripts(self, query: str, n_results: int = 5) -> List:
        """Найти похожие сценарии"""
        results = self.scripts_collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results
    
    def store_pattern(self, pattern_id: str, pattern_content: str,
                      metadata: Optional[Dict] = None):
        """Сохранить успешный паттерн"""
        self.patterns_collection.add(
            documents=[pattern_content],
            ids=[pattern_id],
            metadatas=[metadata or {}]
        )
    
    def search_similar_patterns(self, query: str, n_results: int = 5) -> List:
        """Найти похожие паттерны"""
        results = self.patterns_collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results
    
    def store_style(self, style_id: str, style_content: str,
                    metadata: Optional[Dict] = None):
        """Сохранить элемент стиля"""
        self.style_collection.add(
            documents=[style_content],
            ids=[style_id],
            metadatas=[metadata or {}]
        )
    
    def search_user_style(self, query: str, n_results: int = 5) -> List:
        """Найти элементы стиля пользователя"""
        results = self.style_collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results
    
    # === Analytics ===
    
    def record_metric(self, project_id: int, metric_name: str, 
                      metric_value: float):
        """Записать метрику аналитики"""
        conn = sqlite3.connect(self.sqlite_db)
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO analytics 
               (project_id, metric_name, metric_value) 
               VALUES (?, ?, ?)""",
            (project_id, metric_name, metric_value)
        )
        conn.commit()
        conn.close()
    
    def get_project_analytics(self, project_id: int) -> List[Dict]:
        """Получить аналитику проекта"""
        conn = sqlite3.connect(self.sqlite_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM analytics WHERE project_id = ? ORDER BY recorded_at DESC",
            (project_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]


# Singleton instance
memory_manager = MemoryManager()
