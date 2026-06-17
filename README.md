# 小恐龙游戏 (Dino Game)

使用 Python + Pygame 开发的经典小恐龙跑酷游戏，灵感来源于 Chrome 浏览器的离线小游戏。

## 🚀 快速启动

### 方式一：一键启动（推荐）

#### macOS / Linux

```bash
# 添加执行权限（首次运行需要）
chmod +x start.sh

# 运行启动脚本
./start.sh
```

#### Windows

```cmd
# 双击 start.bat 或在命令行运行
start.bat
```

#### 启动脚本自动完成以下步骤

| 步骤 | macOS | Linux | Windows |
|------|-------|-------|---------|
| 检测 Python 版本 | ✅ | ✅ | ✅ |
| 安装 SDL2 系统依赖 | ✅ Homebrew | ✅ apt/dnf/pacman | ✅ 自动包含 |
| 安装 pygame-ce | ✅ | ✅ | ✅ |
| 启动游戏 | ✅ | ✅ | ✅ |

#### 版本兼容性

| Python 版本 | 支持状态 |
|-------------|----------|
| Python 3.8 - 3.12 | ✅ 完全支持 |
| Python 3.13 | ✅ 支持 |
| Python 3.14 | ✅ 支持（已验证） |

---

### 方式二：手动启动

```bash
# 安装依赖
pip install pygame-ce

# 运行游戏
python backend/main.py
```

---

## 🎮 游戏操作

| 按键 | 功能 |
|------|------|
| **空格键** | 开始游戏 / 跳跃 / 重新开始 |

---

## 📋 环境要求

| 要求 | 说明 |
|------|------|
| Python | 3.8 或更高版本 |
| 系统 | Windows / macOS / Linux |

## ❓ 常见问题

<details>
<summary><b>pygame 安装失败（Python 3.13+）</b></summary>

本项目使用 pygame-ce（社区版），对 Python 3.13/3.14 兼容性更好。启动脚本会自动安装，如需手动安装：

```bash
pip install pygame-ce
```

</details>

<details>
<summary><b>字体显示为方块或乱码</b></summary>

Linux 系统需安装中文字体：

```bash
# Ubuntu/Debian
sudo apt-get install fonts-noto-cjk

# Fedora
sudo dnf install google-noto-sans-cjk-fonts

# Arch
sudo pacman -S noto-fonts-cjk
```

Windows/macOS 系统自带中文字体，无需额外安装。
</details>

<details>
<summary><b>游戏运行卡顿</b></summary>

- 确保使用 Python 3.8+ 版本
- 关闭其他占用 CPU 的程序
- 检查是否有杀毒软件干扰

</details>

---

## 🎯 游戏特点

- 2D 黑白风格，简洁美观
- 8位像素风格小恐龙，经典 Chrome Dino 造型
- 难度递增：速度越来越快，障碍物越来越多

---

## 📁 项目结构

```
├── start.sh / start.bat    # 一键启动脚本
├── README.md               # 项目说明
└── backend/                # 游戏代码
    ├── requirements.txt    # Python 依赖
    ├── config.py           # 游戏配置
    ├── main.py             # 程序入口
    ├── game.py             # 游戏核心逻辑
    ├── dino.py             # 小恐龙类
    ├── obstacle.py         # 障碍物类
    ├── background.py       # 背景元素
    └── logger.py           # 日志模块
```

---

## 🛠️ 技术栈

- Python 3.8+（支持 Python 3.14）
- pygame-ce >= 2.5.0（社区版，兼容性更好）
