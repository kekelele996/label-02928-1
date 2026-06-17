"""
障碍物模块
定义障碍物类及其行为（优化渲染性能）
"""

import pygame
from config import GRAY, GROUND_Y


class Obstacle:
    """障碍物类 - 仙人掌样式（预渲染优化）"""
    
    # 类级别的精灵缓存
    _sprite_cache = {}
    
    def __init__(self, x: float, height: int, width: int):
        self.x = x
        self.height = height
        self.width = width
        self.passed = False
        
        # 预计算碰撞框参数
        margin_x = 3
        margin_top = 5
        self._rect_offset_x = margin_x
        self._rect_offset_y = margin_top
        self._rect_width = max(width - margin_x * 2, 5)
        self._rect_height = height - margin_top
        self._collision_rect = pygame.Rect(0, 0, self._rect_width, self._rect_height)
        
        # 获取或创建预渲染精灵
        cache_key = (height, width)
        if cache_key not in Obstacle._sprite_cache:
            Obstacle._sprite_cache[cache_key] = self._create_sprite()
        self._sprite = Obstacle._sprite_cache[cache_key]
        self._extra_left = 8 if width > 22 else 0
    
    def _create_sprite(self) -> pygame.Surface:
        """创建预渲染的仙人掌精灵"""
        # 计算精灵尺寸（包含分支）
        extra_left = 8 if self.width > 22 else 0
        extra_right = 13 if self.height > 40 else 0
        sprite_width = extra_left + self.width + extra_right
        sprite_height = self.height
        
        surface = pygame.Surface((sprite_width, sprite_height), pygame.SRCALPHA)
        
        # 主干
        pygame.draw.rect(surface, GRAY, (extra_left, 0, self.width, self.height))
        
        # 左侧分支
        if self.width > 22:
            pygame.draw.rect(surface, GRAY, (0, 15, 10, 20))
            pygame.draw.rect(surface, GRAY, (0, 10, 5, 10))
        
        # 右侧分支
        if self.height > 40:
            pygame.draw.rect(surface, GRAY, (extra_left + self.width - 2, 20, 10, 15))
            pygame.draw.rect(surface, GRAY, (extra_left + self.width + 3, 15, 5, 10))
        
        self._draw_offset_x = extra_left
        return surface
    
    def update(self, speed: float):
        self.x -= speed
    
    def draw(self, surface: pygame.Surface):
        """使用预渲染精灵绘制"""
        surface.blit(self._sprite, (self.x - self._extra_left, GROUND_Y - self.height))
    
    def get_rect(self) -> pygame.Rect:
        """返回碰撞矩形（复用对象）"""
        self._collision_rect.x = self.x + self._rect_offset_x
        self._collision_rect.y = GROUND_Y - self.height + self._rect_offset_y
        return self._collision_rect
    
    def is_off_screen(self) -> bool:
        return self.x + self.width < 0
