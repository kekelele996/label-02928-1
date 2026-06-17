"""
背景元素模块
定义云朵和山川等背景装饰（优化渲染性能）
"""

import pygame
import random
from config import CLOUD_GRAY, LIGHT_GRAY, GROUND_Y, SCREEN_WIDTH


class Cloud:
    """云朵类（预渲染优化）"""
    
    # 类级别的精灵缓存
    _sprite_cache = {}
    
    def __init__(self, x: float, y: float, width: float, speed: float):
        self.x = x
        self.y = y
        self.width = width
        self.speed = speed
        self._create_sprite()
    
    def _create_sprite(self):
        """创建预渲染的云朵精灵"""
        cache_key = int(self.width)
        if cache_key in Cloud._sprite_cache:
            self._sprite = Cloud._sprite_cache[cache_key]
            return
        
        w = int(self.width)
        h = int(self.width * 0.4)
        surface = pygame.Surface((w, h), pygame.SRCALPHA)
        
        r1 = int(self.width * 0.25)
        r2 = int(self.width * 0.3)
        cy = h // 2 + 5
        
        pygame.draw.circle(surface, CLOUD_GRAY, (r1, cy), r1)
        pygame.draw.circle(surface, CLOUD_GRAY, (int(w * 0.4), cy - 5), r2)
        pygame.draw.circle(surface, CLOUD_GRAY, (int(w * 0.7), cy), r1)
        
        Cloud._sprite_cache[cache_key] = surface
        self._sprite = surface
    
    def update(self):
        self.x -= self.speed
        if self.x + self.width < 0:
            self.x = SCREEN_WIDTH + 50
            self.y = 30 + random.random() * 60
    
    def draw(self, surface: pygame.Surface):
        surface.blit(self._sprite, (int(self.x), int(self.y) - self._sprite.get_height() // 2))


class Mountain:
    """山川类（预渲染优化）"""
    
    _sprite_cache = {}
    
    def __init__(self, x: float, width: float, height: float, rounded: bool):
        self.x = x
        self.width = width
        self.height = height
        self.rounded = rounded
        self._create_sprite()
    
    def _create_sprite(self):
        """创建预渲染的山川精灵"""
        cache_key = (int(self.width), int(self.height))
        if cache_key in Mountain._sprite_cache:
            self._sprite = Mountain._sprite_cache[cache_key]
            return
        
        w = int(self.width)
        h = int(self.height)
        surface = pygame.Surface((w, h), pygame.SRCALPHA)
        
        points = [(0, h), (w // 2, 0), (w, h)]
        pygame.draw.polygon(surface, LIGHT_GRAY, points)
        
        Mountain._sprite_cache[cache_key] = surface
        self._sprite = surface
    
    def update(self, speed: float):
        self.x -= speed * 0.2
        if self.x + self.width < 0:
            self.x = SCREEN_WIDTH + random.random() * 100
            self.width = 120 + random.random() * 80
            self.height = 40 + random.random() * 30
            self.rounded = random.random() > 0.5
            self._create_sprite()
    
    def draw(self, surface: pygame.Surface):
        surface.blit(self._sprite, (int(self.x), GROUND_Y - int(self.height)))
