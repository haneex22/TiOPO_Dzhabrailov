import os

# Включаем безголовый режим до импорта pygame
os.environ["SDL_VIDEODRIVER"] = "dummy"

import unittest
from unittest.mock import patch
import pygame

import main
from main import Player, Enemy, Bullet, Wall, RIGHT, LEFT

class TestTanksIntegration(unittest.TestCase):
    """Класс для функционального интеграционного тестирования игры «Танки»."""

    @classmethod
    def setUpClass(cls):
        pygame.init()
        cls.patcher = patch("pygame.display.set_mode")
        cls.patcher.start()

    @classmethod
    def tearDownClass(cls):
        cls.patcher.stop()
        pygame.quit()

    def setUp(self):
        self.player = Player((50, 100))
        self.enemies = []
        self.walls = []
        self.bullets = []

    def test_player_bullet_destroys_enemy(self):
        """IT-01: Проверка взаимодействия снаряда игрока и противника."""
        enemy = Enemy((150, 100))
        self.enemies.append(enemy)

        # Создаём снаряд игрока рядом с противником.
        bullet = Bullet(
            (enemy.rect.left - 3, enemy.rect.centery),
            RIGHT,
            main.PLAYER_COLOR
        )
        self.bullets.append(bullet)

        main.update_bullets(
            self.bullets, self.walls, self.player, self.enemies
        )

        self.assertEqual(self.enemies, [], "Противник не был уничтожен!")
        self.assertEqual(self.player.score, 100, "Очки не были начислены!")
        self.assertEqual(self.bullets, [], "Попавший снаряд не удалён!")

    def test_enemy_bullet_hits_player(self):
        """IT-02: Проверка взаимодействия снаряда противника и игрока."""
        bullet = Bullet(
            self.player.rect.center,
            LEFT,
            main.ENEMY_COLOR
        )
        self.bullets.append(bullet)

        main.update_bullets(
            self.bullets, self.walls, self.player, self.enemies
        )

        self.assertEqual(
            self.player.lives,
            main.PLAYER_LIVES - 1,
            "Количество жизней игрока не уменьшилось!"
        )
        self.assertEqual(self.bullets, [], "Попавший снаряд не удалён!")

    def test_bullet_destroys_brick_wall(self):
        """IT-03: Проверка взаимодействия снаряда и разрушаемой стены."""
        wall = Wall((150, 100), "brick")
        self.walls.append(wall)

        bullet = Bullet(
            (wall.rect.left - 3, wall.rect.centery),
            RIGHT,
            main.PLAYER_COLOR
        )
        self.bullets.append(bullet)

        main.update_bullets(
            self.bullets, self.walls, self.player, self.enemies
        )

        self.assertEqual(self.walls, [], "Кирпичная стена не разрушена!")
        self.assertEqual(self.bullets, [], "Попавший снаряд не удалён!")

if __name__ == "__main__":
    unittest.main()
