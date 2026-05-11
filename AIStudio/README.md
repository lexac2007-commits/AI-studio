# 🧠 AIStudio — Autonomous AI Content Production System

Локальная AI-система управления контентом Instagram Reels, работающая как виртуальная команда специалистов.

## 🎯 Общая концепция

AIStudio — это desktop приложение (не веб-сайт), локально работающая система на ПК пользователя с AI-командой из специализированных агентов.

### Ключевые особенности:
- **Desktop приложение** (Electron + React)
- **Локальная работа** без облачной зависимости
- **AI-команда** из 7 специализированных агентов
- **Pipeline производства** с утверждением каждого этапа
- **Система памяти** на ChromaDB + SQLite
- **Полностью бесплатное** решение (open-source + local AI)

## 👥 AI-сотрудники системы

| Агент | Роль | Ответственность |
|-------|------|-----------------|
| 🎯 Trend Hunter | Контент-креативщик | Анализ трендов, вирусные форматы, идеи контента |
| 🎬 Director | Режиссёр-сценарист | Сценарии, кадры, субтитры, структура монтажа |
| 🎨 Art Director | Арт-директор | Визуальный стиль, цветовая палитра, mood |
| 🎵 Music Editor | Музыкальный редактор | Подбор музыки, beat sync, sound effects |
| 📱 Instagram Manager | Менеджер публикаций | Планирование, API, аналитика |
| 🔧 IT Specialist | Системный администратор | Мониторинг, проверка моделей, ошибки |
| 💾 Memory Manager | Система памяти | История проектов, стиль пользователя, долгосрочная память |

## ⚙️ Pipeline работы

```
IDEA → SCRIPT → ART → MUSIC → PRODUCTION → POSTING → ANALYTICS
  ↓        ↓        ↓       ↓          ↓          ↓         ↓
Утверждение пользователем на каждом этапе!
```

### Этапы:
1. **IDEA** — Trend Hunter генерирует идеи
2. **SCRIPT** — Director создаёт сценарий
3. **ART** — Art Director задаёт стиль
4. **MUSIC** — Music Editor подбирает музыку
5. **PRODUCTION READY** — Финальный пакет инструкций
6. **POSTING** — Публикация через Instagram API
7. **ANALYTICS** — Анализ результатов

## 📁 Структура проекта

```
AIStudio/
├── frontend/          # React UI (Electron)
├── backend/           # Python API (FastAPI)
├── agents/            # Логика AI агентов
├── memory/            # ChromaDB + SQLite
├── analytics/         # Instagram данные
├── services/          # Instagram API, scraping
├── ollama/            # Интеграция локальных моделей
└── storage/           # Проекты и файлы
```

## 🤖 AI модели

Используются локальные модели через Ollama:
- Qwen2.5 / Qwen3
- Llama 3 (опционально)
- Лёгкие модели для быстрого ответа

## 🚀 Установка и запуск

### Требования:
- Node.js 18+
- Python 3.10+
- Ollama (для локальных AI моделей)

### Установка:

```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install

# Запуск Ollama моделей
ollama pull qwen2.5
```

### Запуск:
```bash
# Backend сервер
python backend/main.py

# Frontend (в development режиме)
cd frontend
npm run dev
```

## 📦 Основные функции (MVP)

- ✅ Создание проектов
- ✅ AI агенты с ролями
- ✅ Pipeline утверждений
- ✅ Память системы
- ✅ Локальный запуск
- ✅ Файловая система

## 🔮 Планы развития

- Instagram автопостинг
- Аналитика Reels
- Трендовый scraping
- Автоматический монтаж
- Voice generation

## ⚠️ Ограничения

- Работает только локально
- Бесплатно (open-source)
- Без облачной зависимости (кроме Instagram API при необходимости)
- Без перегрузки UI
- Без спама от агентов

## 📄 Лицензия

MIT License

---

**AIStudio** — ваша локальная AI production studio для полного цикла создания Instagram Reels контента.
