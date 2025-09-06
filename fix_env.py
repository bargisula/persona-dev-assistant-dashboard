#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修正環境變數載入問題
"""

import os
from dotenv import load_dotenv

def check_env_file():
    """檢查 .env 檔案"""
    
    print("檢查環境變數設定...")
    print("=" * 40)
    
    # 檢查 .env 檔案是否存在
    if not os.path.exists(".env"):
        print("❌ .env 檔案不存在")
        return False
    
    print("✅ .env 檔案存在")
    
    # 讀取 .env 檔案內容
    with open(".env", "r", encoding="utf-8") as f:
        content = f.read()
    
    print("\n.env 檔案內容:")
    print("-" * 20)
    print(content)
    print("-" * 20)
    
    # 載入環境變數
    load_dotenv()
    
    # 檢查 GROQ_API_KEY
    groq_key = os.getenv("GROQ_API_KEY")
    
    print(f"\n讀取到的 GROQ_API_KEY: {groq_key}")
    
    if groq_key and groq_key != "your_groq_api_key_here":
        print("✅ GROQ_API_KEY 已正確設定")
        return True
    else:
        print("❌ GROQ_API_KEY 未正確設定")
        print("請確認 .env 檔案中的 GROQ_API_KEY 值")
        return False

def fix_app_py():
    """修正 app.py 以正確載入環境變數"""
    
    print("\n修正 app.py...")
    
    if not os.path.exists("app.py"):
        print("❌ app.py 不存在")
        return False
    
    # 讀取原始檔案
    with open("app.py", "r", encoding="utf-8") as f:
        content = f.read()
    
    # 檢查是否已經有 load_dotenv
    if "from dotenv import load_dotenv" in content and "load_dotenv()" in content:
        print("✅ app.py 已經有正確的環境變數載入代碼")
        return True
    
    # 修正 import 部分
    if "from dotenv import load_dotenv" not in content:
        # 在 import 區域加入 dotenv
        import_line = "import pandas as pd\nfrom groq import Groq"
        new_import = "import pandas as pd\nfrom groq import Groq\nfrom dotenv import load_dotenv"
        content = content.replace(import_line, new_import)
    
    # 在適當位置加入 load_dotenv()
    if "load_dotenv()" not in content:
        # 在頁面配置之前加入
        page_config_line = "st.set_page_config("
        if page_config_line in content:
            content = content.replace(
                page_config_line,
                "# 載入環境變數\nload_dotenv()\n\n" + page_config_line
            )
        else:
            # 如果找不到 set_page_config，在檔案開頭加入
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if line.strip() and not line.startswith('#') and not line.startswith('import') and not line.startswith('from'):
                    lines.insert(i, "# 載入環境變數")
                    lines.insert(i+1, "load_dotenv()")
                    lines.insert(i+2, "")
                    break
            content = '\n'.join(lines)
    
    # 備份原檔案
    with open("app_backup.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    # 寫入修正後的檔案
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    print("✅ app.py 已修正")
    print("✅ 原檔案已備份為 app_backup.py")
    return True

def test_groq_connection():
    """測試 Groq 連線"""
    
    print("\n測試 Groq API 連線...")
    
    # 載入環境變數
    load_dotenv()
    groq_key = os.getenv("GROQ_API_KEY")
    
    if not groq_key or groq_key == "your_groq_api_key_here":
        print("❌ 請先設定正確的 GROQ_API_KEY")
        return False
    
    try:
        from groq import Groq
        client = Groq(api_key=groq_key)
        
        # 簡單測試
        response = client.chat.completions.create(
            model="mixtral-8x7b-32768",
            messages=[{"role": "user", "content": "測試連線，請回答 OK"}],
            max_tokens=10
        )
        
        print("✅ Groq API 連線成功")
        print(f"測試回應: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ Groq API 連線失敗: {e}")
        return False

def main():
    """主程式"""
    
    print("=" * 50)
    print("   環境變數載入修正工具")
    print("=" * 50)
    
    # 檢查環境檔案
    if not check_env_file():
        print("\n請先正確設定 .env 檔案")
        print("格式應該是：")
        print("GROQ_API_KEY=你的實際API金鑰")
        input("按 Enter 鍵退出...")
        return
    
    # 修正 app.py
    if not fix_app_py():
        print("修正 app.py 失敗")
        input("按 Enter 鍵退出...")
        return
    
    # 測試連線
    if test_groq_connection():
        print("\n=" * 50)
        print("✅ 所有設定都正確！")
        print("現在可以啟動應用程式了：")
        print("python launch.py")
        print("或")
        print("launch.bat")
        print("=" * 50)
    else:
        print("\n=" * 50)
        print("⚠️  環境變數已修正，但 API 測試失敗")
        print("可能原因：")
        print("1. API Key 不正確")
        print("2. 網路連線問題")
        print("3. Groq 服務暫時不可用")
        print("=" * 50)
    
    input("按 Enter 鍵退出...")

if __name__ == "__main__":
    main()