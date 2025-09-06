#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Persona Dev Assistant Dashboard - 專案結構生成器
"""

import os
import shutil
from pathlib import Path

def create_project_structure():
    """建立專案資料夾結構"""
    
    print("=" * 50)
    print("   Persona Dev Assistant Dashboard")
    print("         專案結構生成器")
    print("=" * 50)
    print()
    
    project_name = "persona_dev_dashboard"
    
    # 檢查是否已存在專案資料夾
    if os.path.exists(project_name):
        print(f"警告: 專案資料夾 '{project_name}' 已存在")
        choice = input("是否要覆蓋現有專案? (y/N): ").strip().lower()
        if choice != 'y':
            print("取消建立專案")
            return False
        print("刪除現有專案資料夾...")
        shutil.rmtree(project_name)
    
    print("建立專案資料夾結構...")
    
    # 建立資料夾結構
    folders = [
        project_name,
        f"{project_name}/ui",
        f"{project_name}/core", 
        f"{project_name}/integrations",
        f"{project_name}/data",
        f"{project_name}/data/database",
        f"{project_name}/data/personas",
        f"{project_name}/data/personas/templates",
        f"{project_name}/data/personas/custom",
        f"{project_name}/data/projects",
        f"{project_name}/utils",
        f"{project_name}/docs",
        f"{project_name}/logs",
        f"{project_name}/backup"
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
    
    print("✅ 資料夾結構建立完成")
    print()
    print("建立檔案...")
    
    # 建立檔案內容
    files_content = {
        f"{project_name}/README.md": """# Persona Dev Assistant Dashboard

這是一個智能角色助手儀表板，支援多角色對話和任務管理。

## 快速開始

1. 執行 setup_project.py 建立專案結構
2. 設定 .env 檔案中的 API 金鑰
3. 執行 start_env.bat 啟動應用程式

## 功能特色

- 🎭 多角色智能對話
- 🤖 Groq AI 模型整合
- 📊 進度追蹤與監控
- 💾 對話歷史管理
- 🛠️ LangChain 工具鏈

## 系統需求

- Python 3.8+
- Groq API Key
""",
        
        f"{project_name}/.gitignore": """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
share/python-wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
*.manifest
*.spec

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Database
*.db
*.sqlite
*.sqlite3

# Logs
*.log
logs/

# Backup
backup/
*.bak

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
""",

        # UI 模組檔案
        f"{project_name}/ui/__init__.py": '"""UI 組件模組"""',
        f"{project_name}/ui/persona_selector.py": '''"""角色選擇器組件"""
import streamlit as st
from typing import List, Dict

class PersonaSelector:
    """角色選擇器類"""
    
    def __init__(self):
        pass
    
    def render(self, personas: List[Dict]) -> str:
        """渲染角色選擇器"""
        persona_names = [p.get("name", "") for p in personas]
        return st.selectbox("選擇角色", persona_names)
''',

        f"{project_name}/ui/tool_configurator.py": '''"""工具配置面板組件"""
import streamlit as st
from typing import List

class ToolConfigurator:
    """工具配置面板類"""
    
    def __init__(self):
        self.available_tools = [
            "Memory", "Tools", "AgentExecutor", 
            "Chains", "Retrievers"
        ]
    
    def render(self) -> Dict:
        """渲染工具配置面板"""
        use_langchain = st.checkbox("啟用 LangChain", value=True)
        
        tools = []
        if use_langchain:
            tools = st.multiselect(
                "選擇工具",
                self.available_tools,
                default=["Memory", "Tools"]
            )
        
        return {
            "use_langchain": use_langchain,
            "selected_tools": tools
        }
''',

        f"{project_name}/ui/chat_interface.py": '''"""對話界面組件"""
import streamlit as st
from typing import List, Dict

class ChatInterface:
    """對話界面類"""
    
    def __init__(self):
        if "messages" not in st.session_state:
            st.session_state.messages = []
    
    def render_messages(self):
        """渲染對話訊息"""
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])
    
    def get_user_input(self) -> str:
        """取得用戶輸入"""
        return st.chat_input("輸入您的問題...")
    
    def add_message(self, role: str, content: str):
        """新增訊息"""
        st.session_state.messages.append({
            "role": role, 
            "content": content
        })
    
    def clear_messages(self):
        """清除所有訊息"""
        st.session_state.messages = []
''',

        f"{project_name}/ui/dashboard_views.py": '''"""儀表板視圖組件"""
import streamlit as st
import pandas as pd
from typing import List, Dict

class DashboardViews:
    """儀表板視圖類"""
    
    def __init__(self):
        pass
    
    def render_metrics(self, metrics: Dict):
        """渲染指標卡片"""
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("總對話數", metrics.get("total_conversations", 0))
        
        with col2:
            st.metric("活躍角色", metrics.get("active_personas", 0))
        
        with col3:
            st.metric("今日對話", metrics.get("today_conversations", 0))
    
    def render_conversation_history(self, conversations: List):
        """渲染對話歷史"""
        if conversations:
            for conv in conversations[:5]:
                with st.expander(f"{conv[1]} - {conv[5][:19]}"):
                    st.write(f"**問題:** {conv[2][:100]}...")
                    st.write(f"**回應:** {conv[3][:100]}...")
                    st.write(f"**模型:** {conv[4]}")
        else:
            st.info("尚無對話記錄")
''',

        # Core 模組檔案
        f"{project_name}/core/__init__.py": '"""核心業務邏輯模組"""',
        f"{project_name}/core/persona_manager.py": '''"""角色管理模組"""
import json
import sqlite3
from typing import Dict, List, Optional

class PersonaManager:
    """角色管理器"""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
    
    def get_all_personas(self) -> List[Dict]:
        """取得所有角色"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM personas ORDER BY name')
        personas = cursor.fetchall()
        conn.close()
        return personas
    
    def get_persona_by_name(self, name: str) -> Optional[Dict]:
        """根據名稱取得角色"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM personas WHERE name = ?', (name,))
        persona = cursor.fetchone()
        conn.close()
        return persona
    
    def create_persona(self, persona_data: Dict) -> bool:
        """建立新角色"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO personas (name, goal, task_scope, backstory, tools_preference)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                persona_data["name"],
                persona_data["goal"],
                persona_data["task_scope"],
                persona_data["backstory"],
                json.dumps(persona_data.get("tools_preference", []))
            ))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"建立角色錯誤: {e}")
            return False
''',

        f"{project_name}/core/conversation_handler.py": '''"""對話處理模組"""
from typing import List, Dict, Optional

class ConversationHandler:
    """對話處理器"""
    
    def __init__(self, groq_client, db_manager):
        self.groq_client = groq_client
        self.db_manager = db_manager
    
    def process_message(self, 
                       user_message: str, 
                       persona_name: str, 
                       model: str = "mixtral-8x7b-32768",
                       temperature: float = 0.7) -> str:
        """處理用戶訊息並生成回應"""
        
        # 取得角色資訊
        persona = self.db_manager.get_persona_by_name(persona_name)
        
        # 構建系統提示詞
        if persona:
            system_prompt = f"""
你是一位{persona_name}。

目標：{persona[2]}
任務範疇：{persona[3]}
背景：{persona[4]}

請根據你的角色特性來回應用戶的問題，提供專業且實用的建議。
使用繁體中文回應。
"""
        else:
            system_prompt = "你是一位專業的助手，請提供有用的建議。"
        
        # 構建訊息
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ]
        
        # 呼叫 API
        response = self.groq_client.chat_completion(
            messages=messages,
            model=model,
            temperature=temperature
        )
        
        # 儲存對話
        self.db_manager.save_conversation(
            persona_name, user_message, response, model
        )
        
        return response
''',

        f"{project_name}/core/tool_orchestrator.py": '''"""工具編排模組"""
from typing import Any, Dict, List

class ToolOrchestrator:
    """工具編排器"""
    
    def __init__(self):
        self.available_tools = {
            "Memory": self._memory_tool,
            "Tools": self._tools_manager,
            "AgentExecutor": self._agent_executor,
            "Chains": self._chains_manager,
            "Retrievers": self._retrievers_manager
        }
    
    def execute_tools(self, selected_tools: List[str], context: Dict) -> Dict:
        """執行選定的工具"""
        results = {}
        
        for tool_name in selected_tools:
            if tool_name in self.available_tools:
                results[tool_name] = self.available_tools[tool_name](context)
        
        return results
    
    def _memory_tool(self, context: Dict) -> Any:
        """記憶工具"""
        return {"status": "memory_enabled"}
    
    def _tools_manager(self, context: Dict) -> Any:
        """工具管理器"""
        return {"status": "tools_active"}
    
    def _agent_executor(self, context: Dict) -> Any:
        """代理執行器"""
        return {"status": "agent_ready"}
    
    def _chains_manager(self, context: Dict) -> Any:
        """鏈管理器"""
        return {"status": "chains_configured"}
    
    def _retrievers_manager(self, context: Dict) -> Any:
        """檢索器管理"""
        return {"status": "retrievers_active"}
''',

        f"{project_name}/core/progress_tracker.py": '''"""進度追蹤模組"""
import sqlite3
from datetime import datetime
from typing import Dict, List

class ProgressTracker:
    """進度追蹤器"""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
    
    def get_statistics(self) -> Dict:
        """取得統計資訊"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 總對話數
        cursor.execute('SELECT COUNT(*) FROM conversations')
        total_conversations = cursor.fetchone()[0]
        
        # 活躍角色數
        cursor.execute('SELECT COUNT(DISTINCT persona_name) FROM conversations')
        active_personas = cursor.fetchone()[0]
        
        # 今日對話數
        today = datetime.now().strftime('%Y-%m-%d')
        cursor.execute('SELECT COUNT(*) FROM conversations WHERE DATE(timestamp) = ?', (today,))
        today_conversations = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            "total_conversations": total_conversations,
            "active_personas": active_personas,
            "today_conversations": today_conversations
        }
    
    def get_conversation_trends(self, days: int = 7) -> List[Dict]:
        """取得對話趨勢"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT DATE(timestamp) as date, COUNT(*) as count
            FROM conversations 
            WHERE timestamp >= datetime('now', '-{} days')
            GROUP BY DATE(timestamp)
            ORDER BY date
        '''.format(days))
        
        trends = [{"date": row[0], "count": row[1]} for row in cursor.fetchall()]
        conn.close()
        
        return trends
''',

        # Integrations 模組檔案
        f"{project_name}/integrations/__init__.py": '"""外部整合模組"""',
        f"{project_name}/integrations/groq_client.py": '''"""Groq API 客戶端"""
import os
from groq import Groq
from typing import List, Dict

class GroqClient:
    """Groq API 客戶端"""
    
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if self.api_key:
            self.client = Groq(api_key=self.api_key)
        else:
            self.client = None
    
    def get_available_models(self) -> List[str]:
        """取得可用的模型清單"""
        return [
            "mixtral-8x7b-32768",
            "llama3-70b-8192", 
            "llama3-8b-8192",
            "gemma2-9b-it",
            "gemma-7b-it"
        ]
    
    def chat_completion(self, 
                       messages: List[Dict], 
                       model: str = "mixtral-8x7b-32768",
                       temperature: float = 0.7) -> str:
        """呼叫 Groq API 進行對話"""
        if not self.client:
            return "錯誤：未設定 GROQ_API_KEY"
        
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=4096
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"API 呼叫錯誤：{str(e)}"
''',

        f"{project_name}/integrations/langchain_tools.py": '''"""LangChain 工具集"""
from typing import List, Dict, Any

class LangChainTools:
    """LangChain 工具集成"""
    
    def __init__(self):
        self.tools = {}
        self.memory = None
        self.chains = {}
    
    def initialize_memory(self) -> bool:
        """初始化記憶模組"""
        try:
            # 這裡可以整合 LangChain Memory
            self.memory = {"type": "conversation_buffer"}
            return True
        except Exception as e:
            print(f"記憶模組初始化錯誤: {e}")
            return False
    
    def load_tools(self, tool_names: List[str]) -> Dict:
        """載入指定的工具"""
        loaded_tools = {}
        
        for tool_name in tool_names:
            try:
                # 這裡可以整合各種 LangChain Tools
                loaded_tools[tool_name] = {"status": "loaded"}
            except Exception as e:
                loaded_tools[tool_name] = {"status": "error", "error": str(e)}
        
        return loaded_tools
    
    def create_agent_executor(self, tools: List, model) -> Any:
        """建立代理執行器"""
        # 這裡可以整合 LangChain AgentExecutor
        return {"status": "agent_executor_created"}
''',

        f"{project_name}/integrations/crew_ai_integration.py": '''"""CREW AI 整合模組"""
from typing import List, Dict, Any

class CrewAIIntegration:
    """CREW AI 整合"""
    
    def __init__(self):
        self.agents = {}
        self.tasks = {}
        self.crews = {}
    
    def create_agent(self, agent_config: Dict) -> str:
        """建立 CREW AI 代理"""
        agent_id = f"agent_{len(self.agents) + 1}"
        
        # 這裡可以整合 CREW AI Agent
        self.agents[agent_id] = {
            "role": agent_config.get("role"),
            "goal": agent_config.get("goal"),
            "backstory": agent_config.get("backstory"),
            "tools": agent_config.get("tools", [])
        }
        
        return agent_id
    
    def create_task(self, task_config: Dict) -> str:
        """建立任務"""
        task_id = f"task_{len(self.tasks) + 1}"
        
        self.tasks[task_id] = {
            "description": task_config.get("description"),
            "agent_id": task_config.get("agent_id"),
            "expected_output": task_config.get("expected_output")
        }
        
        return task_id
    
    def create_crew(self, agents: List[str], tasks: List[str]) -> str:
        """建立團隊"""
        crew_id = f"crew_{len(self.crews) + 1}"
        
        self.crews[crew_id] = {
            "agents": agents,
            "tasks": tasks,
            "process": "sequential"
        }
        
        return crew_id
    
    def execute_crew(self, crew_id: str) -> Dict:
        """執行團隊任務"""
        if crew_id not in self.crews:
            return {"error": "團隊不存在"}
        
        # 這裡可以整合 CREW AI 執行邏輯
        return {"status": "completed", "result": "任務執行完成"}
''',

        # Utils 模組檔案
        f"{project_name}/utils/__init__.py": '"""工具函式模組"""',
        f"{project_name}/utils/config_manager.py": '''"""配置管理工具"""
import os
import json
from dotenv import load_dotenv
from typing import Dict, Any

class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_path: str = "data/config.json"):
        self.config_path = config_path
        self.config = {}
        self.load_config()
        load_dotenv()
    
    def load_config(self) -> Dict:
        """載入配置檔案"""
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            else:
                self.config = self.get_default_config()
                self.save_config()
        except Exception as e:
            print(f"載入配置錯誤: {e}")
            self.config = self.get_default_config()
        
        return self.config
    
    def save_config(self) -> bool:
        """儲存配置檔案"""
        try:
            os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"儲存配置錯誤: {e}")
            return False
    
    def get_default_config(self) -> Dict:
        """取得預設配置"""
        return {
            "app": {
                "name": "Persona Dev Assistant Dashboard",
                "version": "1.0.0",
                "debug": False
            },
            "database": {
                "path": "data/database/persona_dev.db"
            },
            "models": {
                "default_model": "mixtral-8x7b-32768",
                "temperature": 0.7
            }
        }
    
    def get(self, key: str, default=None) -> Any:
        """取得配置值"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any) -> bool:
        """設定配置值"""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
        return self.save_config()
''',

        f"{project_name}/utils/logger.py": '''"""日誌系統"""
import logging
import os
from datetime import datetime
from typing import Optional

class Logger:
    """日誌管理器"""
    
    def __init__(self, name: str = "persona_dev", log_dir: str = "logs"):
        self.name = name
        self.log_dir = log_dir
        self.logger = None
        self.setup_logger()
    
    def setup_logger(self) -> None:
        """設定日誌記錄器"""
        # 建立日誌目錄
        os.makedirs(self.log_dir, exist_ok=True)
        
        # 建立記錄器
        self.logger = logging.getLogger(self.name)
        self.logger.setLevel(logging.INFO)
        
        # 清除現有的處理器
        self.logger.handlers.clear()
        
        # 檔案處理器
        log_file = os.path.join(
            self.log_dir, 
            f"{self.name}_{datetime.now().strftime('%Y%m%d')}.log"
        )
        
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.INFO)
        
        # 控制台處理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        
        # 格式設定
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # 加入處理器
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def info(self, message: str) -> None:
        """記錄資訊"""
        self.logger.info(message)
    
    def warning(self, message: str) -> None:
        """記錄警告"""
        self.logger.warning(message)
    
    def error(self, message: str) -> None:
        """記錄錯誤"""
        self.logger.error(message)
    
    def debug(self, message: str) -> None:
        """記錄除錯"""
        self.logger.debug(message)
''',

        f"{project_name}/utils/validators.py": '''"""資料驗證工具"""
import re
from typing import Any, Dict, List, Optional

class Validators:
    """資料驗證器"""
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """驗證電子郵件格式"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_persona_data(data: Dict) -> List[str]:
        """驗證角色資料"""
        errors = []
        
        required_fields = ['name', 'goal', 'task_scope', 'backstory']
        
        for field in required_fields:
            if field not in data or not data[field].strip():
                errors.append(f"缺少必要欄位: {field}")
        
        # 檢查名稱長度
        if 'name' in data and len(data['name']) > 50:
            errors.append("角色名稱不能超過50個字元")
        
        return errors
    
    @staticmethod
    def validate_api_key(api_key: str) -> bool:
        """驗證 API 金鑰格式"""
        if not api_key or len(api_key) < 10:
            return False
        
        # 簡單的格式檢查
        if not re.match(r'^[a-zA-Z0-9_-]+$', api_key):
            return False
        
        return True
    
    @staticmethod
    def sanitize_input(text: str) -> str:
        """清理輸入文字"""
        if not text:
            return ""
        
        # 移除危險字元
        dangerous_chars = ['<', '>', '"', "'", '&']
        
        for char in dangerous_chars:
            text = text.replace(char, '')
        
        return text.strip()
''',

        # 文件檔案
        f"{project_name}/docs/api_reference.md": """# API 參考文件

## Groq API

### 支援的模型

- `mixtral-8x7b-32768` - Mixtral 8x7B (推薦)
- `llama3-70b-8192` - Llama 3 70B
- `llama3-8b-8192` - Llama 3 8B
- `gemma2-9b-it` - Gemma 2 9B
- `gemma-7b-it` - Gemma 7B

### 參數設定

- `temperature`: 創意度 (0.0-1.0)
- `max_tokens`: 最大回應長度
- `top_p`: 核心採樣參數

## 資料庫結構

### personas 表

| 欄位 | 類型 | 說明 |
|------|------|------|
| id | INTEGER | 主鍵 |
| name | TEXT | 角色名稱 |
| goal | TEXT | 角色目標 |
| task_scope | TEXT | 任務範疇 |
| backstory | TEXT | 背景故事 |
| tools_preference | TEXT | 工具偏好 (JSON) |
| created_at | TIMESTAMP | 建立時間 |

### conversations 表

| 欄位 | 類型 | 說明 |
|------|------|------|
| id | INTEGER | 主鍵 |
| persona_name | TEXT | 角色名稱 |
| user_message | TEXT | 用戶訊息 |
| assistant_response | TEXT | 助手回應 |
| model_used | TEXT | 使用的模型 |
| timestamp | TIMESTAMP | 對話時間 |
""",

        f"{project_name}/docs/user_guide.md": """# 使用者指南

## 快速開始

### 1. 環境設定

1. 執行 `python setup_project.py` 建立專案結構
2. 安裝依賴套件: `pip install -r requirements.txt`
3. 設定環境變數檔案 `.env`

### 2. 設定 API 金鑰

在 `.env` 檔案中設定你的 Groq API 金鑰:

```
GROQ_API_KEY=your_actual_api_key_here
```

### 3. 啟動應用程式

```bash
streamlit run app.py
```

或使用批次檔案:

```bash
start_env.bat
```

## 功能說明

### 角色選擇

1. 在側邊欄選擇預設角色
2. 每個角色都有獨特的專業背景
3. 可檢視角色的目標和任務範疇

### 對話功能

1. 在對話框輸入問題
2. AI 會根據選擇的角色回應
3. 對話歷史會自動儲存

### 工具配置

1. 啟用或停用 LangChain
2. 選擇需要的工具模組
3. 調整模型參數

### 資料管理

1. 檢視對話統計
2. 匯出對話記錄
3. 清除對話歷史

## 故障排除

### 常見問題

**Q: API 無法連接**
A: 檢查 .env 檔案中的 GROQ_API_KEY 是否正確設定

**Q: 資料庫錯誤**
A: 刪除 data/persona_dev.db 檔案，重新啟動應用程式

**Q: 模組匯入錯誤**
A: 確認已安裝所有依賴套件: `pip install -r requirements.txt`
""",

        f"{project_name}/docs/development_notes.md": """# 開發筆記

## 架構說明

### 模組化設計

- **UI 模組**: 負責所有使用者界面組件
- **Core 模組**: 核心業務邏輯處理
- **Integrations 模組**: 外部 API 和服務整合
- **Utils 模組**: 通用工具函式

### 資料流向

```
User Input -> UI Components -> Core Logic -> Integrations -> External APIs
     ↓
Database Storage <- Response Processing <- API Response
```

## 擴展指南

### 新增角色

1. 修改 `DEFAULT_PERSONAS` 清單
2. 或透過資料庫直接新增
3. 重新啟動應用程式載入新角色

### 新增工具

1. 在 `ToolOrchestrator` 中新增工具方法
2. 更新 `available_tools` 字典
3. 在 UI 中加入選項

### 新增模型

1. 在 `GroqClient.get_available_models()` 中加入新模型
2. 確認模型在 Groq API 中可用
3. 更新文件說明

## 程式碼規範

### Python 風格

- 使用 Type Hints
- 遵循 PEP 8 規範
- 加入適當的 Docstrings

### 檔案組織

- 每個模組都有 `__init__.py`
- 相關功能放在同一個檔案
- 避免循環匯入

### 錯誤處理

- 使用 try-except 處理異常
- 記錄錯誤到日誌檔案
- 提供使用者友善的錯誤訊息

## 部署建議

### 本地開發

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

### 生產環境

考慮使用:
- Docker 容器化
- Nginx 反向代理
- SSL 憑證
- 資料庫備份策略
""",

        # 資料檔案
        f"{project_name}/data/personas/templates/default_personas.json": """{
  "personas": [
    {
      "name": "市場研究員",
      "goal": "分析市場趨勢、競爭對手",
      "task_scope": "市場調研、競品分析、趨勢報告",
      "backstory": "經驗豐富，擅長收集與分析市場數據，對消費者行為有深度洞察",
      "tools_preference": ["web_search", "data_analysis", "report_generation"]
    },
    {
      "name": "商業策略師",
      "goal": "制定商業計畫與行銷策略",
      "task_scope": "策略規劃、商業模式設計、行銷策略",
      "backstory": "熟悉創新策略與產品定位，擅長將市場洞察轉化為可執行的商業計畫",
      "tools_preference": ["strategic_planning", "business_modeling", "market_analysis"]
    },
    {
      "name": "技術架構師",
      "goal": "設計系統架構、模組化流程",
      "task_scope": "系統設計、技術選型、架構優化",
      "backstory": "精通系統設計與技術選型，注重可擴展性與穩定性，有豐富的大型專案經驗",
      "tools_preference": ["system_design", "code_review", "architecture_planning"]
    }
  ]
}""",

        f"{project_name}/data/config.json": """{
  "app": {
    "name": "Persona Dev Assistant Dashboard",
    "version": "1.0.0",
    "debug": false
  },
  "database": {
    "path": "data/database/persona_dev.db"
  },
  "models": {
    "default_model": "mixtral-8x7b-32768",
    "temperature": 0.7
  },
  "ui": {
    "theme": "light",
    "language": "zh-TW"
  }
}"""
    }
    
    # 寫入所有檔案
    for file_path, content in files_content.items():
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    print("✅ 檔案建立完成")
    print()
    print("=" * 50)
    print("專案結構建立完成！")
    print("=" * 50)
    print()
    print(f"📁 專案路徑: {os.path.abspath(project_name)}")
    print()
    print("📋 建立的檔案和資料夾:")
    print()
    print(f"📂 {project_name}/")
    print("├── 📄 README.md")
    print("├── 📄 .gitignore")
    print("├── 📄 app.py (請從提供的代碼複製)")
    print("├── 📄 requirements.txt (請從提供的代碼複製)")
    print("├── 📄 start_env.bat (請從提供的代碼複製)")
    print("├── 📄 .env (請從提供的模板複製並設定)")
    print("├── 📂 ui/ (含 4 個 Python 檔案)")
    print("├── 📂 core/ (含 4 個 Python 檔案)")
    print("├── 📂 integrations/ (含 3 個 Python 檔案)")
    print("├── 📂 utils/ (含 3 個 Python 檔案)")
    print("├── 📂 data/")
    print("│   ├── 📄 config.json")
    print("│   ├── 📂 database/")
    print("│   ├── 📂 personas/")
    print("│   │   ├── 📂 templates/")
    print("│   │   │   └── 📄 default_personas.json")
    print("│   │   └── 📂 custom/")
    print("│   └── 📂 projects/")
    print("├── 📂 docs/ (含 3 個 Markdown 檔案)")
    print("├── 📂 logs/")
    print("└── 📂 backup/")
    print()
    print("🚀 接下來的步驟:")
    print("1. 複製主要代碼檔案到專案資料夾")
    print("2. 設定 .env 檔案中的 API 金鑰")
    print("3. 安裝依賴套件: pip install -r requirements.txt")
    print("4. 執行 start_env.bat 啟動應用程式")
    print()
    print("=" * 50)
    
    return True

if __name__ == "__main__":
    create_project_structure()