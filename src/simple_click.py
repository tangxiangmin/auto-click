#!/usr/bin/env python3
# 使用虚拟环境: source venv/bin/activate && python simple_click.py
# -*- coding: utf-8 -*-
"""
简单的鼠标点击脚本
支持单次点击和循环点击功能
"""

import pyautogui
import time
import datetime
import subprocess

# 设置安全选项
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

def get_running_applications():
    """获取当前运行的应用列表"""
    try:
        cmd = ['osascript', '-e', 'tell application "System Events" to get name of every process whose background only is false']
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            apps_str = result.stdout.strip()
            apps = [app.strip().strip('"') for app in apps_str.split(',')]
            # 过滤掉系统应用
            filtered_apps = []
            system_apps = ['Finder', 'System Events', 'WindowServer', 'loginwindow', 'Dock']
            
            for app in apps:
                if app not in system_apps and not app.startswith('com.'):
                    filtered_apps.append(app)
            return filtered_apps
        else:
            return []
    except Exception as e:
        print(f"获取应用列表出错: {e}")
        return []

def get_active_application():
    """获取当前激活的应用"""
    try:
        cmd = ['osascript', '-e', 'tell application "System Events" to get name of first process whose frontmost is true']
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            return result.stdout.strip().strip('"')
        else:
            return None
    except Exception as e:
        print(f"获取当前应用出错: {e}")
        return None

def activate_application(app_name):
    """激活指定应用"""
    try:
        cmd = ['osascript', '-e', f'tell application "{app_name}" to activate']
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✓ 成功激活应用: {app_name}")
            time.sleep(1)  # 等待应用激活
            return True
        else:
            print(f"✗ 激活应用失败: {app_name}")
            return False
    except Exception as e:
        print(f"激活应用出错: {e}")
        return False

def select_target_application():
    """选择目标应用"""
    print("正在获取运行中的应用...")
    apps = get_running_applications()
    
    if not apps:
        print("未找到运行中的应用")
        return None
    
    print(f"\n找到 {len(apps)} 个应用:")
    for i, app in enumerate(apps, 1):
        print(f"{i:2d}. {app}")
    
    try:
        choice = input(f"\n请选择目标应用 (1-{len(apps)}) 或直接输入应用名称: ").strip()
        
        # 尝试解析为数字
        try:
            index = int(choice) - 1
            if 0 <= index < len(apps):
                return apps[index]
        except ValueError:
            pass
        
        # 尝试按名称查找
        choice_lower = choice.lower()
        for app in apps:
            if choice_lower in app.lower():
                return app
        
        print("未找到匹配的应用")
        return None
        
    except KeyboardInterrupt:
        print("\n操作取消")
        return None


def click_at(x, y, delay=5, app_name=None, restore_position=True):
    """在指定坐标点击鼠标"""
    screen_width, screen_height = pyautogui.size()
    
    # 记录当前鼠标位置和激活的应用
    original_x, original_y = pyautogui.position()
    original_app = get_active_application()
    print(f"记录当前鼠标位置: ({original_x}, {original_y})")
    if original_app:
        print(f"记录当前激活应用: {original_app}")
    
    # 判断坐标位置
    region_info = ""
    if x < 0:
        region_info += " [左侧显示器]"
    elif x >= screen_width:
        region_info += " [右侧显示器]"
    else:
        region_info += " [主显示器]"
    
    if y < 0:
        region_info += " [上方显示器]"
    elif y >= screen_height:
        region_info += " [下方显示器]"
    
    print(f"将在{delay}秒后点击坐标 ({x}, {y}){region_info}")
    
    # 倒计时
    for i in range(delay, 0, -1):
        print(f"倒计时: {i}秒...", end="\r")
        time.sleep(1)
    
    try:
        # 如果指定了应用名称，先激活应用
        if app_name:
            activate_application(app_name)
        
        # 执行点击
        pyautogui.click(x, y)
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"[{current_time}] 点击完成! ({x}, {y})                    ")
        
        # 恢复鼠标位置
        if restore_position:
            time.sleep(0.2)  # 稍长延迟确保点击完成
            pyautogui.moveTo(original_x, original_y)
            print(f"鼠标已恢复到原位置: ({original_x}, {original_y})")
        
        # 恢复原来的应用焦点
        if app_name and original_app and original_app != app_name:
            time.sleep(0.3)  # 稍等一下确保点击操作完成
            activate_application(original_app)
            print(f"应用焦点已恢复到: {original_app}")
        
        return True
    except Exception as e:
        print(f"点击失败: {e}")
        print("提示: 请确保坐标在可访问的显示器范围内")
        return False

def click_at_immediate(x, y, app_name=None, restore_position=True):
    """立即点击指定坐标（无延迟）"""
    try:
        # 记录当前鼠标位置和激活的应用
        original_x, original_y = pyautogui.position()
        original_app = get_active_application()
        
        # 如果指定了应用名称，先激活应用
        if app_name:
            activate_application(app_name)
        
        # 执行点击
        pyautogui.click(x, y)
        
        # 恢复鼠标位置
        if restore_position:
            time.sleep(0.1)  # 短暂延迟确保点击完成
            pyautogui.moveTo(original_x, original_y)
            print(f"  鼠标已恢复到原位置: ({original_x}, {original_y})")
        
        # 恢复原来的应用焦点
        if app_name and original_app and original_app != app_name:
            time.sleep(0.2)  # 稍等一下确保点击操作完成
            activate_application(original_app)
            print(f"  应用焦点已恢复到: {original_app}")
        
        return True
    except Exception as e:
        print(f"点击失败: {e}")
        return False

def click_loop(x, y, interval_minutes=5, app_name=None):
    """循环点击指定坐标"""
    screen_width, screen_height = pyautogui.size()
    
    print("=== 循环点击模式 ===")
    print(f"主屏幕尺寸: {screen_width} x {screen_height}")
    
    # 判断坐标位置
    region_info = ""
    if x < 0:
        region_info += " [左侧显示器]"
    elif x >= screen_width:
        region_info += " [右侧显示器]"
    else:
        region_info += " [主显示器]"
    
    if y < 0:
        region_info += " [上方显示器]"
    elif y >= screen_height:
        region_info += " [下方显示器]"
    
    print(f"目标坐标: ({x}, {y}){region_info}")
    if app_name:
        print(f"目标应用: {app_name}")
    print(f"点击间隔: {interval_minutes} 分钟")
    print("功能: 每次点击后自动恢复鼠标位置和应用焦点")
    print("安全提示: 将鼠标快速移到屏幕左上角可停止程序")
    print("-" * 50)
    
    # 记录初始鼠标位置和应用
    initial_x, initial_y = pyautogui.position()
    initial_app = get_active_application()
    print(f"记录初始鼠标位置: ({initial_x}, {initial_y})")
    if initial_app:
        print(f"记录初始激活应用: {initial_app}")
    
    # 首次点击前的准备时间
    print("程序将在5秒后开始首次点击...")
    for i in range(5, 0, -1):
        print(f"准备时间: {i}秒...", end="\r")
        time.sleep(1)
    
    click_count = 0
    start_time = datetime.datetime.now()
    
    try:
        while True:
            click_count += 1
            current_time = datetime.datetime.now()
            
            print(f"\n第 {click_count} 次点击 - {current_time.strftime('%Y-%m-%d %H:%M:%S')}")
            
            # 记录点击前的鼠标位置
            pre_click_x, pre_click_y = pyautogui.position()
            print(f"  点击前鼠标位置: ({pre_click_x}, {pre_click_y})")
            
            # 执行点击（会自动恢复位置）
            success = click_at_immediate(x, y, app_name, restore_position=True)
            
            if success:
                print(f"✓ 点击成功")
            else:
                print(f"✗ 点击失败")
            
            # 计算下次点击时间
            next_click_time = current_time + datetime.timedelta(minutes=interval_minutes)
            print(f"下次点击时间: {next_click_time.strftime('%H:%M:%S')}")
            
            # 等待间隔时间
            interval_seconds = interval_minutes * 60
            print(f"等待 {interval_minutes} 分钟...")
            
            # 分段显示倒计时，每30秒显示一次
            remaining_seconds = interval_seconds
            while remaining_seconds > 0:
                minutes_left = remaining_seconds // 60
                seconds_left = remaining_seconds % 60
                print(f"\r剩余时间: {minutes_left:02d}:{seconds_left:02d}    ", end="", flush=True)
                
                sleep_time = min(30, remaining_seconds)
                time.sleep(sleep_time)
                remaining_seconds -= sleep_time
                
    except KeyboardInterrupt:
        end_time = datetime.datetime.now()
        duration = end_time - start_time
        
        # 程序结束时恢复到初始状态
        print(f"\n\n程序被用户停止")
        print(f"恢复鼠标到初始位置: ({initial_x}, {initial_y})")
        pyautogui.moveTo(initial_x, initial_y)
        
        # 恢复初始应用焦点
        if initial_app:
            time.sleep(0.5)
            activate_application(initial_app)
            print(f"应用焦点已恢复到: {initial_app}")
        
        print(f"运行时间: {duration}")
        print(f"总点击次数: {click_count}")
        print("程序结束")
    except Exception as e:
        print(f"\n程序出现错误: {e}")
        # 出错时也尝试恢复鼠标位置和应用焦点
        try:
            pyautogui.moveTo(initial_x, initial_y)
            print(f"已恢复鼠标到初始位置: ({initial_x}, {initial_y})")
            if initial_app:
                activate_application(initial_app)
                print(f"应用焦点已恢复到: {initial_app}")
        except:
            pass

def main():
    """主函数"""
    print("=== 简单鼠标点击工具 ===")
    print("选择运行模式:")
    print("1. 单次点击")
    print("2. 循环点击（每5分钟一次）")
    print("3. 自定义间隔循环点击")
    
    try:
        mode = input("请选择模式 (1-3): ").strip()
        
        # 询问是否需要激活特定应用
        need_app = input("\n是否需要激活特定应用? (y/N): ").strip().lower()
        app_name = None
        
        if need_app == 'y':
            app_name = select_target_application()
            if not app_name:
                print("未选择应用，将直接点击坐标")
        
        # 获取坐标
        # print("\n请输入目标坐标:")
        x_coordinate = float(input("X坐标: "))
        y_coordinate = float(input("Y坐标: "))

        # x_coordinate = 1100
        # y_coordinate = 531
        
        if mode == "1":
            # 单次点击
            click_at(x_coordinate, y_coordinate, app_name=app_name)
            
        elif mode == "2":
            # 每5分钟循环点击
            click_loop(x_coordinate, y_coordinate, 5, app_name)
            
        elif mode == "3":
            # 自定义间隔循环点击
            interval = int(input("请输入点击间隔（分钟）: "))
            click_loop(x_coordinate, y_coordinate, interval, app_name)
            
        else:
            print("无效选择")
            
    except ValueError:
        print("输入格式错误")
    except KeyboardInterrupt:
        print("\n程序被用户中断")

# 示例用法
if __name__ == "__main__":
    main()