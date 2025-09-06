#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多選角色功能補丁
"""

import os
import re

def patch_app_for_multi_persona():
    """修改 app.py 支援多選角色"""
    
    if not os.path.exists("app.py"):
        print("❌ app.py 不存在")
        return False
    
    # 讀取原檔案
    with open("app.py", "r", encoding="utf-8") as f:
        content = f.read()
    
    # 備份原檔案
    with open("app_single_persona.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    print("✅ 原檔案已備份為 app_single_persona.py")
    
    # 1. 修改角色選擇器 - 從 selectbox 改為 multiselect
    old_selector = '''selected_persona = st.selectbox(
            "選擇角色",
            persona_names,
            help="選擇一個角色來開始對話"
        )'''
    
    new_selector = '''selected_personas = st.multiselect(
            "選擇角色 (可多選)",
            persona_names,
            default=[persona_names[0]] if persona_names else [],
            help="選擇一個或多個角色來協作處理任務"
        )'''
    
    content = content.replace(old_selector, new_selector)
    
    # 2. 修改角色資訊顯示
    old_info_display = '''if selected_persona:
            persona_data = db_manager.get_persona_by_name(selected_persona)
            if persona_data:
                st.info(f"**目標：** {persona_data[2]}")  # goal
                st.info(f"**任務範疇：** {persona_data[3]}")  # task_scope
                
                with st.expander("背景資訊"):
                    st.write(persona_data[4])  # backstory'''
    
    new_info_display = '''if selected_personas:
            st.write(f"**已選擇 {len(selected_personas)} 個角色:**")
            
            for persona_name in selected_personas:
                persona_data = db_manager.get_persona_by_name(persona_name)
                if persona_data:
                    with st.expander(f"👤 {persona_name}"):
                        st.write(f"**目標：** {persona_data[2]}")
                        st.write(f"**任務範疇：** {persona_data[3]}")
                        st.write(f"**背景：** {persona_data[4]}")'''
    
    content = content.replace(old_info_display, new_info_display)
    
    # 3. 修改系統提示詞生成邏輯
    old_system_prompt = '''# 構建系統提示詞
            if selected_persona:
                persona_data = db_manager.get_persona_by_name(selected_persona)
                system_prompt = f"""
你是一位{selected_persona}。

目標：{persona_data[2]}
任務範疇：{persona_data[3]}
背景：{persona_data[4]}

請根據你的角色特性來回應用戶的問題，提供專業且實用的建議。
使用繁體中文回應。
"""
            else:
                system_prompt = "你是一位專業的助手，請提供有用的建議。"'''
    
    new_system_prompt = '''# 構建系統提示詞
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
                system_prompt = "你是一位專業的助手，請提供有用的建議。"'''
    
    content = content.replace(old_system_prompt, new_system_prompt)
    
    # 4. 修改對話儲存邏輯
    old_save_conversation = '''# 儲存對話
            st.session_state.messages.append({"role": "assistant", "content": response})
            db_manager.save_conversation(
                selected_persona or "未選擇",
                prompt,
                response,
                selected_model
            )'''
    
    new_save_conversation = '''# 儲存對話
            st.session_state.messages.append({"role": "assistant", "content": response})
            
            # 儲存對話 (多角色以逗號分隔)
            persona_str = ", ".join(selected_personas) if selected_personas else "未選擇"
            db_manager.save_conversation(
                persona_str,
                prompt,
                response,
                selected_model
            )'''
    
    content = content.replace(old_save_conversation, new_save_conversation)
    
    # 5. 修改變數名稱的其他引用
    content = content.replace("selected_persona", "selected_personas")
    
    # 但是要修復一些不應該被替換的地方
    content = content.replace("selected_personas or", "selected_personas if selected_personas else")
    
    # 寫入修改後的檔案
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    print("✅ app.py 已更新為多選角色模式")
    return True

def create_multi_persona_demo():
    """建立多角色協作示例"""
    
    demo_content = '''"""
多角色協作示例

當你選擇多個角色時，AI 會以團隊協作的方式回應：

示例問題：「我想開發一個電商網站，需要什麼建議？」

預期回應格式：
🔸 技術架構師 的建議：
- 建議使用微服務架構，前端採用 React，後端使用 Node.js 或 Python
- 資料庫可選擇 MongoDB 處理商品資料，Redis 處理快取
- 部署建議使用 Docker 容器化，AWS 或 GCP 雲端服務

🔸 商業策略師 的建議：
- 先進行市場調研，分析目標客群和競爭對手
- 制定清楚的商業模式：B2C、B2B 或平台模式
- 規劃 MVP 功能：商品展示、購物車、付款、會員系統

🔸 市場研究員 的建議：
- 分析目標市場規模和成長潛力
- 研究使用者購買行為和偏好
- 競品分析：功能比較、定價策略、使用者評價

🔸 專案管理者 的建議：
- 建議採用敏捷開發，分階段交付
- 建立開發時程：需求分析 2週、設計 2週、開發 8-12週、測試 2週
- 組建團隊：前端工程師、後端工程師、UI/UX 設計師、測試工程師

📋 綜合建議：
根據各專家建議，建議先進行 3-4週的市場調研和需求分析，確定商業模式後再開始技術開發。採用 MVP 方式先推出核心功能，再根據用戶反饋迭代改進。
"""

推薦角色組合：
- 「技術開發」：技術架構師 + 專案管理者
- 「商業策劃」：商業策略師 + 市場研究員
- 「內容創作」：內容撰寫人 + 創意總監
- 「法務合規」：法律顧問 + 專案管理者
- 「全方位」：技術架構師 + 商業策略師 + 市場研究員 + 專案管理者
'''
    
    with open("multi_persona_demo.txt", "w", encoding="utf-8") as f:
        f.write(demo_content)
    
    print("✅ 已建立 multi_persona_demo.txt 示例檔案")

def main():
    print("=" * 50)
    print("   多選角色功能補丁")
    print("=" * 50)
    print()
    
    if patch_app_for_multi_persona():
        create_multi_persona_demo()
        
        print()
        print("✅ 多選角色功能已成功安裝！")
        print()
        print("📋 新功能特色：")
        print("- 🎭 可同時選擇多個角色")
        print("- 👥 多角色協作回應")
        print("- 🔄 每個角色提供專業建議")
        print("- 📊 整合性解決方案")
        print("- 💾 對話記錄包含所有選擇的角色")
        print()
        print("🚀 重新啟動應用程式來體驗新功能：")
        print("python launch.py")
        print()
        print("💡 建議角色組合請參考 multi_persona_demo.txt")
        
    else:
        print("❌ 補丁安裝失敗")
    
    input("按 Enter 鍵退出...")

if __name__ == "__main__":
    main()