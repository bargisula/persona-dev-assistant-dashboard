#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Persona Dev Assistant Dashboard - 專案結構生成器 (修正版)
"""

import os
import shutil
from pathlib import Path

def create_file(file_path, content):
    """建立檔案並寫入內容"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"建立檔案 {file_path} 失敗: {e}")
        return False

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
    
    # README.md
    readme_content = """# Persona Dev Assistant Dashboard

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
"""
    
    gitignore_content = """# Python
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
"""

    # 建立主要檔案
    create_file(f"{project_name}/README.md", readme_content)
    create_file(f"{project_name}/.gitignore", gitignore_content)
    
    # UI 模組檔案
    create_file(f"{project_name}/ui/__init__.py", '"""UI 組件模組"""')
    
    persona_selector_content = '''"""角色選擇器組件"""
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
'''
    create_file(f"{project_name}/ui/persona_selector.py", persona_selector_content)
    
    tool_configurator_content = '''"""工具配置面板組件"""
import streamlit as st
from typing import List, Dict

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
'''
    create_file(f"{project_name}/ui/tool_configurator.py", tool_configurator_content)
    
    chat_interface_content = '''"""對話界面組件"""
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
'''
    create_file(f"{project_name}/ui/chat_interface.py", chat_interface_content)
    
    dashboard_content = '''"""儀表板視圖組件"""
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
'''
    create_file(f"{project_name}/ui/dashboard_views.py", dashboard_content)
    
    # Core 模組檔案
    create_file(f"{project_name}/core/__init__.py", '"""核心業務邏輯模組"""')
    
    persona_manager_content = '''"""角色管理模組"""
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
            cursor.execute(\'\'\'
                INSERT INTO personas (name, goal, task_scope, backstory, tools_preference)
                VALUES (?, ?, ?, ?, ?)
            \'\'\', (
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
'''
    create_file(f"{project_name}/core/persona_manager.py", persona_manager_content)
    
    # 其他核心檔案 (簡化版)
    create_file(f"{project_name}/core/conversation_handler.py", '"""對話處理模組"""\n# TODO: 實作對話處理邏輯')
    create_file(f"{project_name}/core/tool_orchestrator.py", '"""工具編排模組"""\n# TODO: 實作工具編排邏輯')
    create_file(f"{project_name}/core/progress_tracker.py", '"""進度追蹤模組"""\n# TODO: 實作進度追蹤邏輯')
    
    # Integrations 模組檔案
    create_file(f"{project_name}/integrations/__init__.py", '"""外部整合模組"""')
    create_file(f"{project_name}/integrations/groq_client.py", '"""Groq API 客戶端"""\n# TODO: 實作 Groq API 整合')
    create_file(f"{project_name}/integrations/langchain_tools.py", '"""LangChain 工具集"""\n# TODO: 實作 LangChain 整合')
    create_file(f"{project_name}/integrations/crew_ai_integration.py", '"""CREW AI 整合模組"""\n# TODO: 實作 CREW AI 整合')
    
    # Utils 模組檔案
    create_file(f"{project_name}/utils/__init__.py", '"""工具函式模組"""')
    create_file(f"{project_name}/utils/config_manager.py", '"""配置管理工具"""\n# TODO: 實作配置管理')
    create_file(f"{project_name}/utils/logger.py", '"""日誌系統"""\n# TODO: 實作日誌系統')
    create_file(f"{project_name}/utils/validators.py", '"""資料驗證工具"""\n# TODO: 實作資料驗證')
    
    # 文件檔案
    api_doc_content = """# API 參考文件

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
"""
    create_file(f"{project_name}/docs/api_reference.md", api_doc_content)
    
    user_guide_content = """# 使用者指南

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
"""
    create_file(f"{project_name}/docs/user_guide.md", user_guide_content)
    
    dev_notes_content = """# 開發筆記

## 架構說明

### 模組化設計

- **UI 模組**: 負責所有使用者界面組件
- **Core 模組**: 核心業務邏輯處理
- **Integrations 模組**: 外部 API 和服務整合
- **Utils 模組**: 通用工具函式

## 擴展指南

### 新增角色

1. 修改 `DEFAULT_PERSONAS` 清單
2. 或透過資料庫直接新增
3. 重新啟動應用程式載入新角色
"""
    create_file(f"{project_name}/docs/development_notes.md", dev_notes_content)
    
    # 資料檔案
    personas_json_content = """{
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
    }
  ]
}"""
    create_file(f"{project_name}/data/personas/templates/default_personas.json", personas_json_content)
    
    config_json_content = """{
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
  }
}"""
    create_file(f"{project_name}/data/config.json", config_json_content)
    
    print("✅ 檔案建立完成")
    print()
    print("=" * 50)
    print("專案結構建立完成！")
    print("=" * 50)
    print()
    print(f"📁 專案路徑: {os.path.abspath(project_name)}")
    print()
    print("🚀 接下來的步驟:")
    print("1. 複製主要代碼檔案到專案資料夾")
    print("   - app.py")
    print("   - requirements.txt") 
    print("   - start_env.bat")
    print("   - .env")
    print("2. 設定 .env 檔案中的 API 金鑰")
    print("3. 執行 start_env.bat 啟動應用程式")
    print()
    print("=" * 50)
    
    return True

if __name__ == "__main__":
    create_project_structure()
    input("按 Enter 鍵退出...")