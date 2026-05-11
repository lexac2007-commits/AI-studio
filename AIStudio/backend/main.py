"""
AIStudio Backend API
FastAPI сервер для управления AI агентами и проектами
"""
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict
import uvicorn

from config import API_HOST, API_PORT, PIPELINE_STAGES, AGENTS
from memory.database import memory_manager
from agents.agents import get_agent, get_all_agents

# Инициализация FastAPI приложения
app = FastAPI(
    title="AIStudio API",
    description="API для локальной AI системы производства Instagram Reels",
    version="1.0.0"
)

# CORS middleware для frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В production настроить конкретно
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# === Pydantic Models ===

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = ""

class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str
    current_stage: str
    status: str
    created_at: str
    updated_at: str

class AgentRequest(BaseModel):
    project_id: int
    user_input: str
    context: Optional[str] = ""

class MessageApproval(BaseModel):
    message_id: int
    approved: bool
    feedback: Optional[str] = ""

class StageAdvance(BaseModel):
    project_id: int
    new_stage: str


# === Health & System Endpoints ===

@app.get("/")
async def root():
    """Root endpoint - проверка работы API"""
    return {
        "service": "AIStudio API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Проверка здоровья системы"""
    return {
        "api": "healthy",
        "memory": "connected",
        "pipeline_stages": PIPELINE_STAGES
    }

@app.get("/agents")
async def list_agents():
    """Получить список всех AI агентов"""
    return {
        "agents": [
            {
                "key": key,
                "name": agent["name"],
                "role": agent["role"],
                "emoji": agent["emoji"],
                "stage": agent["stage"]
            }
            for key, agent in AGENTS.items()
        ]
    }


# === Project Endpoints ===

@app.post("/projects", response_model=ProjectResponse)
async def create_project(project: ProjectCreate):
    """Создать новый проект"""
    try:
        project_id = memory_manager.create_project(
            name=project.name,
            description=project.description or ""
        )
        
        proj_data = memory_manager.get_project(project_id)
        return ProjectResponse(**proj_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/projects")
async def list_projects():
    """Получить все проекты"""
    try:
        projects = memory_manager.get_all_projects()
        return {"projects": projects}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/projects/{project_id}")
async def get_project(project_id: int):
    """Получить проект по ID"""
    try:
        project = memory_manager.get_project(project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        return {"project": project}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/projects/{project_id}/messages")
async def get_project_messages(project_id: int):
    """Получить все сообщения проекта"""
    try:
        messages = memory_manager.get_project_messages(project_id)
        return {"messages": messages}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# === Agent Interaction Endpoints ===

@app.post("/agents/{agent_type}/generate")
async def agent_generate(agent_type: str, request: AgentRequest):
    """Генерация ответа от конкретного агента"""
    try:
        agent = get_agent(agent_type)
        if not agent:
            raise HTTPException(status_code=404, detail=f"Agent '{agent_type}' not found")
        
        # Получаем проект для контекста
        project = memory_manager.get_project(request.project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        
        # Формируем полный контекст
        context = f"Проект: {project['name']}\nСтадия: {project['current_stage']}\nОписание: {project['description']}"
        if request.context:
            context += f"\nДополнительно: {request.context}"
        
        # Генерируем ответ через AI
        response_content = agent.generate(context=context, user_input=request.user_input)
        
        # Сохраняем сообщение в базу
        message_id = memory_manager.add_agent_message(
            project_id=request.project_id,
            agent_name=agent.name,
            stage=agent.stage,
            content=response_content
        )
        
        return {
            "message_id": message_id,
            "agent": agent.name,
            "emoji": agent.emoji,
            "stage": agent.stage,
            "content": response_content,
            "status": "pending"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# === Approval Endpoints ===

@app.post("/messages/{message_id}/approve")
async def approve_message(message_id: int, approval: MessageApproval):
    """Утвердить или отклонить сообщение агента"""
    try:
        if approval.approved:
            memory_manager.approve_agent_message(message_id)
            status = "approved"
        else:
            memory_manager.reject_agent_message(message_id)
            status = "rejected"
        
        return {
            "message_id": message_id,
            "status": status,
            "feedback": approval.feedback
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# === Pipeline Management ===

@app.post("/projects/{project_id}/advance-stage")
async def advance_stage(project_id: int, stage_data: StageAdvance):
    """Перейти к следующей стадии pipeline"""
    try:
        project = memory_manager.get_project(project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        
        new_stage = stage_data.new_stage.upper()
        if new_stage not in PIPELINE_STAGES:
            raise HTTPException(
                status_code=400, 
                detail=f"Invalid stage. Must be one of: {PIPELINE_STAGES}"
            )
        
        memory_manager.update_project_stage(project_id, new_stage)
        
        return {
            "project_id": project_id,
            "previous_stage": project["current_stage"],
            "new_stage": new_stage,
            "success": True
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/projects/{project_id}/next-agent")
async def get_next_agent(project_id: int):
    """Получить следующего агента для текущей стадии"""
    try:
        project = memory_manager.get_project(project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        
        current_stage = project["current_stage"]
        
        # Находим агента для текущей стадии
        next_agent = None
        for key, agent_info in AGENTS.items():
            if agent_info["stage"] == current_stage:
                next_agent = {
                    "key": key,
                    "name": agent_info["name"],
                    "role": agent_info["role"],
                    "emoji": agent_info["emoji"]
                }
                break
        
        return {
            "project_id": project_id,
            "current_stage": current_stage,
            "next_agent": next_agent
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# === Memory & Preferences ===

@app.get("/preferences/{pref_type}")
async def get_user_preferences(pref_type: str):
    """Получить предпочтения пользователя"""
    try:
        preferences = memory_manager.get_preferences(pref_type)
        return {"preferences": preferences}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/preferences")
async def save_preference(pref_type: str, pref_key: str, pref_value: str):
    """Сохранить предпочтение пользователя"""
    try:
        memory_manager.save_preference(pref_type, pref_key, pref_value)
        return {"success": True, "type": pref_type, "key": pref_key}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# === Analytics ===

@app.get("/projects/{project_id}/analytics")
async def get_project_analytics(project_id: int):
    """Получить аналитику проекта"""
    try:
        analytics = memory_manager.get_project_analytics(project_id)
        return {"analytics": analytics}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/projects/{project_id}/analytics")
async def record_metric(project_id: int, metric_name: str, metric_value: float):
    """Записать метрику аналитики"""
    try:
        memory_manager.record_metric(project_id, metric_name, metric_value)
        return {"success": True, "metric": metric_name, "value": metric_value}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# === Main Entry Point ===

if __name__ == "__main__":
    print(f"🚀 AIStudio API starting on {API_HOST}:{API_PORT}")
    print(f"📁 Storage directory: /workspace/AIStudio/storage")
    print(f"💾 Memory directory: /workspace/AIStudio/memory")
    uvicorn.run(app, host=API_HOST, port=API_PORT)
