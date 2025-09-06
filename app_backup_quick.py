import streamlit as st
import json
import os
import sqlite3
from datetime import datetime
from typing import Dict, List, Any
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

# 頁面配置
# 載入環境變數
load_dotenv()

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
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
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
            "gemma-7b-it",
            "llama3-groq-70b-8192-tool-use-preview",
            "llama3-groq-8b-8192-tool-use-preview"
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
        
        selected_personass = st.multiselect(
            "選擇角色 (可多選)",
            persona_names,
            default=[persona_names[0]] if persona_names else [],
            help="選擇一個或多個角色來協作處理任務"
        )
        
        if selected_personass:
            st.write(f"**已選擇 {len(selected_personass)} 個角色:**")
            
            for persona_name in selected_personass:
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

    # 主要內容區域
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 智能對話")
        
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
            if selected_personass:
                if len(selected_personass) == 1:
                    # 單一角色模式
                    persona_data = db_manager.get_persona_by_name(selected_personass[0])
                    system_prompt = f"""
你是一位{selected_personass[0]}。

目標：{persona_data[2]}
任務範疇：{persona_data[3]}
背景：{persona_data[4]}

請根據你的角色特性來回應用戶的問題，提供專業且實用的建議。
使用繁體中文回應。
"""
                else:
                    # 多角色協作模式
                    persona_descriptions = []
                    for persona_name in selected_personass:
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
            persona_str = ", ".join(selected_personass) if selected_personass else "未選擇"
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
    
    col1, col2, col3 = st.columns(3)
    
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
        if st.button("ℹ️ 系統資訊"):
            st.info(f"""
            **系統狀態：** 運行中
            **資料庫：** SQLite
            **角色數量：** {len(personas)}
            **API 狀態：** {'已連接' if groq_client.api_key else '未連接'}
            """)

if __name__ == "__main__":
    main()