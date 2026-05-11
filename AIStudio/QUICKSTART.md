# AIStudio - Quick Start Guide

## 🚀 Быстрый старт

### 1. Требования

- **Python 3.10+**
- **Node.js 18+**
- **Ollama** (для локальных AI моделей)

### 2. Установка Ollama

```bash
# Windows: скачайте с https://ollama.ai
# macOS:
brew install ollama

# Linux:
curl -fsSL https://ollama.ai/install.sh | sh

# Запустите Ollama
ollama serve

# Установите модель
ollama pull qwen2.5
```

### 3. Установка Backend

```bash
cd backend

# Создайте виртуальное окружение
python -m venv venv

# Активируйте
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt
```

### 4. Установка Frontend

```bash
cd frontend

# Установите зависимости
npm install
```

### 5. Запуск приложения

#### Terminal 1 - Backend:
```bash
cd backend
# Активируйте venv если нужно
python main.py
```

Backend запустится на `http://localhost:8000`

#### Terminal 2 - Frontend:
```bash
cd frontend
npm run dev
```

Frontend запустится на `http://localhost:5173`

### 6. Открыть приложение

Откройте браузер и перейдите на `http://localhost:5173`

Или соберите Desktop приложение:

```bash
cd frontend
npm run electron:build
```

## 📁 Структура проекта

```
AIStudio/
├── backend/              # Python FastAPI сервер
│   ├── main.py          # API endpoints
│   ├── config.py        # Конфигурация
│   ├── agents/          # AI агенты
│   │   └── agents.py    # Логика агентов
│   └── memory/          # Система памяти
│       └── database.py  # ChromaDB + SQLite
├── frontend/            # React + Electron UI
│   ├── src/
│   │   ├── components/  # React компоненты
│   │   ├── store/       # Zustand store
│   │   └── App.jsx      # Главный компонент
│   └── electron/        # Electron файлы
├── storage/            # Хранение проектов
└── memory/             # Базы данных
```

## 🎯 Как использовать

1. **Создайте проект** — нажмите "New Project"
2. **Выберите стадию** — IDEA, SCRIPT, ART, MUSIC, и т.д.
3. **Взаимодействуйте с агентом** — опишите что нужно
4. **Утвердите результат** — approve/reject
5. **Перейдите к следующей стадии**

## 🔧 Настройка

### Переменные окружения (backend/.env)

```env
OLLAMA_HOST=http://localhost:11434
DEFAULT_MODEL=qwen2.5
API_HOST=0.0.0.0
API_PORT=8000
```

### Instagram API (опционально)

Для автопостинга добавьте в `.env`:

```env
INSTAGRAM_CLIENT_ID=your_client_id
INSTAGRAM_CLIENT_SECRET=your_secret
INSTAGRAM_ACCESS_TOKEN=your_token
```

## ⚠️ Возможные проблемы

### Ollama не подключается
```bash
# Проверьте что Ollama запущен
ollama list

# Если пусто, установите модель
ollama pull qwen2.5
```

### Порт занят
Измените порт в `backend/config.py`:
```python
API_PORT = 8001  # вместо 8000
```

## 📝 API Endpoints

- `GET /` — проверка статуса
- `GET /agents` — список агентов
- `POST /projects` — создать проект
- `GET /projects` — все проекты
- `POST /agents/{type}/generate` — генерация ответа
- `POST /messages/{id}/approve` — утверждение
- `POST /projects/{id}/advance-stage` — следующая стадия

---

**AIStudio** — ваша локальная AI production studio для Instagram Reels 🎬
