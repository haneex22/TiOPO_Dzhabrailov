import os

# Включаем безголовый режим до импорта pygame
os.environ["SDL_VIDEODRIVER"] = "dummy"

import unittest
from unittest.mock import patch
import pygame

import main
from main import Player, Bullet, LEFT

class TestTanksAutomation(unittest.TestCase):
    """Класс для автоматизированного тестирования игры «Танки»."""

    @classmethod
    def setUpClass(cls):
        """Инициализация pygame перед всеми тестами."""
        pygame.init()
        cls.patcher = patch("pygame.display.set_mode")
        cls.patcher.start()

    @classmethod
    def tearDownClass(cls):
        """Очистка ресурсов после всех тестов."""
        cls.patcher.stop()
        pygame.quit()

    def setUp(self):
        """Создание нового игрока и списка снарядов перед каждым тестом."""
        self.player = Player((300, 300))
        self.bullets = []
        pygame.event.clear()

    def test_simulate_keypress_up(self):
        """Автотест: имитация нажатия клавиши W."""
        class PressedKeys:
            def __getitem__(self, key):
                return key == pygame.K_w

        self.player.handle_keys(PressedKeys(), [], [])

        self.assertEqual(self.player.direction, main.UP)
        self.assertEqual(self.player.rect.y, 300 - self.player.speed)

    def test_simulate_shoot_keypress(self):
        """Автотест: имитация нажатия пробела для выстрела."""
        pygame.event.post(
            pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)
        )

        running = main.handle_events(self.player, self.bullets)

        self.assertTrue(running)
        self.assertEqual(len(self.bullets), 1)
        self.assertIsInstance(self.bullets[0], Bullet)

    def test_simulate_enemy_bullet_hit(self):
        """Автотест: имитация попадания снаряда противника в игрока."""
        bullet = Bullet(self.player.rect.center, LEFT, main.ENEMY_COLOR)
        self.bullets.append(bullet)

        main.update_bullets(self.bullets, [], self.player, [])

        self.assertEqual(self.player.lives, main.PLAYER_LIVES - 1)
        self.assertEqual(self.bullets, [])

if __name__ == "__main__":
    unittest.main()
