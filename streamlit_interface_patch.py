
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
