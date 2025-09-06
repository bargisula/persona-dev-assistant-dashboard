# 智能角色助手儀表板 / Persona Dev Assistant Dashboard

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)

## 📖 專案簡介 / Project Description

**中文：** 智能角色開發助手儀表板，支援多角色協作和AI驅動的需求分析

**English:** An intelligent persona development assistant dashboard with multi-role collaboration and AI-powered requirement analysis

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
git clone https://github.com/your-username/persona-dev-assistant-dashboard.git
cd persona-dev-assistant-dashboard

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
venv\Scripts\activate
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
persona-dev-assistant-dashboard/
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
{
    "name": "新角色名稱",
    "goal": "角色目標",
    "task_scope": "任務範疇", 
    "backstory": "背景描述",
    "tools_preference": ["工具1", "工具2"]
}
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

### v1.0.0 (2025-09-06)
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
- 💬 Issues: [GitHub Issues](https://github.com/your-username/persona-dev-assistant-dashboard/issues)
- 📖 Wiki: [Project Wiki](https://github.com/your-username/persona-dev-assistant-dashboard/wiki)

## 🌟 致謝 / Acknowledgments

- [Streamlit](https://streamlit.io/) - 優秀的 Python Web 框架
- [Groq](https://groq.com/) - 高效能的 AI 推理平台
- [LangChain](https://langchain.com/) - 強大的 LLM 應用框架

---

⭐ 如果這個專案對你有幫助，請給個星星！ / If this project helps you, please give it a star!
