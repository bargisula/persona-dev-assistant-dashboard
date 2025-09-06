#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
進階角色管理功能
1. 手動新增角色
2. 智能參謀系統
"""

import os
import sqlite3
import json
import re
from typing import List, Dict, Tuple
from datetime import datetime

class PersonaManager:
    """進階角色管理器"""
    
    def __init__(self, db_path: str = "data/persona_dev.db"):
        self.db_path = db_path
        self.ensure_db_exists()
    
    def ensure_db_exists(self):
        """確保資料庫存在"""
        if not os.path.exists("data"):
            os.makedirs("data")
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 建立角色表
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
        conn.close()
    
    def add_custom_persona(self, name: str, goal: str, task_scope: str, 
                          backstory: str, tools_preference: List[str] = None,
                          tags: List[str] = None) -> bool:
        """新增自訂角色"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            tools_json = json.dumps(tools_preference or [])
            tags_json = json.dumps(tags or [])
            
            cursor.execute('''
                INSERT INTO personas (name, goal, task_scope, backstory, 
                                    tools_preference, created_by, tags)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (name, goal, task_scope, backstory, tools_json, 'user', tags_json))
            
            conn.commit()
            conn.close()
            return True
            
        except sqlite3.IntegrityError:
            return False  # 角色名稱已存在
        except Exception as e:
            print(f"新增角色錯誤: {e}")
            return False
    
    def get_all_personas_with_details(self) -> List[Dict]:
        """取得所有角色的詳細資訊"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, goal, task_scope, backstory, 
                   tools_preference, created_by, tags, created_at
            FROM personas ORDER BY name
        ''')
        
        personas = []
        for row in cursor.fetchall():
            personas.append({
                'id': row[0],
                'name': row[1],
                'goal': row[2],
                'task_scope': row[3],
                'backstory': row[4],
                'tools_preference': json.loads(row[5] or '[]'),
                'created_by': row[6],
                'tags': json.loads(row[7] or '[]'),
                'created_at': row[8]
            })
        
        conn.close()
        return personas
    
    def delete_persona(self, persona_id: int) -> bool:
        """刪除角色"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM personas WHERE id = ?', (persona_id,))
            
            deleted = cursor.rowcount > 0
            conn.commit()
            conn.close()
            
            return deleted
            
        except Exception as e:
            print(f"刪除角色錯誤: {e}")
            return False

class IntelligentAdvisor:
    """智能參謀系統"""
    
    def __init__(self, persona_manager: PersonaManager):
        self.persona_manager = persona_manager
        
        # 關鍵字與角色領域的映射
        self.keyword_mappings = {
            # 技術開發相關
            'development': ['前端開發師A', '前端開發師B', '後端開發師A', '後端開發師B', '全端開發師'],
            'frontend': ['前端開發師A', '前端開發師B', 'UI/UX設計師'],
            'backend': ['後端開發師A', '後端開發師B', '資料庫管理師'],
            'architecture': ['系統架構師', 'DevOps工程師'],
            'database': ['資料庫管理師', '後端開發師A'],
            'security': ['安全工程師', '後端開發師B'],
            'testing': ['QA測試工程師', '程式碼審查專家'],
            'deploy': ['DevOps工程師', '系統架構師'],
            
            # 商業相關
            'business': ['商業策略師', '產品經理', '市場研究員'],
            'marketing': ['市場研究員', '內容撰寫人', '創意總監'],
            'strategy': ['商業策略師', '市場研究員'],
            'product': ['產品經理', 'UI/UX設計師'],
            'research': ['市場研究員', '資料分析師'],
            
            # 設計相關
            'design': ['UI/UX設計師', '創意總監'],
            'ui': ['UI/UX設計師', '前端開發師A'],
            'ux': ['UI/UX設計師', '產品經理'],
            
            # 內容相關
            'content': ['內容撰寫人', '技術文檔工程師', '翻譯專家'],
            'writing': ['內容撰寫人', '技術文檔工程師'],
            'translation': ['翻譯專家', '內容撰寫人'],
            
            # 管理相關
            'management': ['專案管理者', '產品經理'],
            'project': ['專案管理者', 'DevOps工程師'],
            'team': ['專案管理者', '程式碼審查專家'],
            
            # 法律合規
            'legal': ['法律顧問'],
            'compliance': ['法律顧問', '安全工程師'],
            
            # 客戶服務
            'support': ['客戶服務代表'],
            'customer': ['客戶服務代表', '產品經理'],
            
            # 資料分析
            'data': ['資料分析師', '資料庫管理師'],
            'analysis': ['資料分析師', '市場研究員'],
            'analytics': ['資料分析師']
        }
        
        # 專案類型與推薦團隊
        self.project_type_teams = {
            'web_development': ['系統架構師', '前端開發師A', '後端開發師A', 'UI/UX設計師', 'QA測試工程師'],
            'mobile_app': ['產品經理', 'UI/UX設計師', '前端開發師A', '後端開發師A', 'QA測試工程師'],
            'ecommerce': ['商業策略師', '系統架構師', '前端開發師A', '後端開發師A', '資料庫管理師', '安全工程師'],
            'startup_mvp': ['產品經理', '全端開發師', 'UI/UX設計師', 'QA測試工程師'],
            'enterprise_system': ['系統架構師', '產品經理', '前端開發師A', '前端開發師B', '後端開發師A', '後端開發師B', 'DevOps工程師', 'QA測試工程師'],
            'data_platform': ['資料分析師', '後端開發師A', '資料庫管理師', 'DevOps工程師'],
            'content_management': ['內容撰寫人', 'UI/UX設計師', '前端開發師A', '後端開發師A'],
            'marketing_campaign': ['市場研究員', '創意總監', '內容撰寫人', 'UI/UX設計師']
        }
    
    def analyze_requirement(self, user_input: str) -> Dict:
        """分析用戶需求並推薦角色"""
        
        # 清理和分析輸入
        cleaned_input = user_input.lower()
        
        # 提取關鍵字
        detected_keywords = []
        for keyword, personas in self.keyword_mappings.items():
            if keyword in cleaned_input or any(syn in cleaned_input for syn in self._get_synonyms(keyword)):
                detected_keywords.append(keyword)
        
        # 檢測專案類型
        detected_project_type = self._detect_project_type(cleaned_input)
        
        # 基於關鍵字推薦角色
        keyword_recommended = set()
        for keyword in detected_keywords:
            keyword_recommended.update(self.keyword_mappings.get(keyword, []))
        
        # 基於專案類型推薦角色
        project_recommended = set()
        if detected_project_type:
            project_recommended.update(self.project_type_teams.get(detected_project_type, []))
        
        # 合併推薦
        all_recommended = list(keyword_recommended.union(project_recommended))
        
        # 過濾存在的角色
        existing_personas = [p['name'] for p in self.persona_manager.get_all_personas_with_details()]
        final_recommended = [name for name in all_recommended if name in existing_personas]
        
        # 智能排序（根據相關性）
        scored_recommendations = self._score_recommendations(final_recommended, detected_keywords, user_input)
        
        # 儲存分析結果
        self._save_analysis(user_input, detected_keywords, scored_recommendations)
        
        return {
            'user_input': user_input,
            'detected_keywords': detected_keywords,
            'detected_project_type': detected_project_type,
            'recommended_personas': scored_recommendations,
            'reasoning': self._generate_reasoning(detected_keywords, detected_project_type, scored_recommendations)
        }
    
    def _get_synonyms(self, keyword: str) -> List[str]:
        """取得關鍵字的同義詞"""
        synonym_map = {
            'development': ['開發', 'dev', 'coding', '程式'],
            'frontend': ['前端', 'front-end', 'ui', '使用者界面'],
            'backend': ['後端', 'back-end', 'server', '伺服器'],
            'database': ['資料庫', 'db', 'sql', '數據'],
            'testing': ['測試', 'test', 'qa', '品質'],
            'design': ['設計', 'ui', 'ux', '界面'],
            'business': ['商業', '業務', '商務', '生意'],
            'marketing': ['行銷', '市場', '推廣'],
            'project': ['專案', '項目', '計畫'],
            'security': ['安全', '資安', '防護'],
            'data': ['資料', '數據', 'analytics'],
            'mobile': ['手機', 'app', '應用程式'],
            'web': ['網站', '網頁', 'website'],
            'ecommerce': ['電商', '購物', 'shop', '商城'],
            'startup': ['創業', '新創', '初創'],
            'enterprise': ['企業', '公司', '大型']
        }
        return synonym_map.get(keyword, [])
    
    def _detect_project_type(self, text: str) -> str:
        """檢測專案類型"""
        type_keywords = {
            'web_development': ['網站', 'website', 'web', '網頁'],
            'mobile_app': ['app', '應用程式', '手機', 'mobile', 'ios', 'android'],
            'ecommerce': ['電商', '購物', 'shop', '商城', 'ecommerce', '零售'],
            'startup_mvp': ['mvp', '最小可行產品', '創業', '新創', '快速驗證'],
            'enterprise_system': ['企業', '大型系統', 'erp', 'crm', '管理系統'],
            'data_platform': ['資料平台', '數據', 'analytics', 'bi', '分析'],
            'content_management': ['內容管理', 'cms', '部落格', 'blog'],
            'marketing_campaign': ['行銷', '營銷', 'campaign', '推廣']
        }
        
        for project_type, keywords in type_keywords.items():
            if any(keyword in text for keyword in keywords):
                return project_type
        
        return None
    
    def _score_recommendations(self, personas: List[str], keywords: List[str], user_input: str) -> List[Tuple[str, float]]:
        """為推薦的角色評分"""
        scored = []
        
        for persona in personas:
            score = 0
            
            # 基於關鍵字匹配評分
            for keyword in keywords:
                if persona in self.keyword_mappings.get(keyword, []):
                    score += 1
            
            # 基於角色名稱在輸入中的出現評分
            if persona.lower() in user_input.lower():
                score += 2
            
            # 核心角色加分
            core_roles = ['系統架構師', '產品經理', '專案管理者']
            if persona in core_roles:
                score += 0.5
            
            scored.append((persona, score))
        
        # 排序並返回
        return sorted(scored, key=lambda x: x[1], reverse=True)
    
    def _generate_reasoning(self, keywords: List[str], project_type: str, recommendations: List[Tuple[str, float]]) -> str:
        """生成推薦理由"""
        reasoning = "🤖 參謀分析結果:\n\n"
        
        if keywords:
            reasoning += f"📝 檢測到關鍵需求: {', '.join(keywords)}\n"
        
        if project_type:
            reasoning += f"🎯 專案類型判斷: {project_type.replace('_', ' ').title()}\n"
        
        reasoning += f"\n👥 推薦 {len(recommendations)} 個相關角色:\n"
        
        for i, (persona, score) in enumerate(recommendations[:5], 1):
            reasoning += f"{i}. {persona} (相關度: {score:.1f})\n"
        
        if len(recommendations) > 5:
            reasoning += f"... 還有 {len(recommendations) - 5} 個角色\n"
        
        reasoning += "\n💡 建議組合策略:\n"
        if len(recommendations) >= 4:
            reasoning += "- 選擇前3-4個高相關度角色作為核心團隊\n"
            reasoning += "- 根據專案階段動態調整角色組合\n"
        else:
            reasoning += "- 建議補充相關專業角色\n"
            reasoning += "- 考慮新增自訂角色來滿足特殊需求\n"
        
        return reasoning
    
    def _save_analysis(self, user_input: str, keywords: List[str], recommendations: List[Tuple[str, float]]):
        """儲存分析結果"""
        try:
            conn = sqlite3.connect(self.persona_manager.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO requirement_analysis 
                (user_input, analyzed_keywords, recommended_personas)
                VALUES (?, ?, ?)
            ''', (
                user_input,
                json.dumps(keywords),
                json.dumps([{'name': name, 'score': score} for name, score in recommendations])
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"儲存分析結果錯誤: {e}")

def create_streamlit_interface_patch():
    """建立 Streamlit 界面補丁"""
    
    patch_content = '''
# 在 app.py 的側邊欄加入以下功能

# =================== 手動新增角色功能 ===================
st.markdown("---")
st.subheader("➕ 新增自訂角色")

with st.expander("建立新角色"):
    new_name = st.text_input("角色名稱", placeholder="例如: 資深前端架構師")
    new_goal = st.text_area("角色目標", placeholder="例如: 設計可維護的前端架構")
    new_task_scope = st.text_area("任務範疇", placeholder="例如: 前端架構設計、程式碼規範、技術選型")
    new_backstory = st.text_area("背景描述", placeholder="例如: 擁有10年前端開發經驗...")
    
    new_tools = st.text_input("偏好工具 (逗號分隔)", placeholder="例如: React, TypeScript, Webpack")
    new_tags = st.text_input("標籤 (逗號分隔)", placeholder="例如: 前端, 架構, 專家")
    
    if st.button("🎯 建立角色"):
        if new_name and new_goal and new_task_scope and new_backstory:
            persona_manager = PersonaManager()
            tools_list = [t.strip() for t in new_tools.split(',') if t.strip()]
            tags_list = [t.strip() for t in new_tags.split(',') if t.strip()]
            
            if persona_manager.add_custom_persona(
                new_name, new_goal, new_task_scope, new_backstory, tools_list, tags_list
            ):
                st.success(f"✅ 角色 '{new_name}' 建立成功!")
                st.rerun()
            else:
                st.error("❌ 角色名稱已存在或建立失敗")
        else:
            st.error("❌ 請填寫所有必要欄位")

# =================== 智能參謀功能 ===================
st.markdown("---")
st.subheader("🤖 智能參謀系統")

with st.expander("需求分析與角色推薦"):
    requirement_input = st.text_area(
        "描述你的需求或專案", 
        placeholder="例如: 我要開發一個電商網站，需要包含用戶註冊、商品展示、購物車、付款功能...",
        height=100
    )
    
    if st.button("🔍 分析需求並推薦角色"):
        if requirement_input:
            persona_manager = PersonaManager()
            advisor = IntelligentAdvisor(persona_manager)
            
            with st.spinner("🤖 參謀正在分析你的需求..."):
                analysis = advisor.analyze_requirement(requirement_input)
            
            st.markdown("### 📊 分析結果")
            st.text_area("推薦理由", analysis['reasoning'], height=200)
            
            if analysis['recommended_personas']:
                st.markdown("### 🎯 推薦角色選擇")
                
                # 轉換為可選擇的格式
                recommended_names = [name for name, score in analysis['recommended_personas']]
                
                # 預設選擇前5個推薦角色
                default_selection = recommended_names[:5]
                
                # 讓用戶調整選擇
                selected_from_recommendation = st.multiselect(
                    "調整推薦的角色組合",
                    recommended_names,
                    default=default_selection,
                    help="可以增刪推薦的角色"
                )
                
                if st.button("💡 使用此角色組合"):
                    if selected_from_recommendation:
                        st.session_state['recommended_personas'] = selected_from_recommendation
                        st.success(f"✅ 已設定角色組合: {', '.join(selected_from_recommendation)}")
                        st.info("🔄 請重新整理頁面或重新選擇角色")
                    else:
                        st.warning("⚠️ 請至少選擇一個角色")
            else:
                st.warning("😕 無法找到合適的角色，建議新增自訂角色")
        else:
            st.error("❌ 請描述你的需求")

# =================== 角色管理功能 ===================
st.markdown("---")
st.subheader("📋 角色管理")

with st.expander("檢視與管理所有角色"):
    persona_manager = PersonaManager()
    all_personas = persona_manager.get_all_personas_with_details()
    
    if all_personas:
        for persona in all_personas:
            col1, col2 = st.columns([4, 1])
            
            with col1:
                st.write(f"**{persona['name']}** ({'系統' if persona['created_by'] == 'system' else '自訂'})")
                st.write(f"目標: {persona['goal'][:100]}...")
            
            with col2:
                if persona['created_by'] == 'user':  # 只能刪除自訂角色
                    if st.button(f"🗑️", key=f"delete_{persona['id']}"):
                        if persona_manager.delete_persona(persona['id']):
                            st.success(f"已刪除角色: {persona['name']}")
                            st.rerun()
    else:
        st.info("目前沒有角色資料")

# 在角色選擇部分加入推薦結果
if 'recommended_personas' in st.session_state:
    st.info(f"🤖 參謀推薦: {', '.join(st.session_state['recommended_personas'])}")
'''
    
    with open("streamlit_interface_patch.py", "w", encoding="utf-8") as f:
        f.write(patch_content)
    
    return True

def main():
    print("=" * 60)
    print("   進階角色管理功能開發")
    print("=" * 60)
    print()
    print("🎯 準備開發以下功能:")
    print("1. ➕ 手動新增自訂角色")
    print("2. 🤖 智能參謀系統 (需求分析與角色推薦)")
    print("3. 📋 角色管理與刪除")
    print("4. 🔗 Streamlit 界面整合")
    print()
    
    choice = input("是否要安裝這些進階功能? (y/N): ").strip().lower()
    
    if choice != 'y':
        print("安裝已取消")
        return
    
    print()
    print("正在建立進階功能...")
    
    try:
        # 初始化管理器
        persona_manager = PersonaManager()
        advisor = IntelligentAdvisor(persona_manager)
        
        # 建立界面補丁
        create_streamlit_interface_patch()
        
        print()
        print("=" * 60)
        print("✅ 進階角色管理功能開發完成！")
        print("=" * 60)
        print()
        print("🎉 新功能特色:")
        print("✅ 手動新增自訂角色 (名稱、目標、任務範疇、背景)")
        print("✅ 智能參謀分析 (關鍵字檢測、專案類型判斷)")
        print("✅ 自動角色推薦 (基於需求相關度評分)")
        print("✅ 角色管理界面 (檢視、刪除自訂角色)")
        print("✅ 推薦理由生成 (解釋推薦邏輯)")
        print()
        print("📝 建立的檔案:")
        print("- advanced_persona_features.py (核心功能)")
        print("- streamlit_interface_patch.py (界面補丁)")
        print()
        print("🔧 整合步驟:")
        print("1. 將 streamlit_interface_patch.py 的內容整合到 app.py")
        print("2. 在 app.py 頂部加入: from advanced_persona_features import PersonaManager, IntelligentAdvisor")
        print("3. 重新啟動應用程式")
        print()
        print("💡 使用範例:")
        print("需求: '開發一個社群媒體APP'")
        print("推薦: 產品經理、UI/UX設計師、前端開發師A、後端開發師A、QA測試工程師")
        
        # 測試功能
        print()
        test_choice = input("是否要測試智能參謀功能? (y/N): ").strip().lower()
        
        if test_choice == 'y':
            print()
            print("🧪 測試智能參謀...")
            
            test_requirements = [
                "我要開發一個電商網站",
                "建立一個資料分析平台", 
                "設計一個手機APP",
                "企業內部管理系統"
            ]
            
            for req in test_requirements:
                print(f"\n📋 測試需求: {req}")
                analysis = advisor.analyze_requirement(req)
                print(f"🎯 推薦角色: {[name for name, score in analysis['recommended_personas'][:3]]}")
        
    except Exception as e:
        print(f"❌ 開發失敗: {e}")
    
    input("按 Enter 鍵退出...")

if __name__ == "__main__":
    main()