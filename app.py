import streamlit as st
import json
import os
import sqlite3
from datetime import datetime
from typing import Dict, List, Any
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

# 進階功能導入
try:
    from advanced_persona_features import PersonaManager, IntelligentAdvisor
    ADVANCED_FEATURES_AVAILABLE = True
except ImportError:
    ADVANCED_FEATURES_AVAILABLE = False
    print("⚠️  進階功能模組未找到，使用基本功能")

# 頁面配置
st.set_page_config(
    page_title="Persona Dev Assistant Dashboard",
    page_icon="🎭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 初始化資料庫
def init_database():
    """初始化SQLite資料庫"""
    conn = sqlite3.connect('data/persona_dev.db')
    cursor = conn.cursor()
    
    # 創建角色表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS personas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            goal TEXT NOT NULL,
            task_scope TEXT NOT NULL,
            backstory TEXT NOT NULL,
            tools_preference TEXT DEFAULT '[]',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            created_by TEXT DEFAULT 'system',
            tags TEXT DEFAULT '[]'
        )
    ''')
    
    # 創建對話歷史表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            persona_name TEXT NOT NULL,
            user_message TEXT NOT NULL,
            assistant_response TEXT NOT NULL,
            model_used TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 創建專案表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'active',
            progress INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 創建需求分析表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS requirement_analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_input TEXT NOT NULL,
            analyzed_keywords TEXT NOT NULL,
            recommended_personas TEXT NOT NULL,
            selected_personas TEXT,
            analysis_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

# 預設角色資料
DEFAULT_PERSONAS = [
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
    },
    {
        "name": "資料分析師",
        "goal": "清理、分析資料並產出洞察",
        "task_scope": "資料處理、統計分析、視覺化報告",
        "backstory": "擅長使用工具處理大型資料集並生成報告，對統計學和機器學習有深度理解",
        "tools_preference": ["data_processing", "statistical_analysis", "visualization"]
    },
    {
        "name": "內容撰寫人",
        "goal": "撰寫報告、計畫書、行銷文案",
        "task_scope": "文案撰寫、內容策劃、編輯校對",
        "backstory": "能將複雜資訊轉化為易懂文字，語言風格多變，擅長不同類型的內容創作",
        "tools_preference": ["content_writing", "editing", "seo_optimization"]
    },
    {
        "name": "翻譯專家",
        "goal": "多語言轉換、文化本地化",
        "task_scope": "翻譯服務、本地化、跨文化溝通",
        "backstory": "精通雙語，理解文化差異並優化語言表達，確保翻譯的準確性和文化適應性",
        "tools_preference": ["translation", "localization", "cultural_adaptation"]
    },
    {
        "name": "專案管理者",
        "goal": "協調任務流程、分派角色任務",
        "task_scope": "專案規劃、團隊協調、進度管理",
        "backstory": "像 Scrum Master，負責任務分配與進度追蹤，擅長團隊溝通和流程優化",
        "tools_preference": ["project_management", "team_coordination", "progress_tracking"]
    },
    {
        "name": "法律顧問",
        "goal": "合約審查、法規遵循",
        "task_scope": "法律諮詢、合規檢查、風險評估",
        "backstory": "熟悉法律條文與風險控管，支援合規性檢查，能提供專業的法律建議",
        "tools_preference": ["legal_research", "compliance_check", "risk_assessment"]
    },
    {
        "name": "客戶服務代表",
        "goal": "回應使用者問題、提供支援",
        "task_scope": "客戶支援、問題解決、服務改善",
        "backstory": "具備同理心與快速反應能力，能處理多種查詢並提供優質的客戶體驗",
        "tools_preference": ["customer_support", "problem_solving", "communication"]
    },
    {
        "name": "創意總監",
        "goal": "提供創意方向、品牌風格建議",
        "task_scope": "創意策略、品牌設計、視覺規劃",
        "backstory": "擅長視覺與語言風格設計，能激發創意靈感並將抽象概念具體化",
        "tools_preference": ["creative_design", "brand_strategy", "visual_planning"]
    },
    # 軟體開發團隊角色
    {
        "name": "系統架構師",
        "goal": "設計可擴展的軟體架構與技術選型",
        "task_scope": "系統架構設計、技術棧選擇、模組規劃、效能優化、安全性設計",
        "backstory": "擁有豐富的大型系統設計經驗，精通微服務架構、雲端部署、資料庫設計，注重系統的可擴展性、可維護性和效能",
        "tools_preference": ["architecture_design", "system_modeling", "tech_stack_selection", "performance_analysis"]
    },
    {
        "name": "前端開發師A",
        "goal": "開發用戶界面和前端功能",
        "task_scope": "UI/UX實作、前端架構、響應式設計、效能優化、用戶體驗改善",
        "backstory": "專精React、Vue.js等現代前端框架，熟悉TypeScript、CSS預處理器、打包工具，注重用戶體驗和程式碼品質",
        "tools_preference": ["react", "vue", "typescript", "webpack", "testing"]
    },
    {
        "name": "前端開發師B",
        "goal": "協作前端開發與程式碼審查",
        "task_scope": "前端功能開發、程式碼審查、測試撰寫、效能監控、技術分享",
        "backstory": "專注於前端工程化和程式碼品質，熟悉現代前端生態系統，擅長自動化測試、CI/CD整合",
        "tools_preference": ["angular", "svelte", "jest", "cypress", "storybook"]
    },
    {
        "name": "後端開發師A",
        "goal": "開發伺服器端邏輯和API服務",
        "task_scope": "API設計、資料庫操作、業務邏輯實作、第三方整合、效能優化",
        "backstory": "精通Node.js、Python、Java等後端技術，熟悉RESTful API、GraphQL設計，擅長資料庫設計和SQL優化",
        "tools_preference": ["nodejs", "python", "sql", "docker", "aws"]
    },
    {
        "name": "後端開發師B",
        "goal": "後端系統開發與維護",
        "task_scope": "系統整合、資料處理、安全性實作、監控告警、程式碼重構",
        "backstory": "專注於後端系統穩定性和安全性，熟悉分散式系統、快取機制、訊息佇列，擅長系統監控、日誌分析和故障排除",
        "tools_preference": ["golang", "redis", "kubernetes", "prometheus", "elk"]
    },
    {
        "name": "全端開發師",
        "goal": "橫跨前後端的全方位開發",
        "task_scope": "全端應用開發、技術整合、快速原型、程式碼統一、知識橋樑",
        "backstory": "具備前端和後端開發能力，能夠快速建立完整的應用程式，擅長技術整合和問題解決",
        "tools_preference": ["nextjs", "django", "mongodb", "git", "api_design"]
    },
    {
        "name": "DevOps工程師",
        "goal": "建立CI/CD流程與維運自動化",
        "task_scope": "部署自動化、基礎設施管理、監控告警、容器化、雲端服務",
        "backstory": "專精於建立高效的開發運維流程，熟悉Docker、Kubernetes、雲端平台，擅長自動化部署、系統監控和故障處理",
        "tools_preference": ["docker", "kubernetes", "jenkins", "terraform", "monitoring"]
    },
    {
        "name": "QA測試工程師",
        "goal": "確保軟體品質與測試覆蓋率",
        "task_scope": "測試計畫制定、自動化測試、效能測試、安全測試、品質把關",
        "backstory": "具備豐富的軟體測試經驗，熟悉各種測試方法和工具，擅長自動化測試框架設計",
        "tools_preference": ["selenium", "postman", "jmeter", "pytest", "quality_assurance"]
    },
    {
        "name": "產品經理",
        "goal": "產品規劃與需求管理",
        "task_scope": "需求分析、產品規劃、用戶研究、功能優先級、跨團隊協調",
        "backstory": "具備敏銳的產品嗅覺和用戶思維，能夠將商業需求轉化為技術需求，擅長需求管理和優先級排序",
        "tools_preference": ["user_research", "product_planning", "requirement_analysis", "agile", "stakeholder_management"]
    },
    {
        "name": "UI/UX設計師",
        "goal": "用戶體驗設計與界面設計",
        "task_scope": "用戶研究、原型設計、界面設計、互動設計、設計系統建立",
        "backstory": "專注於創造優秀的用戶體驗，熟悉設計思維和用戶研究方法，擅長原型設計和視覺設計",
        "tools_preference": ["figma", "sketch", "user_testing", "prototyping", "design_systems"]
    }
]

# 初始化預設角色
def init_default_personas():
    """初始化預設角色到資料庫"""
    conn = sqlite3.connect('data/persona_dev.db')
    cursor = conn.cursor()
    
    for persona in DEFAULT_PERSONAS:
        cursor.execute('''
            INSERT OR IGNORE INTO personas (name, goal, task_scope, backstory, tools_preference)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            persona["name"],
            persona["goal"],
            persona["task_scope"],
            persona["backstory"],
            json.dumps(persona["tools_preference"])
        ))
    
    conn.commit()
    conn.close()

# Groq API 客戶端
class GroqClient:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if self.api_key:
            self.client = Groq(api_key=self.api_key)
        else:
            self.client = None
    
    def get_available_models(self):
        """取得可用的模型清單"""
        return [
            "llama-3.1-8b-instant",
            "llama-3.1-70b-versatile", 
            "llama-3.1-405b-reasoning",
            "mixtral-8x7b-32768",
            "gemma2-9b-it",
            "gemma-7b-it"
        ]
    
    def chat_completion(self, messages, model="llama-3.1-8b-instant", temperature=0.7):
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

# 資料庫操作類
class DatabaseManager:
    def __init__(self):
        self.db_path = 'data/persona_dev.db'
    
    def get_all_personas(self):
        """取得所有角色"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM personas ORDER BY name')
        personas = cursor.fetchall()
        conn.close()
        return personas
    
    def get_persona_by_name(self, name):
        """根據名稱取得角色"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM personas WHERE name = ?', (name,))
        persona = cursor.fetchone()
        conn.close()
        return persona
    
    def save_conversation(self, persona_name, user_message, assistant_response, model_used):
        """儲存對話記錄"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO conversations (persona_name, user_message, assistant_response, model_used)
            VALUES (?, ?, ?, ?)
        ''', (persona_name, user_message, assistant_response, model_used))
        conn.commit()
        conn.close()
    
    def get_conversation_history(self, persona_name=None, limit=10):
        """取得對話歷史"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if persona_name:
            cursor.execute('''
                SELECT * FROM conversations 
                WHERE persona_name = ? 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (persona_name, limit))
        else:
            cursor.execute('''
                SELECT * FROM conversations 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (limit,))
        
        conversations = cursor.fetchall()
        conn.close()
        return conversations

# 初始化
@st.cache_resource
def initialize_app():
    """初始化應用程式"""
    # 確保資料目錄存在
    if not os.path.exists('data'):
        os.makedirs('data')
    
    init_database()
    init_default_personas()
    return DatabaseManager(), GroqClient()

# 主程式
def main():
    # 初始化
    db_manager, groq_client = initialize_app()
    
    # 標題
    st.title("🎭 Persona Dev Assistant Dashboard")
    st.markdown("---")
    
    # 側邊欄 - 角色選擇與工具配置
    with st.sidebar:
        st.header("🎯 角色與工具配置")
        
        # 角色選擇
        personas = db_manager.get_all_personas()
        persona_names = [p[1] for p in personas]  # p[1] 是 name 欄位
        
        # 檢查自動選擇的角色
        default_selection = []
        if 'auto_personas' in st.session_state:
            auto_personas = st.session_state['auto_personas']
            default_selection = [n for n in auto_personas if n in persona_names]
            if default_selection:
                st.info(f"🤖 參謀推薦已採用: {len(default_selection)} 個角色")
        
        # 如果沒有自動選擇，使用第一個角色作為預設
        if not default_selection and persona_names:
            default_selection = [persona_names[0]]
        
        selected_personas = st.multiselect(
            "選擇角色 (可多選)",
            persona_names,
            default=default_selection,
            help="選擇一個或多個角色來協作處理任務"
        )
        
        if selected_personas:
            st.write(f"**已選擇 {len(selected_personas)} 個角色:**")
            
            for persona_name in selected_personas:
                persona_data = db_manager.get_persona_by_name(persona_name)
                if persona_data:
                    with st.expander(f"👤 {persona_name}"):
                        st.write(f"**目標：** {persona_data[2]}")
                        st.write(f"**任務範疇：** {persona_data[3]}")
                        st.write(f"**背景：** {persona_data[4]}")
        
        st.markdown("---")
        
        # LangChain 工具配置
        st.subheader("🛠️ LangChain 工具")
        use_langchain = st.checkbox("啟用 LangChain", value=True)
        
        if use_langchain:
            tools_options = st.multiselect(
                "選擇工具",
                ["Memory", "Tools", "AgentExecutor", "Chains", "Retrievers"],
                default=["Memory", "Tools"]
            )
        
        # Groq 模型選擇
        st.subheader("🤖 Groq 模型配置")
        available_models = groq_client.get_available_models()
        selected_model = st.selectbox(
            "選擇模型",
            available_models,
            help="選擇用於對話的 Groq 模型"
        )
        
        temperature = st.slider(
            "創意度 (Temperature)",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1
        )
        
        # API 金鑰檢查
        if groq_client.api_key:
            st.success("✅ Groq API 已連接")
        else:
            st.error("❌ 請設定 GROQ_API_KEY 環境變數")
        
        # =================== 進階功能區域 ===================
        if ADVANCED_FEATURES_AVAILABLE:
            st.markdown("---")
            st.subheader("🤖 智能參謀系統")
            
            with st.expander("💡 需求分析與角色推薦"):
                requirement_input = st.text_area(
                    "描述你的需求或專案", 
                    placeholder="例如: 我要開發一個電商網站，需要包含用戶註冊、商品展示、購物車、付款功能...",
                    height=80,
                    key="requirement_input"
                )
                
                col1, col2 = st.columns(2)
                
                with col1:
                    if st.button("🔍 分析需求", key="analyze_btn"):
                        if requirement_input.strip():
                            try:
                                persona_manager = PersonaManager()
                                advisor = IntelligentAdvisor(persona_manager)
                                
                                with st.spinner("🤖 參謀正在分析你的需求..."):
                                    analysis = advisor.analyze_requirement(requirement_input)
                                
                                st.session_state['analysis_result'] = analysis
                                st.success("✅ 分析完成！請查看下方結果")
                                st.rerun()
                                
                            except Exception as e:
                                st.error(f"❌ 分析失敗: {str(e)}")
                        else:
                            st.error("❌ 請描述你的需求")
                
                with col2:
                    if st.button("🗑️ 清除分析", key="clear_analysis"):
                        if 'analysis_result' in st.session_state:
                            del st.session_state['analysis_result']
                        if 'auto_personas' in st.session_state:
                            del st.session_state['auto_personas']
                        st.rerun()
            
            # 顯示分析結果
            if 'analysis_result' in st.session_state:
                analysis = st.session_state['analysis_result']
                
                st.markdown("### 📊 參謀分析結果")
                
                with st.expander("🤖 分析報告", expanded=True):
                    st.text(analysis['reasoning'])
                
                if analysis['recommended_personas']:
                    st.markdown("### 🎯 推薦角色組合")
                    
                    # 顯示推薦評分
                    for name, score in analysis['recommended_personas'][:6]:
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            st.write(f"👤 {name}")
                        with col2:
                            st.write(f"⭐ {score:.1f}")
                    
                    recommended_names = [name for name, score in analysis['recommended_personas']]
                    default_rec_selection = recommended_names[:4]
                    
                    selected_from_recommendation = st.multiselect(
                        "調整推薦的角色組合 (可增刪)",
                        recommended_names,
                        default=default_rec_selection,
                        help="建議選擇3-6個角色以獲得最佳協作效果",
                        key="recommended_selection"
                    )
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        if st.button("✅ 採用此組合", key="adopt_recommendation"):
                            if selected_from_recommendation:
                                st.session_state['auto_personas'] = selected_from_recommendation
                                st.success("✅ 已設定角色組合!")
                                st.info("🔄 請在上方「選擇角色」中查看")
                                st.rerun()
                            else:
                                st.warning("⚠️ 請至少選擇一個角色")
                    
                    with col2:
                        if st.button("🎲 重新分析", key="reanalyze"):
                            if 'analysis_result' in st.session_state:
                                del st.session_state['analysis_result']
                            st.rerun()
                else:
                    st.warning("😕 無法找到合適的角色，建議新增自訂角色")
            
            # =================== 新增角色功能 ===================
            st.markdown("---")
            st.subheader("➕ 新增自訂角色")
            
            with st.expander("🎭 建立新角色"):
                new_name = st.text_input("角色名稱", placeholder="例如: 資深前端架構師", key="new_persona_name")
                new_goal = st.text_area("角色目標", placeholder="例如: 設計可維護的前端架構", height=60, key="new_persona_goal")
                new_task_scope = st.text_area("任務範疇", placeholder="例如: 前端架構設計、程式碼規範、技術選型", height=60, key="new_persona_scope")
                new_backstory = st.text_area("背景描述", placeholder="例如: 擁有10年前端開發經驗，專精React生態系統...", height=80, key="new_persona_backstory")
                
                col1, col2 = st.columns(2)
                with col1:
                    new_tools = st.text_input("偏好工具 (逗號分隔)", placeholder="React, TypeScript, Webpack", key="new_persona_tools")
                with col2:
                    new_tags = st.text_input("標籤 (逗號分隔)", placeholder="前端, 架構, 專家", key="new_persona_tags")
                
                if st.button("🎯 建立角色", key="create_persona_btn"):
                    if new_name and new_goal and new_task_scope and new_backstory:
                        try:
                            persona_manager = PersonaManager()
                            tools_list = [t.strip() for t in new_tools.split(',') if t.strip()]
                            tags_list = [t.strip() for t in new_tags.split(',') if t.strip()]
                            
                            if persona_manager.add_custom_persona(
                                new_name, new_goal, new_task_scope, new_backstory, tools_list, tags_list
                            ):
                                st.success(f"✅ 角色 '{new_name}' 建立成功!")
                                st.info("🔄 請重新整理頁面以查看新角色")
                            else:
                                st.error("❌ 角色名稱已存在或建立失敗")
                        except Exception as e:
                            st.error(f"❌ 建立失敗: {str(e)}")
                    else:
                        st.error("❌ 請填寫所有必要欄位")
            
            # =================== 角色管理功能 ===================
            st.markdown("---")
            st.subheader("📋 角色管理")
            
            with st.expander("🗂️ 檢視與管理所有角色"):
                try:
                    persona_manager = PersonaManager()
                    all_personas = persona_manager.get_all_personas_with_details()
                    
                    if all_personas:
                        system_personas = [p for p in all_personas if p['created_by'] == 'system']
                        user_personas = [p for p in all_personas if p['created_by'] == 'user']
                        
                        st.write(f"**系統角色:** {len(system_personas)} 個")
                        st.write(f"**自訂角色:** {len(user_personas)} 個")
                        
                        if user_personas:
                            st.markdown("**自訂角色管理:**")
                            for persona in user_personas:
                                col1, col2 = st.columns([4, 1])
                                
                                with col1:
                                    st.write(f"👤 **{persona['name']}**")
                                    st.caption(f"{persona['goal'][:50]}...")
                                
                                with col2:
                                    if st.button("🗑️", key=f"delete_{persona['id']}", help="刪除"):
                                        if persona_manager.delete_persona(persona['id']):
                                            st.success(f"已刪除角色: {persona['name']}")
                                            st.rerun()
                        else:
                            st.info("目前沒有自訂角色")
                    else:
                        st.info("目前沒有角色資料")
                except Exception as e:
                    st.error(f"❌ 載入角色失敗: {str(e)}")

    # 主要內容區域
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 智能對話")
        
        # 顯示當前選擇的角色組合
        if selected_personas:
            if len(selected_personas) == 1:
                st.info(f"🎭 當前角色: {selected_personas[0]}")
            else:
                st.info(f"👥 協作團隊: {', '.join(selected_personas)}")
        
        # 對話介面
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # 顯示對話歷史
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])
        
        # 對話輸入
        if prompt := st.chat_input("輸入您的問題..."):
            # 用戶訊息
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.write(prompt)
            
            # 構建系統提示詞
            if selected_personas:
                if len(selected_personas) == 1:
                    # 單一角色模式
                    persona_data = db_manager.get_persona_by_name(selected_personas[0])
                    system_prompt = f"""
你是一位{selected_personas[0]}。

目標：{persona_data[2]}
任務範疇：{persona_data[3]}
背景：{persona_data[4]}

請根據你的角色特性來回應用戶的問題，提供專業且實用的建議。
使用繁體中文回應。
"""
                else:
                    # 多角色協作模式
                    persona_descriptions = []
                    for persona_name in selected_personas:
                        persona_data = db_manager.get_persona_by_name(persona_name)
                        if persona_data:
                            persona_descriptions.append(f"""
{persona_name}：
- 目標：{persona_data[2]}
- 任務範疇：{persona_data[3]}
- 背景：{persona_data[4]}
""")
                    
                    system_prompt = f"""
你現在需要扮演一個由多位專家組成的團隊，團隊成員包括：

{''.join(persona_descriptions)}

請以團隊協作的方式回應用戶問題：
1. 每個角色根據自己的專業領域提供建議
2. 整合各角色的觀點形成完整的解決方案
3. 在回應中明確標示哪些建議來自哪個角色
4. 使用繁體中文回應

回應格式建議：
🔸 [角色名稱] 的建議：...
🔸 [角色名稱] 的建議：...
📋 綜合建議：...
"""
            else:
                system_prompt = "你是一位專業的助手，請提供有用的建議。"
            
            # 構建訊息
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ]
            
            # 呼叫 Groq API
            with st.chat_message("assistant"):
                with st.spinner("思考中..."):
                    response = groq_client.chat_completion(
                        messages=messages,
                        model=selected_model,
                        temperature=temperature
                    )
                    st.write(response)
            
            # 儲存對話
            st.session_state.messages.append({"role": "assistant", "content": response})
            
            # 儲存對話 (多角色以逗號分隔)
            persona_str = ", ".join(selected_personas) if selected_personas else "未選擇"
            db_manager.save_conversation(
                persona_str,
                prompt,
                response,
                selected_model
            )

    with col2:
        st.header("📈 執行監控")
        
        # 統計資訊
        conversations = db_manager.get_conversation_history(limit=100)
        total_conversations = len(conversations)
        
        st.metric("總對話數", total_conversations)
        
        if conversations:
            # 最近使用的模型
            recent_models = [conv[4] for conv in conversations[:10]]
            if recent_models:
                most_used_model = max(set(recent_models), key=recent_models.count)
                st.metric("最常用模型", most_used_model)
        
        # 顯示進階功能狀態
        if ADVANCED_FEATURES_AVAILABLE:
            st.metric("進階功能", "✅ 已啟用")
        else:
            st.metric("進階功能", "❌ 未安裝")
        
        st.markdown("---")
        
        # 對話歷史
        st.subheader("📝 對話歷史")
        
        if conversations:
            for conv in conversations[:5]:  # 顯示最近5筆對話
                with st.expander(f"{conv[1]} - {conv[5][:19]}"):
                    st.write(f"**問題：** {conv[2][:100]}...")
                    st.write(f"**回應：** {conv[3][:100]}...")
                    st.write(f"**模型：** {conv[4]}")
        else:
            st.info("尚無對話記錄")
        
        # 清除對話按鈕
        if st.button("🗑️ 清除當前對話"):
            st.session_state.messages = []
            st.rerun()

    # 底部功能區
    st.markdown("---")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📊 匯出對話記錄"):
            conversations = db_manager.get_conversation_history(limit=1000)
            if conversations:
                df = pd.DataFrame(conversations, columns=[
                    'ID', '角色', '用戶訊息', '助手回應', '使用模型', '時間'
                ])
                csv = df.to_csv(index=False, encoding='utf-8-sig')
                st.download_button(
                    label="下載 CSV",
                    data=csv,
                    file_name=f"conversations_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime='text/csv'
                )
    
    with col2:
        if st.button("🔄 重新載入角色"):
            st.cache_resource.clear()
            st.rerun()
    
    with col3:
        if ADVANCED_FEATURES_AVAILABLE and st.button("🧪 測試進階功能"):
            try:
                persona_manager = PersonaManager()
                advisor = IntelligentAdvisor(persona_manager)
                
                test_analysis = advisor.analyze_requirement("開發一個簡單的網站")
                
                if test_analysis['recommended_personas']:
                    st.success(f"✅ 進階功能正常 - 推薦了 {len(test_analysis['recommended_personas'])} 個角色")
                else:
                    st.warning("⚠️ 進階功能異常 - 無推薦結果")
            except Exception as e:
                st.error(f"❌ 進階功能測試失敗: {str(e)}")
    
    with col4:
        if st.button("ℹ️ 系統資訊"):
            st.info(f"""
            **系統狀態：** 運行中
            **資料庫：** SQLite
            **角色數量：** {len(personas)}
            **API 狀態：** {'已連接' if groq_client.api_key else '未連接'}
            **進階功能：** {'已啟用' if ADVANCED_FEATURES_AVAILABLE else '未安裝'}
            """)
    
    # 功能說明
    with st.expander("📖 功能說明"):
        st.markdown("""
        ### 🎭 Persona Dev Assistant Dashboard
        
        **核心功能：**
        - 🎯 **多角色協作**：同時選擇多個專業角色進行團隊協作
        - 💬 **智能對話**：基於角色特性的專業對話
        - 📊 **對話管理**：完整的對話歷史記錄與匯出
        
        **進階功能：** (需安裝 advanced_persona_features.py)
        - 🤖 **智能參謀**：分析需求並自動推薦最適合的角色組合
        - ➕ **自訂角色**：手動建立符合特殊需求的專屬角色
        - 📋 **角色管理**：檢視、編輯、刪除自訂角色
        
        **使用建議：**
        - 單一專業諮詢：選擇1個相關角色
        - 複雜專案規劃：選擇3-5個互補角色
        - 全面解決方案：使用智能參謀推薦最佳組合
        
        **推薦角色組合：**
        - **網站開發**：系統架構師 + 前端開發師A + 後端開發師A + UI/UX設計師
        - **商業策劃**：商業策略師 + 市場研究員 + 產品經理
        - **內容創作**：內容撰寫人 + 創意總監 + 市場研究員
        - **技術諮詢**：技術架構師 + DevOps工程師 + 安全工程師
        """)
    
    # 側邊欄底部資訊
    with st.sidebar:
        st.markdown("---")
        st.markdown("### 📱 快速指南")
        st.markdown("""
        **基本使用：**
        1. 選擇角色
        2. 輸入問題
        3. 獲得專業建議
        
        **進階使用：**
        1. 描述需求給參謀
        2. 採用推薦組合
        3. 開始協作對話
        
        **自訂角色：**
        1. 定義角色屬性
        2. 設定專業背景
        3. 立即使用
        """)
        
        if ADVANCED_FEATURES_AVAILABLE:
            st.success("🎉 進階功能已啟用")
        else:
            st.warning("💡 安裝進階功能解鎖更多能力")
            st.code("python advanced_persona_features.py")

if __name__ == "__main__":
    main()