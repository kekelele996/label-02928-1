"""
小恐龙模块
定义小恐龙类及其行为
"""

import pygame
from config import (
    GRAY, WHITE, GROUND_Y, 
    DINO_X, DINO_GRAVITY, DINO_JUMP_FORCE, DINO_PIXEL_SIZE
)


class Dino:
    """小恐龙类 - 8位像素风格霸王龙（优化渲染性能）"""
    
    def __init__(self):
        self.x = DINO_X
        self.y = GROUND_Y
        self.velocity_y = 0
        self.gravity = DINO_GRAVITY
        self.jump_force = DINO_JUMP_FORCE
        self.is_jumping = False
        self.leg_frame = 0
        self.leg_timer = 0
        self.pixel_size = DINO_PIXEL_SIZE
        
        # 预计算碰撞框参数
        p = self.pixel_size
        self._rect_width = 8 * p
        self._rect_height = 12 * p
        self._rect_offset_x = -2 * p
        self._rect_offset_y = -14 * p
        self._collision_rect = pygame.Rect(0, 0, self._rect_width, self._rect_height)
        
        # 预渲染恐龙图像
        self._create_sprites()
    
    def _create_sprites(self):
        """预渲染恐龙精灵图"""
        p = self.pixel_size
        # 计算精灵尺寸（增大以容纳尾巴）
        width = 25 * p
        height = 26 * p
        
        # 创建身体基础 Surface（不含腿）
        self._body_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        self._draw_body(self._body_surface, p)
        
        # 创建三种腿部状态的完整精灵
        self._sprites = {
            'run1': self._create_full_sprite(p, 'run1'),
            'run2': self._create_full_sprite(p, 'run2'),
            'jump': self._create_full_sprite(p, 'jump'),
        }
    
    def _draw_body(self, surface: pygame.Surface, p: int):
        """绘制恐龙身体（不含腿）到 Surface"""
        # 偏移量，留出尾巴空间
        ox, oy = 15 * p, 4 * p
        
        # 头部
        pygame.draw.rect(surface, GRAY, (ox + 0*p, oy + 0*p, 8*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 1*p, oy + 1*p, 10*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 1*p, oy + 2*p, 10*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 1*p, oy + 3*p, 10*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 1*p, oy + 4*p, 10*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 1*p, oy + 5*p, 10*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 1*p, oy + 6*p, 8*p, p))
        
        # 眼睛 (白色方块)
        pygame.draw.rect(surface, WHITE, (ox + 5*p, oy + 2*p, 2*p, 2*p))
        
        # 脖子
        pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 7*p, 6*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 4*p, oy + 8*p, 6*p, p))
        
        # 身体
        pygame.draw.rect(surface, GRAY, (ox - 6*p, oy + 9*p, 10*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 10*p, 12*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 11*p, 12*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 12*p, 12*p, p))
        
        # 小手臂
        pygame.draw.rect(surface, GRAY, (ox + 3*p, oy + 11*p, 4*p, p))
        
        # 身体下部
        pygame.draw.rect(surface, GRAY, (ox - 8*p, oy + 13*p, 10*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 9*p, oy + 14*p, 9*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 10*p, oy + 15*p, 8*p, p))
        
        # 尾巴 (上翘)
        pygame.draw.rect(surface, GRAY, (ox - 11*p, oy + 14*p, 3*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 12*p, oy + 13*p, 2*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 13*p, oy + 12*p, 2*p, p))
        pygame.draw.rect(surface, GRAY, (ox - 14*p, oy + 11*p, 2*p, p))
    
    def _create_full_sprite(self, p: int, leg_state: str) -> pygame.Surface:
        """创建包含特定腿部状态的完整精灵"""
        width = 25 * p
        height = 26 * p
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # 复制身体
        surface.blit(self._body_surface, (0, 0))
        
        # 绘制腿部
        ox, oy = 15 * p, 4 * p
        
        if leg_state == 'run1':
            # 跑步姿势1 - 左腿前伸
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 16*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 17*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 18*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 19*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 8*p, oy + 20*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 8*p, oy + 21*p, 3*p, p))
            # 右腿收起
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 16*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 17*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 18*p, 3*p, p))
        elif leg_state == 'run2':
            # 跑步姿势2 - 右腿前伸
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 16*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 17*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 18*p, 3*p, p))
            # 右腿伸展
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 16*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 17*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 18*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 19*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 2*p, oy + 20*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 2*p, oy + 21*p, 3*p, p))
        else:  # jump
            # 跳跃时双腿伸直
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 16*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 17*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 18*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 7*p, oy + 19*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 8*p, oy + 20*p, 3*p, p))
            
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 16*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 17*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 18*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 3*p, oy + 19*p, 3*p, p))
            pygame.draw.rect(surface, GRAY, (ox - 2*p, oy + 20*p, 3*p, p))
        
        return surface
    
    def jump(self) -> bool:
        """
        执行跳跃动作
        
        Returns:
            是否成功跳跃
        """
        if not self.is_jumping:
            self.is_jumping = True
            self.velocity_y = self.jump_force
            return True
        return False
    
    def update(self):
        """更新小恐龙状态"""
        if self.is_jumping:
            self.velocity_y += self.gravity
            self.y += self.velocity_y
            if self.y >= GROUND_Y:
                self.y = GROUND_Y
                self.is_jumping = False
                self.velocity_y = 0
        else:
            # 更新腿部动画
            self.leg_timer += 1
            if self.leg_timer > 4:
                self.leg_frame = (self.leg_frame + 1) % 2
                self.leg_timer = 0
    
    def draw(self, surface: pygame.Surface):
        """
        绘制小恐龙（使用预渲染精灵）
        
        Args:
            surface: Pygame 绘制表面
        """
        p = self.pixel_size
        # 计算绘制位置（精灵左上角，考虑尾巴偏移）
        draw_x = int(self.x) - 15 * p
        draw_y = int(self.y) - 21 * p - 4 * p
        
        # 选择正确的精灵
        if self.is_jumping:
            sprite = self._sprites['jump']
        elif self.leg_frame == 0:
            sprite = self._sprites['run1']
        else:
            sprite = self._sprites['run2']
        
        surface.blit(sprite, (draw_x, draw_y))
    
    def get_rect(self) -> pygame.Rect:
        """
        获取碰撞矩形（复用对象避免每帧创建）
        
        Returns:
            碰撞检测用的矩形
        """
        self._collision_rect.x = self.x + self._rect_offset_x
        self._collision_rect.y = self.y + self._rect_offset_y
        return self._collision_rect
