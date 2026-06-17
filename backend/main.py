"""
小恐龙游戏 - Python Pygame 版本
经典 Chrome 断网小恐龙游戏复刻

运行方式:
1. 安装依赖: pip install -r requirements.txt
2. 运行游戏: python main.py

操作说明:
- 空格键: 开始游戏 / 跳跃 / 重新开始
"""

import sys

try:
    import pygame
except ImportError:
    print("错误: 未安装 pygame 模块")
    print("请运行: pip install pygame")
    sys.exit(1)

from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from game import Game
from logger import logger


def init_pygame() -> pygame.Surface:
    """
    初始化 Pygame
    
    Returns:
        游戏屏幕表面
    
    Raises:
        RuntimeError: Pygame 初始化失败
    """
    try:
        pygame.init()
        # 使用硬件加速和双缓冲
        screen = pygame.display.set_mode(
            (SCREEN_WIDTH, SCREEN_HEIGHT),
            pygame.DOUBLEBUF | pygame.HWSURFACE
        )
        pygame.display.set_caption("小恐龙游戏")
        # 隐藏鼠标
        pygame.mouse.set_visible(False)
        logger.info(f"Pygame 初始化成功 - 版本: {pygame.version.ver}")
        return screen
    except pygame.error as e:
        logger.error(f"Pygame 初始化失败: {e}")
        raise RuntimeError(f"无法初始化 Pygame: {e}")


def main():
    """主函数"""
    logger.info("小恐龙游戏启动")
    
    try:
        screen = init_pygame()
        clock = pygame.time.Clock()
        game = Game()
        
        running = True
        while running:
            # 批量处理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    game.handle_event(event)
            
            game.update()
            game.draw(screen)
            pygame.display.flip()
            clock.tick(FPS)
        
    except Exception as e:
        logger.error(f"游戏运行出错: {e}")
        raise
    finally:
        pygame.quit()
        logger.info("游戏已退出")


if __name__ == "__main__":
    main()
