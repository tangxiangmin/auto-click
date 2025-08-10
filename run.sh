#!/bin/bash
# 自动鼠标点击工具启动脚本

echo "=== 自动鼠标点击工具 ==="
echo "请选择要运行的脚本:"
echo "1. 简单点击脚本 (simple_click.py)"
echo "2. 鼠标位置监控器 + 点击记录 (get_mouse_position.py)"
echo ""

read -p "请输入选择 (1-2): " choice

case $choice in
    1)
        echo "启动简单点击脚本..."
        source venv/bin/activate && python src/simple_click.py
        ;;
    2)
        echo "启动鼠标位置监控器 + 点击记录..."
        source venv/bin/activate && python src/get_mouse_position.py
        ;;
    *)
        echo "无效选择"
        ;;
esac