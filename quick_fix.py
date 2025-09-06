#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
一鍵修復所有進階功能問題
"""

import os
import sqlite3

def quick_fix_all():
    """一鍵修復所有問題"""
    
    print("🔧 開始修復所有問題...")
    print("=" * 50)
    
    # 1. 修復資料庫結構
    print("1️⃣ 修復資料庫結構...")
    
    db_path = "data/persona_dev.db"
    if not os.path.exists("data"):
        os.makedirs("data")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # 檢查資料表結構
        cursor.execute("PRAGMA table_info(personas)")
        columns = [column[1] for column in cursor.fetchall()]
        
        # 新增缺少的欄位
        if 'created_by' not in columns:
            cursor.execute('ALTER TABLE personas ADD COLUMN created_by TEXT DEFAULT "system"')
            print("   ✅ 新增 created_by 欄位")
        
        if 'tags' not in columns:
            cursor.execute('ALTER TABLE personas ADD COLUMN tags TEXT DEFAULT "[]"')
            print("   ✅ 新增 tags 欄位")
        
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
        print("   ✅ 建立需求分析表")
        
        conn.commit()
        
    except Exception as e:
        print(f"   ❌ 資料庫修復失敗: {e}")
        return False
    finally:
        conn.close()
    
    # 2. 建立簡化版整合腳本
    print("\n2️⃣ 建立整合工具...")
    
    app_patch = '''
# 在 app.py 中加入以下程式碼

# === 在導入區域加入 ===
try:
    from advanced_persona_features import PersonaManager, IntelligentAdvisor
    ADVANCED_FEATURES_AVAILABLE = True
except ImportError:
    ADVANCED_FEATURES_AVAILABLE = False

# === 在側邊欄加入 (在 with st.sidebar: 內) ===
if ADVANCED_FEATURES_AVAILABLE:
    st.markdown("---")
    st.subheader("🤖 智能參謀")
    
    with st.expander("需求分析"):
        req_input = st.text_area("描述需求", height=60, key="req_input")
        
        if st.button("🔍 分析", key="analyze"):
            if req_input:
                try:
                    pm = PersonaManager()
                    advisor = IntelligentAdvisor(pm)
                    analysis = advisor.analyze_requirement(req_input)
                    st.session_state['analysis'] = analysis
                    st.success("分析完成!")
                except Exception as e:
                    st.error(f"錯誤: {e}")
    
    if 'analysis' in st.session_state:
        analysis = st.session_state['analysis']
        st.text_area("推薦理由", analysis['reasoning'], height=100, key="reason")
        
        if analysis['recommended_personas']:
            names = [n for n, s in analysis['recommended_personas']]
            selected = st.multiselect("推薦角色", names, default=names[:3], key="rec_select")
            
            if st.button("採用", key="adopt"):
                st.session_state['auto_personas'] = selected
                st.success("已設定!")
    
    st.markdown("---")
    st.subheader("➕ 新增角色")
    
    with st.expander("建立角色"):
        name = st.text_input("名稱", key="new_name")
        goal = st.text_area("目標", height=50, key="new_goal")
        scope = st.text_area("範疇", height=50, key="new_scope")
        story = st.text_area("背景", height=60, key="new_story")
        
        if st.button("建立", key="create"):
            if name and goal and scope and story:
                try:
                    pm = PersonaManager()
                    if pm.add_custom_persona(name, goal, scope, story):
                        st.success(f"角色 '{name}' 建立成功!")
                    else:
                        st.error("名稱已存在")
                except Exception as e:
                    st.error(f"建立失敗: {e}")

# === 修改角色選擇邏輯 ===
# 在角色選擇區域，將 default=[] 改為：
default_selection = []
if 'auto_personas' in st.session_state:
    auto_personas = st.session_state['auto_personas']
    default_selection = [n for n in auto_personas if n in persona_names]
if not default_selection and persona_names:
    default_selection = [persona_names[0]]

# 然後在 multiselect 中使用：
# default=default_selection
'''
    
    with open("app_integration_guide.txt", "w", encoding="utf-8") as f:
        f.write(app_patch)
    print("   ✅ 建立整合指南")
    
    # 3. 建立測試腳本
    print("\n3️⃣ 建立測試腳本...")
    
    test_script = '''#!/usr/bin/env python3
"""快速測試腳本"""

def test_basic_functions():
    print("🧪 測試基本功能...")
    
    try:
        from advanced_persona_features import PersonaManager, IntelligentAdvisor
        print("✅ 模組導入成功")
        
        # 測試資料庫
        pm = PersonaManager()
        print("✅ 資料庫連接成功")
        
        # 測試參謀
        advisor = IntelligentAdvisor(pm)
        analysis = advisor.analyze_requirement("開發網站")
        print(f"✅ 參謀分析成功: {len(analysis['recommended_personas'])} 個推薦")
        
        # 測試新增角色
        result = pm.add_custom_persona(
            "測試角色", "測試目標", "測試範疇", "測試背景"
        )
        print(f"✅ 新增角色: {result}")
        
        if result:
            # 清理測試資料
            personas = pm.get_all_personas_with_details()
            test_persona = [p for p in personas if p['name'] == '測試角色']
            if test_persona:
                pm.delete_persona(test_persona[0]['id'])
                print("✅ 清理測試資料")
        
        print("\\n🎉 所有功能測試通過!")
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")

if __name__ == "__main__":
    test_basic_functions()
'''
    
    with open("test_quick.py", "w", encoding="utf-8") as f:
        f.write(test_script)
    print("   ✅ 建立測試腳本")
    
    print("\n" + "=" * 50)
    print("✅ 所有問題修復完成!")
    print("=" * 50)
    print()
    print("📁 建立的檔案:")
    print("- app_integration_guide.txt (整合指南)")
    print("- test_quick.py (快速測試)")
    print()
    print("🚀 下一步:")
    print("1. 執行測試: python test_quick.py")
    print("2. 參考 app_integration_guide.txt 整合到 app.py")
    print("3. 重新啟動: python launch.py")
    
    return True

def auto_integrate_to_app():
    """自動整合到 app.py (簡化版)"""
    
    if not os.path.exists("app.py"):
        print("❌ app.py 不存在")
        return False
    
    with open("app.py", "r", encoding="utf-8") as f:
        content = f.read()
    
    # 檢查是否已整合
    if "from advanced_persona_features import" in content:
        print("✅ 進階功能已整合")
        return True
    
    # 備份
    with open("app_backup_quick.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    # 簡單的導入加入
    import_addition = '''
# 進階功能導入
try:
    from advanced_persona_features import PersonaManager, IntelligentAdvisor
    ADVANCED_FEATURES_AVAILABLE = True
except ImportError:
    ADVANCED_FEATURES_AVAILABLE = False
'''
    
    # 在 load_dotenv() 後加入
    content = content.replace(
        "load_dotenv()",
        "load_dotenv()" + import_addition
    )
    
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    print("✅ 基本整合完成，請參考指南完成剩餘步驟")
    return True

if __name__ == "__main__":
    print("🚀 一鍵修復所有問題")
    print("=" * 30)
    
    if quick_fix_all():
        print()
        choice = input("是否要自動整合基本功能到 app.py? (y/N): ")
        if choice.lower() == 'y':
            auto_integrate_to_app()
        
        print()
        print("🧪 執行測試來驗證修復:")
        print("python test_quick.py")
    
    input("\\n按 Enter 鍵退出...")