"""
游戏核心模块
管理游戏状态、逻辑和渲染
"""

import pygame
import random
from typing import List

from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, GRAY, GROUND_Y,
    INITIAL_GAME_SPEED, INITIAL_OBSTACLE_FREQUENCY,
    SPEED_INCREMENT, DIFFICULTY_SCORE_INTERVAL,
    SPEED_BOOST, FREQUENCY_BOOST, MAX_OBSTACLE_FREQUENCY,
    MIN_OBSTACLE_HEIGHT, OBSTACLE_WIDTH_MIN, OBSTACLE_WIDTH_MAX,
    NEWBIE_SCORE_THRESHOLD, NEWBIE_MIN_DISTANCE,
    CLOUD_COUNT, MOUNTAIN_COUNT, DINO_JUMP_FORCE, DINO_GRAVITY
)
from dino import Dino
from obstacle import Obstacle
from background import Cloud, Mountain
from logger import logger


class Game:
    """游戏主类"""
    
    # 游戏状态常量
    STATE_WAITING = "waiting"
    STATE_PLAYING = "playing"
    STATE_GAMEOVER = "gameover"
    
    def __init__(self):
        """初始化游戏"""
        self._init_fonts()
        self._init_ground()
        self.reset()
        logger.info("游戏初始化完成")
    
    def _init_ground(self):
        """预渲染地面"""
        self._ground_surface = pygame.Surface((SCREEN_WIDTH, 2))
        self._ground_surface.fill(GRAY)
    
    def _init_fonts(self):
        """初始化字体"""
        import sys
        import os
        
        self.font = None
        self.small_font = None
        
        # Windows 优先直接加载字体文件（更可靠）
        if sys.platform == 'win32':
            windir = os.environ.get('WINDIR', 'C:\\Windows')
            font_paths = [
                os.path.join(windir, 'Fonts', 'msyh.ttc'),      # 微软雅黑
                os.path.join(windir, 'Fonts', 'msyhbd.ttc'),    # 微软雅黑粗体
                os.path.join(windir, 'Fonts', 'simhei.ttf'),    # 黑体
                os.path.join(windir, 'Fonts', 'simsun.ttc'),    # 宋体
                os.path.join(windir, 'Fonts', 'STKAITI.TTF'),   # 华文楷体
            ]
            for font_path in font_paths:
                if os.path.exists(font_path):
                    try:
                        self.font = pygame.font.Font(font_path, 28)
                        self.small_font = pygame.font.Font(font_path, 20)
                        logger.info(f"使用字体文件: {font_path}")
                        break
                    except Exception:
                        continue
        
        # macOS 直接加载字体文件
        elif sys.platform == 'darwin':
            font_paths = [
                '/System/Library/Fonts/STHeiti Light.ttc',
                '/System/Library/Fonts/PingFang.ttc',
                '/Library/Fonts/Arial Unicode.ttf',
            ]
            for font_path in font_paths:
                if os.path.exists(font_path):
                    try:
                        self.font = pygame.font.Font(font_path, 28)
                        self.small_font = pygame.font.Font(font_path, 20)
                        logger.info(f"使用字体文件: {font_path}")
                        break
                    except Exception:
                        continue
        
        # Linux 直接加载字体文件
        else:
            font_paths = [
                '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',
                '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
                '/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc',
                '/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf',
            ]
            for font_path in font_paths:
                if os.path.exists(font_path):
                    try:
                        self.font = pygame.font.Font(font_path, 28)
                        self.small_font = pygame.font.Font(font_path, 20)
                        logger.info(f"使用字体文件: {font_path}")
                        break
                    except Exception:
                        continue
        
        # 备选：尝试 SysFont
        if self.font is None:
            sysfont_names = ['microsoftyahei', 'simhei', 'simsun', 'pingfang', 'notosanscjk']
            for name in sysfont_names:
                try:
                    test_font = pygame.font.SysFont(name, 28)
                    test_surface = test_font.render("测试", True, (0, 0, 0))
                    if test_surface.get_width() > 20:
                        self.font = test_font
                        self.small_font = pygame.font.SysFont(name, 20)
                        logger.info(f"使用系统字体: {name}")
                        break
                except Exception:
                    continue
        
        # 最后备选：默认字体
        if self.font is None:
            logger.warning("无法加载中文字体，使用默认字体")
            self.font = pygame.font.Font(None, 36)
            self.small_font = pygame.font.Font(None, 24)
        
        # 预渲染静态文本
        self._cache_static_texts()
    
    def _cache_static_texts(self):
        """预渲染静态文本"""
        self._cached_texts = {
            'title': self.font.render("小恐龙游戏", True, GRAY),
            'start_hint': self.small_font.render("按空格键开始游戏", True, GRAY),
            'jump_hint': self.small_font.render("按空格键跳跃躲避障碍物", True, GRAY),
            'gameover': self.font.render("游戏结束", True, GRAY),
            'restart_hint': self.small_font.render("按空格键重新开始", True, GRAY),
        }
        self._last_score = -1
        self._cached_score_text = None
    
    def reset(self):
        """重置游戏状态"""
        self.dino = Dino()
        self.obstacles: List[Obstacle] = []
        self.clouds: List[Cloud] = []
        self.mountains: List[Mountain] = []
        self.score = 0
        self.game_speed = INITIAL_GAME_SPEED
        self.obstacle_frequency = INITIAL_OBSTACLE_FREQUENCY
        self.game_state = self.STATE_WAITING
        self.last_difficulty_score = 0
        
        # 计算跳跃参数
        self.max_jump_height = (DINO_JUMP_FORCE ** 2) / (2 * DINO_GRAVITY)
        self.max_obstacle_height = int(abs(self.max_jump_height) * 0.6)
        self.jump_time = abs(2 * DINO_JUMP_FORCE / DINO_GRAVITY)
        
        # 重置分数缓存
        self._last_score = -1
        self._cached_score_text = None
        
        # 初始化背景
        self._init_background()
        
        logger.debug("游戏状态已重置")
    
    def _init_background(self):
        """初始化背景元素"""
        self.clouds.clear()
        self.mountains.clear()
        
        for _ in range(CLOUD_COUNT):
            self.clouds.append(Cloud(
                random.random() * SCREEN_WIDTH,
                30 + random.random() * 60,
                40 + random.random() * 40,
                0.5 + random.random() * 0.5
            ))
        
        for i in range(MOUNTAIN_COUNT):
            self.mountains.append(Mountain(
                i * 250 + random.random() * 100,
                120 + random.random() * 80,
                40 + random.random() * 30,
                random.random() > 0.5
            ))
    
    def spawn_obstacle(self):
        """生成障碍物"""
        if random.random() >= self.obstacle_frequency:
            return
        
        min_safe_distance = self.game_speed * self.jump_time * 0.3 + 50
        
        if self.obstacles:
            last = self.obstacles[-1]
            current_distance = SCREEN_WIDTH - (last.x + last.width)
            required_distance = max(min_safe_distance, NEWBIE_MIN_DISTANCE) if self.score < NEWBIE_SCORE_THRESHOLD else min_safe_distance
            if current_distance < required_distance:
                return
        
        height = random.randint(MIN_OBSTACLE_HEIGHT, self.max_obstacle_height)
        width = random.randint(OBSTACLE_WIDTH_MIN, OBSTACLE_WIDTH_MAX)
        self.obstacles.append(Obstacle(SCREEN_WIDTH, height, width))
    
    def check_collision(self) -> bool:
        """
        检测碰撞
        
        Returns:
            是否发生碰撞
        """
        dino_rect = self.dino.get_rect()
        for obs in self.obstacles:
            if dino_rect.colliderect(obs.get_rect()):
                return True
        return False
    
    def increase_difficulty(self):
        """增加游戏难度"""
        self.game_speed += SPEED_INCREMENT
        
        if self.score > self.last_difficulty_score and self.score % DIFFICULTY_SCORE_INTERVAL == 0:
            self.last_difficulty_score = self.score
            self.game_speed += SPEED_BOOST
            self.obstacle_frequency = min(MAX_OBSTACLE_FREQUENCY, self.obstacle_frequency + FREQUENCY_BOOST)
    
    def update(self):
        """更新游戏状态"""
        if self.game_state != self.STATE_PLAYING:
            return
        
        self.dino.update()
        
        for cloud in self.clouds:
            cloud.update()
        
        for mountain in self.mountains:
            mountain.update(self.game_speed)
        
        self.spawn_obstacle()
        
        # 更新障碍物（优化：避免在循环中删除）
        obstacles_to_keep = []
        for obs in self.obstacles:
            obs.update(self.game_speed)
            if not obs.passed and obs.x + obs.width < self.dino.x:
                obs.passed = True
                self.score += 1
            if not obs.is_off_screen():
                obstacles_to_keep.append(obs)
        self.obstacles = obstacles_to_keep
        
        # 碰撞检测
        if self.check_collision():
            self.game_state = self.STATE_GAMEOVER
        
        self.increase_difficulty()
    
    def draw(self, surface: pygame.Surface):
        """
        绘制游戏画面
        
        Args:
            surface: Pygame 绘制表面
        """
        surface.fill(WHITE)
        
        # 绘制背景
        for mountain in self.mountains:
            mountain.draw(surface)
        
        for cloud in self.clouds:
            cloud.draw(surface)
        
        # 绘制地面（使用预渲染）
        surface.blit(self._ground_surface, (0, GROUND_Y + 5))
        
        # 绘制小恐龙
        self.dino.draw(surface)
        
        # 绘制障碍物
        for obs in self.obstacles:
            obs.draw(surface)
        
        # 绘制分数（使用缓存）
        if self.score != self._last_score:
            self._last_score = self.score
            self._cached_score_text = self.font.render(f"分数: {self.score}", True, GRAY)
        surface.blit(self._cached_score_text, (SCREEN_WIDTH - 150, 20))
        
        # 绘制游戏状态提示
        self._draw_overlay(surface)
    
    def _draw_overlay(self, surface: pygame.Surface):
        """绘制状态覆盖层（使用预渲染文本）"""
        if self.game_state == self.STATE_WAITING:
            surface.blit(self._cached_texts['title'], (SCREEN_WIDTH // 2 - 80, 100))
            surface.blit(self._cached_texts['start_hint'], (SCREEN_WIDTH // 2 - 90, 140))
            surface.blit(self._cached_texts['jump_hint'], (SCREEN_WIDTH // 2 - 110, 170))
        
        elif self.game_state == self.STATE_GAMEOVER:
            surface.blit(self._cached_texts['gameover'], (SCREEN_WIDTH // 2 - 60, 100))
            final_score = self.font.render(f"最终分数: {self.score}", True, GRAY)
            surface.blit(final_score, (SCREEN_WIDTH // 2 - 80, 140))
            surface.blit(self._cached_texts['restart_hint'], (SCREEN_WIDTH // 2 - 90, 180))
    
    def handle_event(self, event: pygame.event.Event):
        """
        处理事件
        
        Args:
            event: Pygame 事件
        """
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if self.game_state == self.STATE_WAITING:
                self.game_state = self.STATE_PLAYING
                logger.info("游戏开始!")
            elif self.game_state == self.STATE_PLAYING:
                self.dino.jump()
            elif self.game_state == self.STATE_GAMEOVER:
                self.reset()
                self.game_state = self.STATE_PLAYING
                logger.info("游戏重新开始!")
