#!/usr/bin/env python3
# 使用虚拟环境: source venv/bin/activate && python get_mouse_position.py
# -*- coding: utf-8 -*-
"""
获取鼠标位置的辅助工具
用于确定要点击的坐标
"""

import pyautogui
import time
import platform
import datetime
import json
import os

def get_display_info():
    """获取显示器信息"""
    try:
        # 获取主屏幕尺寸
        screen_width, screen_height = pyautogui.size()
        
        # 尝试获取所有显示器信息（如果可用）
        try:
            import screeninfo
            monitors = screeninfo.get_monitors()
            return screen_width, screen_height, monitors
        except ImportError:
            # 如果没有screeninfo库，只返回基本信息
            return screen_width, screen_height, None
    except Exception as e:
        print(f"获取显示器信息时出错: {e}")
        return None, None, None

def print_display_info():
    """打印显示器配置信息"""
    screen_width, screen_height, monitors = get_display_info()
    
    print("=== 显示器配置信息 ===")
    print(f"主屏幕尺寸: {screen_width} x {screen_height}")
    print(f"操作系统: {platform.system()}")
    
    if monitors:
        print(f"检测到 {len(monitors)} 个显示器:")
        for i, monitor in enumerate(monitors, 1):
            print(f"  显示器 {i}: {monitor.width}x{monitor.height} at ({monitor.x}, {monitor.y})")
            if monitor.is_primary:
                print(f"    ^ 主显示器")
    else:
        print("无法获取详细显示器信息 (可选安装: pip install screeninfo)")
    
    # 测试坐标范围
    print("\n=== 坐标系统测试 ===")
    current_x, current_y = pyautogui.position()
    print(f"当前鼠标位置: ({current_x}, {current_y})")
    
    # 检查是否有负坐标（多显示器环境的标志）
    if current_x < 0 or current_y < 0:
        print("⚠️  检测到负坐标，你正在使用多显示器环境")
        print("   在多显示器环境下，坐标可能超出主屏幕范围")
    
    print("-" * 50)

def save_coordinate_to_log(x, y, click_type="left"):
    """保存坐标到日志文件"""
    log_file = "mouse_coordinates.json"
    
    # 创建坐标记录（确保坐标为整数）
    coordinate_record = {
        "timestamp": datetime.datetime.now().isoformat(),
        "x": int(x),
        "y": int(y),
        "click_type": click_type,
        "screen_region": get_screen_region(x, y)
    }
    
    # 读取现有日志
    coordinates_log = []
    if os.path.exists(log_file):
        try:
            with open(log_file, 'r', encoding='utf-8') as f:
                coordinates_log = json.load(f)
        except:
            coordinates_log = []
    
    # 添加新记录
    coordinates_log.append(coordinate_record)
    
    # 保存到文件
    with open(log_file, 'w', encoding='utf-8') as f:
        json.dump(coordinates_log, f, ensure_ascii=False, indent=2)
    
    return len(coordinates_log)

def get_screen_region(x, y):
    """获取坐标所在的屏幕区域描述"""
    screen_width, screen_height = pyautogui.size()
    
    region = []
    if x < 0:
        region.append("左侧显示器")
    elif x >= screen_width:
        region.append("右侧显示器")
    else:
        region.append("主显示器")
    
    if y < 0:
        region.append("上方显示器")
    elif y >= screen_height:
        region.append("下方显示器")
    
    return " ".join(region)

def monitor_mouse_position_with_click_logging():
    """监控鼠标位置并记录点击坐标"""
    print_display_info()
    
    print("鼠标位置监控器 + 点击记录器 (按Ctrl+C停止)")
    print("功能说明:")
    print("- 实时显示鼠标位置")
    print("- 点击鼠标时自动记录坐标到 mouse_coordinates.json")
    print("- 支持左键、右键、中键点击记录")
    print("提示: 负坐标表示鼠标在主屏幕左侧或上方的显示器上")
    print("-" * 60)
    
    try:
        import pynput
        from pynput import mouse
        
        # 点击事件处理器
        def on_click(x, y, button, pressed):
            if pressed:  # 只记录按下事件，避免重复
                click_type = str(button).split('.')[-1]  # 获取按键类型
                count = save_coordinate_to_log(x, y, click_type)
                region = get_screen_region(x, y)
                print(f"\n✓ 记录点击: ({int(x)}, {int(y)}) [{click_type}键] [{region}] - 总记录数: {count}")
                print(f"当前鼠标位置: X={int(x):5d}, Y={int(y):5d} [{region}]                    ", end="", flush=True)
        
        # 启动鼠标监听器
        mouse_listener = mouse.Listener(on_click=on_click)
        mouse_listener.start()
        
        print("鼠标点击监听器已启动...")
        
        last_x, last_y = None, None
        while True:
            x, y = pyautogui.position()
            
            # 只在位置改变时更新显示，减少闪烁
            if x != last_x or y != last_y:
                region = get_screen_region(x, y)
                print(f"\r当前鼠标位置: X={int(x):5d}, Y={int(y):5d} [{region}]                    ", end="", flush=True)
                last_x, last_y = x, y
            
            time.sleep(0.05)
            
    except ImportError:
        print("⚠️  未安装pynput库，无法监听鼠标点击事件")
        print("正在使用基础模式...")
        monitor_mouse_position_basic()
    except KeyboardInterrupt:
        print("\n监控结束")
        if 'mouse_listener' in locals():
            mouse_listener.stop()
        
        # 显示日志文件信息
        if os.path.exists("mouse_coordinates.json"):
            with open("mouse_coordinates.json", 'r', encoding='utf-8') as f:
                coordinates_log = json.load(f)
            print(f"已保存 {len(coordinates_log)} 个坐标记录到 mouse_coordinates.json")
            print("你可以查看该文件获取所有记录的坐标")

def monitor_mouse_position_basic():
    """基础鼠标位置监控（无点击记录）"""
    print("基础鼠标位置监控器")
    print("将鼠标移动到目标位置，手动记录显示的坐标")
    print("按 's' + Enter 保存当前坐标，按 Ctrl+C 停止")
    print("-" * 50)
    
    try:
        last_x, last_y = None, None
        while True:
            x, y = pyautogui.position()
            
            if x != last_x or y != last_y:
                region = get_screen_region(x, y)
                print(f"\r当前鼠标位置: X={int(x):5d}, Y={int(y):5d} [{region}] (按's'保存)                    ", end="", flush=True)
                last_x, last_y = x, y
            
            time.sleep(0.05)
            
    except KeyboardInterrupt:
        print("\n监控结束")

def monitor_mouse_position():
    """主监控函数 - 选择监控模式"""
    print("选择监控模式:")
    print("1. 智能模式 - 自动记录鼠标点击坐标 (推荐)")
    print("2. 基础模式 - 仅显示鼠标位置")
    
    try:
        choice = input("请选择模式 (1-2, 默认1): ").strip() or "1"
        
        if choice == "1":
            monitor_mouse_position_with_click_logging()
        else:
            monitor_mouse_position_basic()
            
    except KeyboardInterrupt:
        print("\n程序退出")

if __name__ == "__main__":
    monitor_mouse_position()