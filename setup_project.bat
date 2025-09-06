@echo off
chcp 65001 >nul
echo ========================================
echo   Persona Dev Assistant Dashboard
echo         專案結構生成器
echo ========================================
echo.

REM 設定專案名稱
set PROJECT_NAME=persona_dev_dashboard

REM 檢查是否已存在專案資料夾
if exist "%PROJECT_NAME%" (
    echo 警告: 專案資料夾 "%PROJECT_NAME%" 已存在
    set /p choice="是否要覆蓋現有專案? (y/N): "
    if /i not "%choice%"=="y" (
        echo 取消建立專案
        pause
        exit /b 0
    )
    echo 刪除現有專案資料夾...
    rmdir /s /q "%PROJECT_NAME%"
)

echo 建立專案資料夾結構...

REM 建立主資料夾
mkdir "%PROJECT_NAME%"
cd "%PROJECT_NAME%"

REM 建立子資料夾
mkdir ui
mkdir core
mkdir integrations
mkdir data
mkdir data\database
mkdir data\personas
mkdir data\personas\templates
mkdir data\personas\custom
mkdir data\projects
mkdir utils
mkdir docs
mkdir logs
mkdir backup

echo ✅ 資料夾結構建立完成

echo.
echo 建立檔案...

REM 建立主要檔案
echo # Persona Dev Assistant Dashboard > README.md
echo. >> README.md
echo 這是一個智能角色助手儀表板，支援多角色對話和任務管理。 >> README.md
echo. >> README.md
echo ## 快速開始 >> README.md
echo 1. 執行 setup_project.bat 建立專案結構 >> README.md
echo 2. 設定 .env 檔案中的 API 金鑰 >> README.md
echo 3. 執行 start_env.bat 啟動應用程式 >> README.md

REM 建立 .gitignore
echo # Python > .gitignore
echo __pycache__/ >> .gitignore
echo *.py[cod] >> .gitignore
echo *$py.class >> .gitignore
echo *.so >> .gitignore
echo .Python >> .gitignore
echo build/ >> .gitignore
echo develop-eggs/ >> .gitignore
echo dist/ >> .gitignore
echo downloads/ >> .gitignore
echo eggs/ >> .gitignore
echo .eggs/ >> .gitignore
echo lib/ >> .gitignore
echo lib64/ >> .gitignore
echo parts/ >> .gitignore
echo sdist/ >> .gitignore
echo var/ >> .gitignore
echo wheels/ >> .gitignore
echo share/python-wheels/ >> .gitignore
echo *.egg-info/ >> .gitignore
echo .installed.cfg >> .gitignore
echo *.egg >> .gitignore
echo MANIFEST >> .gitignore
echo. >> .gitignore
echo # PyInstaller >> .gitignore
echo *.manifest >> .gitignore
echo *.spec >> .gitignore
echo. >> .gitignore
echo # Environments >> .gitignore
echo .env >> .gitignore
echo .venv >> .gitignore
echo env/ >> .gitignore
echo venv/ >> .gitignore
echo ENV/ >> .gitignore
echo env.bak/ >> .gitignore
echo venv.bak/ >> .gitignore
echo. >> .gitignore
echo # Database >> .gitignore
echo *.db >> .gitignore
echo *.sqlite >> .gitignore
echo *.sqlite3 >> .gitignore
echo. >> .gitignore
echo # Logs >> .gitignore
echo *.log >> .gitignore
echo logs/ >> .gitignore
echo. >> .gitignore
echo # Backup >> .gitignore
echo backup/ >> .gitignore
echo *.bak >> .gitignore
echo. >> .gitignore
echo # IDE >> .gitignore
echo .vscode/ >> .gitignore
echo .idea/ >> .gitignore
echo *.swp >> .gitignore
echo *.swo >> .gitignore
echo. >> .gitignore
echo # OS >> .gitignore
echo .DS_Store >> .gitignore
echo Thumbs.db >> .gitignore

REM 建立 UI 模組檔案
echo # UI Components > ui\__init__.py
echo """UI 組件模組""" >> ui\__init__.py

echo # 角色選擇器 > ui\persona_selector.py
echo """角色選擇器組件""" >> ui\persona_selector.py
echo import streamlit as st >> ui\persona_selector.py

echo # 工具配置面板 > ui\tool_configurator.py
echo """工具配置面板組件""" >> ui\tool_configurator.py
echo import streamlit as st >> ui\tool_configurator.py

echo # 對話界面 > ui\chat_interface.py
echo """對話界面組件""" >> ui\chat_interface.py
echo import streamlit as st >> ui\chat_interface.py

echo # 儀表板視圖 > ui\dashboard_views.py
echo """儀表板視圖組件""" >> ui\dashboard_views.py
echo import streamlit as st >> ui\dashboard_views.py

REM 建立核心模組檔案
echo # Core Business Logic > core\__init__.py
echo """核心業務邏輯模組""" >> core\__init__.py

echo # 角色管理 > core\persona_manager.py
echo """角色管理模組""" >> core\persona_manager.py
echo import json >> core\persona_manager.py
echo from typing import Dict, List >> core\persona_manager.py

echo # 對話處理 > core\conversation_handler.py
echo """對話處理模組""" >> core\conversation_handler.py
echo from typing import List, Dict >> core\conversation_handler.py

echo # 工具編排 > core\tool_orchestrator.py
echo """工具編排模組""" >> core\tool_orchestrator.py
echo from typing import Any, Dict >> core\tool_orchestrator.py

echo # 進度追蹤 > core\progress_tracker.py
echo """進度追蹤模組""" >> core\progress_tracker.py
echo import sqlite3 >> core\progress_tracker.py
echo from datetime import datetime >> core\progress_tracker.py

REM 建立整合模組檔案
echo # External Integrations > integrations\__init__.py
echo """外部整合模組""" >> integrations\__init__.py

echo # Groq API 客戶端 > integrations\groq_client.py
echo """Groq API 客戶端""" >> integrations\groq_client.py
echo import os >> integrations\groq_client.py
echo from groq import Groq >> integrations\groq_client.py

echo # LangChain 工具集 > integrations\langchain_tools.py
echo """LangChain 工具集""" >> integrations\langchain_tools.py
echo from langchain.tools import BaseTool >> integrations\langchain_tools.py

echo # CREW AI 整合 > integrations\crew_ai_integration.py
echo """CREW AI 整合模組""" >> integrations\crew_ai_integration.py
echo from typing import List, Dict >> integrations\crew_ai_integration.py

REM 建立工具模組檔案
echo # Utilities > utils\__init__.py
echo """工具函式模組""" >> utils\__init__.py

echo # 配置管理 > utils\config_manager.py
echo """配置管理工具""" >> utils\config_manager.py
echo import os >> utils\config_manager.py
echo import json >> utils\config_manager.py
echo from dotenv import load_dotenv >> utils\config_manager.py

echo # 日誌系統 > utils\logger.py
echo """日誌系統""" >> utils\logger.py
echo import logging >> utils\logger.py
echo import os >> utils\logger.py
echo from datetime import datetime >> utils\logger.py

echo # 資料驗證 > utils\validators.py
echo """資料驗證工具""" >> utils\validators.py
echo import re >> utils\validators.py
echo from typing import Any, Dict, List >> utils\validators.py

REM 建立文件檔案
echo # API Reference > docs\api_reference.md
echo ## API 參考文件 >> docs\api_reference.md
echo. >> docs\api_reference.md
echo ### Groq API >> docs\api_reference.md
echo - 模型列表 >> docs\api_reference.md
echo - 參數設定 >> docs\api_reference.md

echo # User Guide > docs\user_guide.md
echo ## 使用者指南 >> docs\user_guide.md
echo. >> docs\user_guide.md
echo ### 快速開始 >> docs\user_guide.md
echo 1. 設定環境 >> docs\user_guide.md
echo 2. 選擇角色 >> docs\user_guide.md
echo 3. 開始對話 >> docs\user_guide.md

echo # Development Notes > docs\development_notes.md
echo ## 開發筆記 >> docs\development_notes.md
echo. >> docs\development_notes.md
echo ### 架構說明 >> docs\development_notes.md
echo - 模組化設計 >> docs\development_notes.md
echo - 資料庫結構 >> docs\development_notes.md

REM 建立角色模板檔案
echo { > data\personas\templates\default_personas.json
echo   "personas": [ >> data\personas\templates\default_personas.json
echo     { >> data\personas\templates\default_personas.json
echo       "name": "模板角色", >> data\personas\templates\default_personas.json
echo       "goal": "角色目標", >> data\personas\templates\default_personas.json
echo       "task_scope": "任務範疇", >> data\personas\templates\default_personas.json
echo       "backstory": "背景故事", >> data\personas\templates\default_personas.json
echo       "tools_preference": [] >> data\personas\templates\default_personas.json
echo     } >> data\personas\templates\default_personas.json
echo   ] >> data\personas\templates\default_personas.json
echo } >> data\personas\templates\default_personas.json

REM 建立配置檔案
echo { > data\config.json
echo   "app": { >> data\config.json
echo     "name": "Persona Dev Assistant Dashboard", >> data\config.json
echo     "version": "1.0.0", >> data\config.json
echo     "debug": false >> data\config.json
echo   }, >> data\config.json
echo   "database": { >> data\config.json
echo     "path": "data/database/persona_dev.db" >> data\config.json
echo   }, >> data\config.json
echo   "models": { >> data\config.json
echo     "default_model": "mixtral-8x7b-32768", >> data\config.json
echo     "temperature": 0.7 >> data\config.json
echo   } >> data\config.json
echo } >> data\config.json

echo ✅ 檔案建立完成

echo.
echo ========================================
echo 專案結構建立完成！
echo ========================================
echo.
echo 📁 專案路徑：%CD%
echo.
echo 📋 建立的檔案和資料夾：
echo.
echo 📂 %PROJECT_NAME%/
echo ├── 📄 README.md
echo ├── 📄 .gitignore
echo ├── 📄 app.py (請從提供的代碼複製)
echo ├── 📄 requirements.txt (請從提供的代碼複製)
echo ├── 📄 start_env.bat (請從提供的代碼複製)
echo ├── 📄 .env (請從提供的模板複製並設定)
echo ├── 📂 ui/
echo │   ├── 📄 __init__.py
echo │   ├── 📄 persona_selector.py
echo │   ├── 📄 tool_configurator.py
echo │   ├── 📄 chat_interface.py
echo │   └── 📄 dashboard_views.py
echo ├── 📂 core/
echo │   ├── 📄 __init__.py
echo │   ├── 📄 persona_manager.py
echo │   ├── 📄 conversation_handler.py
echo │   ├── 📄 tool_orchestrator.py
echo │   └── 📄 progress_tracker.py
echo ├── 📂 integrations/
echo │   ├── 📄 __init__.py
echo │   ├── 📄 groq_client.py
echo │   ├── 📄 langchain_tools.py
echo │   └── 📄 crew_ai_integration.py
echo ├── 📂 utils/
echo │   ├── 📄 __init__.py
echo │   ├── 📄 config_manager.py
echo │   ├── 📄 logger.py
echo │   └── 📄 validators.py
echo ├── 📂 data/
echo │   ├── 📄 config.json
echo │   ├── 📂 database/
echo │   ├── 📂 personas/
echo │   │   ├── 📂 templates/
echo │   │   │   └── 📄 default_personas.json
echo │   │   └── 📂 custom/
echo │   └── 📂 projects/
echo ├── 📂 docs/
echo │   ├── 📄 api_reference.md
echo │   ├── 📄 user_guide.md
echo │   └── 📄 development_notes.md
echo ├── 📂 logs/
echo └── 📂 backup/
echo.
echo 🚀 接下來的步驟：
echo 1. 複製主要代碼檔案到專案資料夾
echo 2. 設定 .env 檔案中的 API 金鑰
echo 3. 執行 start_env.bat 啟動應用程式
echo.
echo ========================================

REM 返回上層目錄
cd ..

echo 專案資料夾 "%PROJECT_NAME%" 已在當前目錄建立完成
echo.
pause