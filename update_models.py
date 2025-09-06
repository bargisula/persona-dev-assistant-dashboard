#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
更新 Groq 可用模型列表
"""

import os
from dotenv import load_dotenv

def get_current_groq_models():
    """取得目前可用的 Groq 模型"""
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

def update_app_models():
    """更新 app.py 中的模型列表"""
    
    if not os.path.exists("app.py"):
        print("❌ app.py 不存在")
        return False
    
    # 讀取檔案
    with open("app.py", "r", encoding="utf-8") as f:
        content = f.read()
    
    # 舊的模型列表
    old_models = '''return [
            "mixtral-8x7b-32768",
            "llama3-70b-8192",
            "llama3-8b-8192",
            "gemma2-9b-it",
            "gemma-7b-it"
        ]'''
    
    # 新的模型列表
    new_models = '''return [
            "llama-3.1-8b-instant",
            "llama-3.1-70b-versatile", 
            "llama-3.1-405b-reasoning",
            "mixtral-8x7b-32768",
            "gemma2-9b-it",
            "gemma-7b-it",
            "llama3-groq-70b-8192-tool-use-preview",
            "llama3-groq-8b-8192-tool-use-preview"
        ]'''
    
    # 替換模型列表
    if old_models in content:
        content = content.replace(old_models, new_models)
        print("✅ 已更新模型列表")
    else:
        # 如果找不到確切匹配，嘗試替換 get_available_models 方法
        old_method = '''def get_available_models(self):
        """取得可用的模型清單"""
        return [
            "mixtral-8x7b-32768",
            "llama3-70b-8192",
            "llama3-8b-8192",
            "gemma2-9b-it",
            "gemma-7b-it"
        ]'''
        
        new_method = '''def get_available_models(self):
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
        ]'''
        
        if old_method in content:
            content = content.replace(old_method, new_method)
            print("✅ 已更新 get_available_models 方法")
        else:
            print("⚠️  無法自動更新，請手動修改")
            return False
    
    # 更新預設模型
    content = content.replace(
        'model="mixtral-8x7b-32768"',
        'model="llama-3.1-8b-instant"'
    )
    
    content = content.replace(
        '"default_model": "mixtral-8x7b-32768"',
        '"default_model": "llama-3.1-8b-instant"'
    )
    
    # 備份並寫入
    with open("app_old.py", "w", encoding="utf-8") as f:
        f.write(open("app.py", "r", encoding="utf-8").read())
    
    with open("app.py", "w", encoding="utf-8") as f:
        f.write(content)
    
    print("✅ app.py 已更新")
    print("✅ 原檔案已備份為 app_old.py")
    return True

def test_new_model():
    """測試新模型"""
    
    print("\n測試新模型...")
    load_dotenv()
    groq_key = os.getenv("GROQ_API_KEY")
    
    if not groq_key:
        print("❌ 請設定 GROQ_API_KEY")
        return False
    
    try:
        from groq import Groq
        client = Groq(api_key=groq_key)
        
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": "說聲 Hello"}],
            max_tokens=20
        )
        
        print("✅ 新模型測試成功")
        print(f"回應: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {e}")
        return False

def main():
    print("=" * 50)
    print("   更新 Groq 模型列表")
    print("=" * 50)
    
    print("目前可用的模型:")
    for model in get_current_groq_models():
        print(f"  - {model}")
    print()
    
    if update_app_models():
        if test_new_model():
            print("\n✅ 模型更新完成！現在可以重新啟動應用程式")
            print("python launch.py")
        else:
            print("\n⚠️  模型已更新但測試失敗，請檢查網路連線")
    else:
        print("\n❌ 自動更新失敗，請手動修改 app.py")
    
    input("按 Enter 鍵退出...")

if __name__ == "__main__":
    main()