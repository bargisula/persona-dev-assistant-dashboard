#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自動整合進階功能到主程式
"""

import os
import re

def integrate_advanced_features():
    """自動整合進階功能到 app.py"""
    
    if not os.path.exists("app.py"):
        print("❌ app.py 不存在")
        return False
    
    # 讀取原檔案
    with open("app.py", "r", encoding="utf-8") as f:
        content = f.read()
    
    # 備份原檔案
    with open("app_before_advanced.py", "w", encoding="utf-8") as f:
        f.write(content)
    print("✅ 原檔案已備份為 app_before_advanced.py")
    
    # 1. 加入導入語句
    import_section = '''import streamlit as st
import json
import os
import sqlite3
from datetime import datetime
from typing import Dict, List, Any
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

# 導入進階功能
from advanced_persona_features import PersonaManager, IntelligentAdvisor

# 載入環境變數
load_dotenv()'''
    
    # 替換導入部分
    old_import_pattern = r'import streamlit as st.*?load_dotenv\(\)'
    content = re.sub(old_import_pattern, import_section, content, flags=re.DOTALL)
    
    # 2. 在側邊欄加入進階功能界面
    advanced_sidebar_content = '''
        # API 金鑰檢查
        if groq_client.api_key:
            st.success("✅ Groq API 已連接")
        else:
            st.error("❌ 請設定 GROQ_API_KEY 環境變數")
        
        # =================== 智能參謀功能 ===================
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
                if st.button("🔍