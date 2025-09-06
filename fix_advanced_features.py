#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修正進階功能的資料庫和整合問題
"""

import os
import sqlite3
import json

def fix_database_structure():
    """修正資料庫結構"""
    
    db_path = "data/persona_dev.db"
    
    if not os.path.exists("data"):
        os.makedirs("data")
    
    print("🔧 修正資料庫結構...")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # 檢查是否存在 created_by 欄位
        cursor.execute("PRAGMA table_info(personas)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'created_by' not in columns:
            print("➕ 新增 created_by 欄位...")
            cursor.execute('ALTER TABLE personas ADD COLUMN created_by TEXT DEFAULT "system"')
        
        if 'tags' not in columns:
            print("➕ 新增 tags 欄位...")
            cursor.execute('ALTER TABLE personas ADD COLUMN tags TEXT DEFAULT "[]"')
        
        # 建立需求分析表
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
        print("✅ 資料庫結構修正完成")
        
    except Exception as e:
        print(f"❌ 資料庫修正失敗: {e}")
        return False
    finally:
        conn.close()
    
    return True

def create_simple_integration():
    """建立簡化版整合腳本"""
    
    integration_code = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡化版進階功能整合
"""

import os

def add_advanced_imports():
    """在 app.py 中加入進階功能導入"""
    
    if not os.path.exists("app.py"):
        print("❌ app.py 不存在")
        return False
    
    with open("app.py", "r", encoding="utf-8") as f:
        content = f.read()
    
    # 檢查是否已經導入
    if "from advanced_persona_features import" in content:
        print("✅ 進階功能已導入")
        return True
    
    # 在導入區域加入進階功能
    import_line = "from dotenv import load_dotenv"
    new_import = """from dotenv import load_dotenv

# 導入進階功能
try:
    from advanced_persona_features import PersonaManager, IntelligentAdvisor
    ADVANCED_FEATURES_AVAILABLE = True
except ImportError:
    ADVANCED_FEATURES_AVAILABLE = False
    print("⚠️  進階功能模組未找到")"""
    
    content = content.replace(import_line, new_import)
    
    # 備份並寫入
    with open("app_backup_before_advanced.py", "w", encoding="utf-8") as f:
        with open("app.py", "r", encoding="utf-8") as original:
            f.write(original.read())
    
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    print("✅ 進階功能導入已加入 app.py")
    return True

def create_advanced_sidebar_component():
    """建立進階側邊欄組件"""
    
    component_code = '''import streamlit as st
from advanced_persona_features import PersonaManager, IntelligentAdvisor

def render_advanced_sidebar():
    """渲染進階功能側邊欄"""
    
    # =================== 智能參謀功能 ===================
    st.markdown("---")
    st.subheader("🤖 智能參謀系統")
    
    with st.expander("💡 需求分析與角色推薦"):
        requirement_input = st.text_area(
            "描述你的需求或專案", 
            placeholder="例如: 我要開發一個電商網站...",
            height=80,
            key="requirement_input"
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔍 分析需求"):
                if requirement_input.strip():
                    try:
                        persona_manager = PersonaManager()
                        advisor = IntelligentAdvisor(persona_manager)
                        
                        with st.spinner("🤖 分析中..."):
                            analysis = advisor.analyze_requirement(requirement_input)
                        
                        st.session_state['analysis_result'] = analysis
                        st.success("✅ 分析完成!")
                        st.rerun()
                        
                    except Exception as e:
                        st.error(f"❌ 分析失敗: {str(e)}")
                else:
                    st.error("❌ 請描述你的需求")
        
        with col2:
            if st.button("🗑️ 清除"):
                if 'analysis_result' in st.session_state:
                    del st.session_state['analysis_result']
                st.rerun()
    
    # 顯示分析結果
    if 'analysis_result' in st.session_state:
        analysis = st.session_state['analysis_result']
        
        st.markdown("### 📊 分析結果")
        st.text_area("推薦理由", analysis['reasoning'], height=150, key="reasoning_display")
        
        if analysis['recommended_personas']:
            recommended_names = [name for name, score in analysis['recommended_personas']]
            
            selected_recommendation = st.multiselect(
                "推薦的角色組合",
                recommended_names,
                default=recommended_names[:4],
                key="recommended_selection"
            )
            
            if st.button("✅ 採用此組合"):
                if selected_recommendation:
                    st.session_state['auto_selected_personas'] = selected_recommendation
                    st.success("✅ 已設定角色組合!")
                else:
                    st.warning("⚠️ 請至少選擇一個角色")
    
    # =================== 新增角色功能 ===================
    st.markdown("---")
    st.subheader("➕ 新增自訂角色")
    
    with st.expander("🎭 建立新角色"):
        new_name = st.text_input("角色名稱", key="new_persona_name")
        new_goal = st.text_area("角色目標", height=60, key="new_persona_goal")
        new_task_scope = st.text_area("任務範疇", height=60, key="new_persona_scope")
        new_backstory = st.text_area("背景描述", height=80, key="new_persona_backstory")
        
        if st.button("🎯 建立角色"):
            if new_name and new_goal and new_task_scope and new_backstory:
                try:
                    persona_manager = PersonaManager()
                    
                    if persona_manager.add_custom_persona(
                        new_name, new_goal, new_task_scope, new_backstory
                    ):
                        st.success(f"✅ 角色 '{new_name}' 建立成功!")
                    else:
                        st.error("❌ 角色名稱已存在")
                except Exception as e:
                    st.error(f"❌ 建立失敗: {str(e)}")
            else:
                st.error("❌ 請填寫所有欄位")

def get_auto_selected_personas():
    """取得自動選擇的角色"""
    if 'auto_selected_personas' in st.session_state:
        return st.session_state['auto_selected_personas']
    return None
'''
    
    with open("advanced_sidebar.py", "w", encoding="utf-8") as f:
        f.write(component_code)
    
    print("✅ 已建立 advanced_sidebar.py")

if __name__ == "__main__":
    add_advanced_imports()
    create_advanced_sidebar_component()
'''
    
    with open("simple_integration.py", "w", encoding="utf-8") as f:
        f.write(integration_code)
    
    print("✅ 已建立 simple_integration.py")

def create_manual_integration_guide():
    """建立手動整合指南"""
    
    guide_content = '''# 進階功能手動整合指南

## 步驟 1: 修改 app.py 導入部分

在 app.py 的導入區域加入：

```python
# 導入進階功能
try:
    from advanced_persona_features import PersonaManager, IntelligentAdvisor
    ADVANCED_FEATURES_AVAILABLE = True
except ImportError:
    ADVANCED_FEATURES_AVAILABLE = False
    print("⚠️  進階功能模組未找到")
```

## 步驟 2: 在側邊欄加入進階功能

在側邊欄中加入以下程式碼：

```python
# 在 with st.sidebar: 區域內加入

if ADVANCED_FEATURES_AVAILABLE:
    # =================== 智能參謀功能 ===================
    st.markdown("---")
    st.subheader("🤖 智能參謀系統")
    
    with st.expander("💡 需求分析與角色推薦"):
        requirement_input = st.text_area(
            "描述你的需求或專案", 
            placeholder="例如: 我要開發一個電商網站...",
            height=80
        )
        
        if st.button("🔍 分析需求"):
            if requirement_input.strip():
                try:
                    persona_manager = PersonaManager()
                    advisor = IntelligentAdvisor(persona_manager)
                    
                    with st.spinner("🤖 分析中..."):
                        analysis = advisor.analyze_requirement(requirement_input)
                    
                    st.session_state['analysis_result'] = analysis
                    st.success("✅ 分析完成!")
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"❌ 分析失敗: {str(e)}")
            else:
                st.error("❌ 請描述你的需求")
    
    # 顯示分析結果
    if 'analysis_result' in st.session_state:
        analysis = st.session_state['analysis_result']
        
        st.markdown("### 📊 分析結果")
        st.text_area("推薦理由", analysis['reasoning'], height=150)
        
        if analysis['recommended_personas']:
            recommended_names = [name for name, score in analysis['recommended_personas']]
            
            selected_recommendation = st.multiselect(
                "推薦的角色組合",
                recommended_names,
                default=recommended_names[:4]
            )
            
            if st.button("✅ 採用此組合"):
                if selected_recommendation:
                    st.session_state['auto_selected_personas'] = selected_recommendation
                    st.success("✅ 已設定角色組合!")
    
    # =================== 新增角色功能 ===================
    st.markdown("---")
    st.subheader("➕ 新增自訂角色")
    
    with st.expander("🎭 建立新角色"):
        new_name = st.text_input("角色名稱")
        new_goal = st.text_area("角色目標", height=60)
        new_task_scope = st.text_area("任務範疇", height=60)
        new_backstory = st.text_area("背景描述", height=80)
        
        if st.button("🎯 建立角色"):
            if new_name and new_goal and new_task_scope and new_backstory:
                try:
                    persona_manager = PersonaManager()
                    
                    if persona_manager.add_custom_persona(
                        new_name, new_goal, new_task_scope, new_backstory
                    ):
                        st.success(f"✅ 角色 '{new_name}' 建立成功!")
                    else:
                        st.error("❌ 角色名稱已存在")
                except Exception as e:
                    st.error(f"❌ 建立失敗: {str(e)}")
            else:
                st.error("❌ 請填寫所有欄位")
```

## 步驟 3: 修改角色選擇邏輯

在角色選擇區域加入自動選擇功能：

```python
# 檢查是否有自動選擇的角色
default_personas = []
if 'auto_selected_personas' in st.session_state:
    auto_selected = st.session_state['auto_selected_personas']
    default_personas = [name for name in auto_selected if name in persona_names]

# 如果沒有自動選擇，使用第一個角色作為預設
if not default_personas and persona_names:
    default_personas = [persona_names[0]]

selected_personas = st.multiselect(
    "選擇角色 (可多選)",
    persona_names,
    default=default_personas,
    help="選擇一個或多個角色來協作處理任務"
)
```

## 完成！

重新啟動應用程式即可使用進階功能。
'''
    
    with open("manual_integration_guide.md", "w", encoding="utf-8") as f:
        f.write(guide_content)
    
    print("✅ 已建立 manual_integration_guide.md")

def main():
    print("=" * 60)
    print("   修正進階功能問題")
    print("=" * 60)
    print()
    
    # 修正資料庫
    if fix_database_structure():
        print()
        
        # 建立簡化工具
        create_simple_integration()
        create_manual_integration_guide()
        
        print()
        print("=" * 60)
        print("✅ 問題修正完成！")
        print("=" * 60)
        print()
        print("📝 建立的檔案:")
        print("- simple_integration.py (簡化整合腳本)")
        print("- manual_integration_guide.md (手動整合指南)")
        print()
        print("🔧 現在你可以:")
        print("1. 執行: python simple_integration.py")
        print("2. 或參考: manual_integration_guide.md 手動整合")
        print("3. 測試: python advanced_persona_features.py")
        print()
        print("🚀 快速測試:")
        print("python test_advanced_features.py")
        
    else:
        print("❌ 資料庫修正失敗")
    
    input("按 Enter 鍵退出...")

if __name__ == "__main__":
    main()