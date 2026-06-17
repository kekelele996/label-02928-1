#!/bin/bash

echo "========================================"
echo "   小恐龙游戏 - 启动脚本 (Unix)"
echo "========================================"
echo

# 检测操作系统
OS="$(uname -s)"
case "$OS" in
    Linux*)  PLATFORM="Linux";;
    Darwin*) PLATFORM="macOS";;
    *)       PLATFORM="Unknown";;
esac
echo "检测到系统: $PLATFORM"

# 检查 Python
if command -v python3 &> /dev/null; then
    PYTHON=python3
elif command -v python &> /dev/null; then
    PYTHON=python
else
    echo "[错误] 未找到 Python，请先安装 Python 3.8+"
    exit 1
fi

echo "[1/4] 检测到 Python:"
$PYTHON --version

# 安装系统依赖
echo
echo "[2/4] 检查系统依赖 (SDL2)..."

install_sdl2() {
    if [ "$PLATFORM" = "macOS" ]; then
        if command -v brew &> /dev/null; then
            echo "使用 Homebrew 安装 SDL2..."
            brew install sdl2 sdl2_image sdl2_mixer sdl2_ttf 2>/dev/null || true
        else
            echo "[警告] 未找到 Homebrew，请手动安装 SDL2"
            echo "安装 Homebrew: /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
        fi
    elif [ "$PLATFORM" = "Linux" ]; then
        if command -v apt-get &> /dev/null; then
            echo "使用 apt 安装 SDL2..."
            sudo apt-get update -qq
            sudo apt-get install -y -qq python3-dev libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev fonts-noto-cjk 2>/dev/null || true
        elif command -v dnf &> /dev/null; then
            echo "使用 dnf 安装 SDL2..."
            sudo dnf install -y SDL2-devel SDL2_image-devel SDL2_mixer-devel SDL2_ttf-devel google-noto-sans-cjk-fonts 2>/dev/null || true
        elif command -v pacman &> /dev/null; then
            echo "使用 pacman 安装 SDL2..."
            sudo pacman -S --noconfirm sdl2 sdl2_image sdl2_mixer sdl2_ttf noto-fonts-cjk 2>/dev/null || true
        else
            echo "[警告] 未识别的包管理器，请手动安装 SDL2"
        fi
    fi
}

install_sdl2
echo "系统依赖检查完成"

# 安装 Python 依赖
echo
echo "[3/4] 安装 Python 依赖..."

# 使用 pygame-ce（社区版），对新版 Python 兼容性更好
$PYTHON -m pip install pygame-ce -q
if [ $? -ne 0 ]; then
    echo "[错误] pygame-ce 安装失败"
    exit 1
fi
echo "依赖安装完成"

# 启动游戏
echo
echo "[4/4] 启动游戏..."
echo
$PYTHON backend/main.py
