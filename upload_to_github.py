#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一鍵上傳到 GitHub
"""

import os
import subprocess
import json
from datetime import datetime

# 專案配置
PROJECT_CONFIG = {
    "name_en": "persona-dev-assistant-dashboard",
    "name_zh": "智能角色助手儀表板",
    "description_en": "An intelligent persona development assistant dashboard with multi-role collaboration and AI-powered requirement analysis",
    "description_zh": "智能角色開發助手儀表板，支援多角色協作和AI驅動的需求分析",
    "version": "1.0.0",
    "author": "Your Name",
    "license": "MIT"
}

def run_command(command, check=True):
    """執行命令並返回結果"""
    try:
        result = subprocess.run(command, shell=True, check=check, 
                              capture_output=True, text=True, encoding='utf-8')
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, "", str(e)

def create_gitignore():
    """建立 .gitignore 檔案"""
    
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so

# Distribution / packaging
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

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.py,cover
.hypothesis/
.pytest_cache/
cover/

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS generated files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Project specific
# Database files
*.db
*.sqlite
*.sqlite3

# Log files
*.log
logs/

# Backup files
backup/
*_backup.py
*_old.py
*.bak

# Temporary files
tmp/
temp/
.tmp

# Streamlit
.streamlit/secrets.toml

# API Keys (extra safety)
*api_key*
*secret*
*token*

# Data files (if sensitive)
data/conversations.csv
data/analytics/

# Test files
test_*.py
*_test.py
"""
    
    with open(".gitignore", "w", encoding="utf-8") as f:
        f.write(gitignore_content)
    
    print("✅ .gitignore 建立完成")

def create_readme():
    """建立 README.md 檔案"""
    
    readme_content = f"""# {PROJECT_CONFIG['name_zh']} / {PROJECT_CONFIG['name_en'].replace('-', ' ').title()}

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)

## 📖 專案簡介 / Project Description

**中文：** {PROJECT_CONFIG['description_zh']}

**English:** {PROJECT_CONFIG['description_en']}

## ✨ 主要功能 / Key Features

### 🎭 核心功能 / Core Features
- **多角色協作 / Multi-Role Collaboration** - 同時選擇多個專業角色進行團隊協作
- **智能對話 / Intelligent Chat** - 基於角色特性的專業對話系統
- **對話管理 / Conversation Management** - 完整的對話歷史記錄與匯出功能

### 🚀 進階功能 / Advanced Features
- **🤖 智能參謀系統 / AI Advisor** - 分析需求並自動推薦最適合的角色組合
- **➕ 自訂角色 / Custom Personas** - 手動建立符合特殊需求的專屬角色
- **📋 角色管理 / Persona Management** - 檢視、編輯、刪除角色的完整管理介面

### 🎯 專業角色 / Professional Roles
包含 20+ 個專業角色，涵蓋：
- **商業類**：市場研究員、商業策略師、產品經理
- **技術類**：系統架構師、前後端開發師、DevOps工程師、QA測試工程師  
- **設計類**：UI/UX設計師、創意總監
- **管理類**：專案管理者、法律顧問
- **內容類**：內容撰寫人、翻譯專家、技術文檔工程師

## 🛠️ 技術棧 / Tech Stack

- **前端 Frontend**: Streamlit
- **後端 Backend**: Python 3.8+
- **資料庫 Database**: SQLite
- **AI模型 AI Models**: Groq API (Llama 3.1, Mixtral)
- **進階功能 Advanced**: LangChain (可選)

## 🚀 快速開始 / Quick Start

### 1. 環境要求 / Requirements
```bash
Python 3.8+
pip
```

### 2. 安裝步驟 / Installation

#### 方法一：一鍵安裝 / One-Click Setup
```bash
# 克隆專案 / Clone repository
git clone https://github.com/your-username/{PROJECT_CONFIG['name_en']}.git
cd {PROJECT_CONFIG['name_en']}

# 一鍵啟動 / One-click start
python setup_project.py  # 建立專案結構
python quick_fix.py      # 修復配置
python launch.py         # 啟動應用程式
```

#### 方法二：手動安裝 / Manual Setup
```bash
# 建立虛擬環境 / Create virtual environment
python -m venv venv

# 啟動虛擬環境 / Activate virtual environment
# Windows:
venv\\Scripts\\activate
# macOS/Linux:
source venv/bin/activate

# 安裝依賴 / Install dependencies
pip install -r requirements.txt

# 設定環境變數 / Set environment variables
cp .env.example .env
# 編輯 .env 檔案，加入你的 GROQ_API_KEY

# 啟動應用程式 / Start application
streamlit run app.py
```

### 3. 設定 API 金鑰 / API Key Setup

在 `.env` 檔案中設定你的 Groq API 金鑰：
```bash
GROQ_API_KEY=your_groq_api_key_here
```

取得免費 API 金鑰：[Groq Console](https://console.groq.com/)

## 📖 使用指南 / Usage Guide

### 基本使用 / Basic Usage
1. **選擇角色** - 從側邊欄選擇一個或多個專業角色
2. **輸入問題** - 在對話框中描述你的需求
3. **獲得建議** - 角色會根據專業背景提供建議

### 進階功能 / Advanced Features

#### 🤖 智能參謀系統
1. 在側邊欄找到「智能參謀系統」
2. 描述你的專案需求
3. 系統會分析並推薦最適合的角色組合
4. 一鍵採用推薦組合開始協作

#### ➕ 自訂角色
1. 點擊「新增自訂角色」
2. 填寫角色名稱、目標、任務範疇、背景描述
3. 設定偏好工具和標籤
4. 建立後立即可在角色列表中使用

## 🎯 推薦使用場景 / Recommended Use Cases

- **🌐 網站開發**: 系統架構師 + 前端開發師 + 後端開發師 + UI/UX設計師
- **📱 APP開發**: 產品經理 + UI/UX設計師 + 前後端開發師 + QA測試工程師
- **💼 商業策劃**: 商業策略師 + 市場研究員 + 產品經理
- **📝 內容創作**: 內容撰寫人 + 創意總監 + 市場研究員
- **🔧 技術諮詢**: 系統架構師 + DevOps工程師 + 安全工程師

## 📁 專案結構 / Project Structure

```
{PROJECT_CONFIG['name_en']}/
├── 📄 app.py                    # 主應用程式
├── 📄 requirements.txt          # Python 依賴
├── 📄 .env.example             # 環境變數模板
├── 📄 launch.py                # 啟動腳本
├── 📂 advanced_persona_features.py  # 進階功能核心
├── 📂 data/                    # 資料目錄
│   └── 📄 persona_dev.db       # SQLite 資料庫
├── 📂 ui/                      # UI 組件
├── 📂 core/                    # 核心邏輯
├── 📂 integrations/            # 外部整合
├── 📂 utils/                   # 工具函式
├── 📂 docs/                    # 文件
└── 📂 logs/                    # 日誌
```

## 🔧 開發指南 / Development Guide

### 新增角色 / Adding New Personas
```python
# 在 app.py 的 DEFAULT_PERSONAS 中加入
{{
    "name": "新角色名稱",
    "goal": "角色目標",
    "task_scope": "任務範疇", 
    "backstory": "背景描述",
    "tools_preference": ["工具1", "工具2"]
}}
```

### 自訂功能 / Custom Features
- 修改 `advanced_persona_features.py` 來擴展智能參謀功能
- 在 `app.py` 中加入新的 UI 組件
- 使用 SQLite 資料庫儲存自訂資料

## 🤝 貢獻指南 / Contributing

歡迎貢獻！請遵循以下步驟：

1. Fork 這個專案
2. 建立功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交變更 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 開啟 Pull Request

## 📝 更新日誌 / Changelog

### v1.0.0 ({datetime.now().strftime('%Y-%m-%d')})
- ✅ 初始版本發布
- ✅ 多角色協作系統
- ✅ 智能參謀功能
- ✅ 自訂角色管理
- ✅ 完整的 UI 介面

## 📄 授權 / License

本專案採用 MIT 授權 - 詳見 [LICENSE](LICENSE) 檔案

## 🙋‍♂️ 支援 / Support

如果你有任何問題或建議：

- 📧 Email: your.email@example.com
- 💬 Issues: [GitHub Issues](https://github.com/your-username/{PROJECT_CONFIG['name_en']}/issues)
- 📖 Wiki: [Project Wiki](https://github.com/your-username/{PROJECT_CONFIG['name_en']}/wiki)

## 🌟 致謝 / Acknowledgments

- [Streamlit](https://streamlit.io/) - 優秀的 Python Web 框架
- [Groq](https://groq.com/) - 高效能的 AI 推理平台
- [LangChain](https://langchain.com/) - 強大的 LLM 應用框架

---

⭐ 如果這個專案對你有幫助，請給個星星！ / If this project helps you, please give it a star!
"""
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print("✅ README.md 建立完成")

def create_license():
    """建立 LICENSE 檔案"""
    
    license_content = f"""MIT License

Copyright (c) {datetime.now().year} {PROJECT_CONFIG['author']}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
    
    with open("LICENSE", "w", encoding="utf-8") as f:
        f.write(license_content)
    
    print("✅ LICENSE 建立完成")

def create_env_example():
    """建立 .env.example 檔案"""
    
    env_example_content = """# Groq API 設定
GROQ_API_KEY=your_groq_api_key_here

# 應用程式設定
APP_DEBUG=False
APP_PORT=8501

# 資料庫設定
DB_PATH=data/persona_dev.db

# LangChain 設定 (選用)
LANGCHAIN_TRACING_V2=false
LANGCHAIN_API_KEY=your_langchain_api_key_here

# 其他 API 金鑰 (選用)
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
"""
    
    with open(".env.example", "w", encoding="utf-8") as f:
        f.write(env_example_content)
    
    print("✅ .env.example 建立完成")

def create_package_json():
    """建立 package.json (用於 npm 管理)"""
    
    package_content = {
        "name": PROJECT_CONFIG['name_en'],
        "version": PROJECT_CONFIG['version'],
        "description": PROJECT_CONFIG['description_en'],
        "main": "app.py",
        "scripts": {
            "start": "streamlit run app.py",
            "setup": "python setup_project.py",
            "fix": "python quick_fix.py",
            "test": "python test_quick.py"
        },
        "keywords": [
            "ai",
            "chatbot", 
            "persona",
            "streamlit",
            "groq",
            "assistant",
            "collaboration"
        ],
        "author": PROJECT_CONFIG['author'],
        "license": PROJECT_CONFIG['license'],
        "repository": {
            "type": "git",
            "url": f"git+https://github.com/your-username/{PROJECT_CONFIG['name_en']}.git"
        },
        "bugs": {
            "url": f"https://github.com/your-username/{PROJECT_CONFIG['name_en']}/issues"
        },
        "homepage": f"https://github.com/your-username/{PROJECT_CONFIG['name_en']}#readme"
    }
    
    with open("package.json", "w", encoding="utf-8") as f:
        json.dump(package_content, f, indent=2, ensure_ascii=False)
    
    print("✅ package.json 建立完成")

def init_git_repo():
    """初始化 Git 倉庫"""
    
    print("🔧 初始化 Git 倉庫...")
    
    # 檢查是否已經是 Git 倉庫
    if os.path.exists(".git"):
        print("⚠️  Git 倉庫已存在")
        return True
    
    # 初始化 Git
    success, stdout, stderr = run_command("git init")
    if not success:
        print(f"❌ Git 初始化失敗: {stderr}")
        return False
    
    print("✅ Git 倉庫初始化完成")
    return True

def setup_git_config():
    """設定 Git 配置"""
    
    print("🔧 設定 Git 配置...")
    
    # 檢查 Git 用戶配置
    success, stdout, stderr = run_command("git config user.name", check=False)
    if not success or not stdout.strip():
        name = input("請輸入你的 Git 用戶名: ").strip()
        if name:
            run_command(f'git config user.name "{name}"')
    
    success, stdout, stderr = run_command("git config user.email", check=False)
    if not success or not stdout.strip():
        email = input("請輸入你的 Git 郵箱: ").strip()
        if email:
            run_command(f'git config user.email "{email}"')
    
    print("✅ Git 配置完成")

def commit_initial_files():
    """提交初始檔案"""
    
    print("📝 提交初始檔案...")
    
    # 添加所有檔案
    success, stdout, stderr = run_command("git add .")
    if not success:
        print(f"❌ 添加檔案失敗: {stderr}")
        return False
    
    # 提交
    commit_message = f"🎉 Initial commit: {PROJECT_CONFIG['name_zh']}"
    success, stdout, stderr = run_command(f'git commit -m "{commit_message}"')
    if not success:
        print(f"❌ 提交失敗: {stderr}")
        return False
    
    print("✅ 初始提交完成")
    return True

def create_github_repo():
    """建立 GitHub 倉庫 (需要 GitHub CLI)"""
    
    print("🌐 建立 GitHub 倉庫...")
    
    # 檢查是否安裝了 GitHub CLI
    success, stdout, stderr = run_command("gh --version", check=False)
    if not success:
        print("⚠️  GitHub CLI 未安裝，請手動在 GitHub 上建立倉庫")
        print(f"📝 建議的倉庫名稱: {PROJECT_CONFIG['name_en']}")
        print(f"📝 建議的描述: {PROJECT_CONFIG['description_en']}")
        return False
    
    # 建立倉庫
    repo_name = PROJECT_CONFIG['name_en']
    description = PROJECT_CONFIG['description_en']
    
    cmd = f'gh repo create {repo_name} --public --description "{description}" --source=.'
    success, stdout, stderr = run_command(cmd)
    
    if success:
        print("✅ GitHub 倉庫建立成功")
        print(f"🔗 倉庫連結: https://github.com/$(gh api user --jq .login)/{repo_name}")
        return True
    else:
        print(f"❌ GitHub 倉庫建立失敗: {stderr}")
        return False

def push_to_github():
    """推送到 GitHub"""
    
    print("⬆️  推送到 GitHub...")
    
    # 推送到遠端
    success, stdout, stderr = run_command("git push -u origin main")
    if not success:
        # 嘗試 master 分支
        success, stdout, stderr = run_command("git push -u origin master")
    
    if success:
        print("✅ 推送到 GitHub 成功")
        return True
    else:
        print(f"❌ 推送失敗: {stderr}")
        return False

def main():
    """主程式"""
    
    print("=" * 60)
    print(f"   🚀 一鍵上傳到 GitHub")
    print(f"   專案: {PROJECT_CONFIG['name_zh']}")
    print("=" * 60)
    print()
    
    # 確認專案資訊
    print("📋 專案資訊:")
    print(f"   英文名稱: {PROJECT_CONFIG['name_en']}")
    print(f"   中文名稱: {PROJECT_CONFIG['name_zh']}")
    print(f"   版本: {PROJECT_CONFIG['version']}")
    print(f"   描述: {PROJECT_CONFIG['description_zh']}")
    print()
    
    choice = input("是否要繼續建立並上傳到 GitHub? (y/N): ").strip().lower()
    if choice != 'y':
        print("操作已取消")
        return
    
    try:
        # 1. 建立必要檔案
        print("\\n1️⃣ 建立專案檔案...")
        create_gitignore()
        create_readme()
        create_license()
        create_env_example()
        create_package_json()
        
        # 2. 初始化 Git
        print("\\n2️⃣ 設定 Git...")
        if not init_git_repo():
            return
        setup_git_config()
        
        # 3. 提交檔案
        print("\\n3️⃣ 提交檔案...")
        if not commit_initial_files():
            return
        
        # 4. 建立 GitHub 倉庫
        print("\\n4️⃣ 建立 GitHub 倉庫...")
        github_success = create_github_repo()
        
        # 5. 推送到 GitHub
        if github_success:
            print("\\n5️⃣ 推送到 GitHub...")
            push_to_github()
        else:
            print("\\n⚠️  請手動建立 GitHub 倉庫後執行:")
            print(f"git remote add origin https://github.com/your-username/{PROJECT_CONFIG['name_en']}.git")
            print("git branch -M main")
            print("git push -u origin main")
        
        print("\\n" + "=" * 60)
        print("🎉 專案準備完成！")
        print("=" * 60)
        print()
        print("📁 建立的檔案:")
        print("  ✅ .gitignore")
        print("  ✅ README.md")
        print("  ✅ LICENSE")
        print("  ✅ .env.example") 
        print("  ✅ package.json")
        print()
        print("🔗 接下來的步驟:")
        if github_success:
            print("  ✅ GitHub 倉庫已建立並推送")
        else:
            print("  📝 手動建立 GitHub 倉庫")
            print("  📝 設定遠端倉庫連結")
            print("  📝 推送程式碼")
        print("  📝 編輯 README.md 中的個人資訊")
        print("  📝 設定 .env 檔案")
        
    except Exception as e:
        print(f"❌ 執行過程發生錯誤: {e}")
    
    input("\\n按 Enter 鍵退出...")

if __name__ == "__main__":
    main()