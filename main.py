#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Auto Mouse Clicker - 主入口脚本
提供统一的命令行界面来访问所有功能
"""

import sys
import os
import subprocess

def show_menu():
    """显示主菜单"""
    print("🖱️  Auto Mouse Clicker")
    print("=" * 40)
    print("请选择要运行的功能:")
    print("1. 自动点击工具 (simple_click.py)")
    print("2. 坐标监控器 (get_mouse_position.py)")
    print("0. 退出")
    print("=" * 40)

def run_script(script_name):
    """运行指定的脚本"""
    script_path = os.path.join("src", script_name)
    if not os.path.exists(script_path):
        print(f"❌ 错误: 找不到脚本 {script_path}")
        return False
    
    try:
        subprocess.run([sys.executable, script_path], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 脚本执行失败: {e}")
        return False
    except KeyboardInterrupt:
        print("\n⚠️  用户中断操作")
        return True

def main():
    """主函数"""
    while True:
        try:
            show_menu()
            choice = input("请输入选择 (0-2): ").strip()
            
            if choice == "0":
                print("👋 再见!")
                break
            elif choice == "1":
                print("🚀 启动自动点击工具...")
                run_script("simple_click.py")
            elif choice == "2":
                print("🚀 启动坐标监控器...")
                run_script("get_mouse_position.py")
            else:
                print("❌ 无效选择，请重新输入")
            
            print()  # 空行分隔
            
        except KeyboardInterrupt:
            print("\n👋 再见!")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    main()