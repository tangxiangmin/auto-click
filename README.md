# 🖱️ Auto Mouse Clicker

一个功能强大的Python自动鼠标点击工具，专为macOS多显示器环境设计，支持应用窗口管理和智能状态恢复。

> 这是一个通过Kiro + Claude Sonnet 4.0 自动实现的项目，包括这个README.md文件，除了这一行备注之外，相关开发记录移步我的博客：[一个AI独立完成的游戏自动化脚本](https://www.shymean.com/article/一个AI独立完成的游戏自动化脚本)

## ✨ 主要特性

- 🎯 **精确点击控制** - 支持单次点击和定时循环点击
- 🖥️ **多显示器支持** - 完美处理负坐标和跨屏幕操作
- 📱 **应用窗口管理** - 自动激活目标应用并恢复用户焦点
- 📍 **智能坐标记录** - 自动记录鼠标点击位置到日志文件
- 🔄 **状态恢复** - 点击后自动恢复鼠标位置和应用焦点
- 🛡️ **安全机制** - 紧急停止和异常处理保护

## 🚀 快速开始

### 环境要求

- macOS 系统
- Python 3.7+
- 辅助功能权限（用于应用控制）

### 安装步骤

1. **克隆项目**
   ```bash
   git clone https://github.com/your-username/auto-mouse-clicker.git
   cd auto-mouse-clicker
   ```

2. **创建虚拟环境**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **安装依赖**
   ```bash
   pip install pyautogui pynput psutil
   ```

4. **运行工具**
   ```bash
   # 方法1: 使用Python入口脚本（推荐）
   source venv/bin/activate
   python main.py
   
   # 方法2: 使用Shell启动脚本
   ./run.sh
   
   # 方法3: 直接运行源码
   source venv/bin/activate
   python src/simple_click.py
   ```

## 📋 核心功能

### 1. 自动点击工具 (`src/simple_click.py`)

主要的点击工具，支持三种模式：

- **单次点击** - 点击指定坐标一次
- **循环点击** - 每5分钟自动点击一次
- **自定义间隔** - 自定义点击间隔时间

**特色功能：**
- ✅ 应用窗口自动激活
- ✅ 点击后恢复用户应用焦点
- ✅ 鼠标位置智能恢复
- ✅ 详细的操作日志

### 2. 坐标监控器 (`src/get_mouse_position.py`)

实时监控鼠标位置并记录点击坐标：

- **智能模式** - 自动记录鼠标点击到日志文件
- **基础模式** - 仅显示鼠标位置
- **多显示器识别** - 显示坐标所在的屏幕区域
- **点击类型记录** - 支持左键、右键、中键记录

## 🖥️ 多显示器支持

完美支持多显示器环境：

| 坐标类型 | 说明 | 示例 |
|---------|------|------|
| 负X坐标 | 左侧显示器 | `(-1920, 540)` |
| 负Y坐标 | 上方显示器 | `(960, -540)` |
| 超出范围 | 右侧/下方显示器 | `(2880, 1080)` |

## 📖 使用示例

### 获取目标坐标

```bash
# 启动坐标监控器
./run.sh
# 选择选项 2

# 将鼠标移动到目标位置并点击
# 坐标会自动记录到 mouse_coordinates.json
```

### 定时自动点击

```bash
# 启动点击工具
./run.sh
# 选择选项 1

# 选择是否激活特定应用 (y/N): y
# 选择目标应用
# 输入坐标
# 选择循环点击模式
```

## 🛡️ 安全机制

- **紧急停止** - 将鼠标快速移到屏幕左上角立即停止
- **键盘中断** - 支持 `Ctrl+C` 优雅退出
- **状态恢复** - 异常退出时自动恢复鼠标和应用状态
- **权限检查** - 自动检测和提示所需权限

## 📁 项目结构

```
auto-mouse-clicker/
├── src/                     # 源码目录
│   ├── __init__.py         # Python包初始化
│   ├── simple_click.py     # 主要点击工具
│   └── get_mouse_position.py # 坐标监控器
├── main.py                  # Python主入口脚本
├── run.sh                   # Shell启动脚本
├── requirements.txt         # 依赖列表
├── mouse_coordinates.json   # 坐标记录日志
├── README.md               # 项目说明
├── LICENSE                 # 开源许可证
├── doc.md                  # 开发记录
└── venv/                   # Python虚拟环境
```

## ⚙️ 配置说明

### macOS权限设置

1. **系统偏好设置** → **安全性与隐私** → **隐私**
2. 选择 **辅助功能**
3. 添加 **Terminal** 或你使用的终端应用
4. 确保权限已启用

### 自定义配置

可以通过修改脚本中的以下参数进行自定义：

```python
# 点击间隔（分钟）
interval_minutes = 5

# 安全延迟（秒）
pyautogui.PAUSE = 0.1

# 应用激活等待时间（秒）
activation_delay = 1
```

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## ⚠️ 免责声明

本工具仅供学习和个人使用。请遵守相关法律法规，不要用于任何违法或不当用途。使用本工具造成的任何后果由用户自行承担。

## 🙏 致谢

- [PyAutoGUI](https://github.com/asweigart/pyautogui) - 鼠标和键盘控制
- [pynput](https://github.com/moses-palmer/pynput) - 输入事件监听
- [psutil](https://github.com/giampaolo/psutil) - 系统进程管理

---

如果这个项目对你有帮助，请给个 ⭐ Star 支持一下！