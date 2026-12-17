import os

# Включаем безголовый режим для pygame
os.environ["SDL_VIDEODRIVER"] = "dummy"

import unittest
import pygame

import main
from main import GameObject, Wall, Tank, Player, Enemy, Bullet
from main import UP, LEFT, RIGHT


class TestTanksUnit(unittest.TestCase):
    """Unit-тестирование изолированных компонентов игры «Танки»."""

    @classmethod
    def setUpClass(cls):
        pygame.init()

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def test_UT_01_gameobject_init(self):
        """UT-01: Проверка инициализации базового класса GameObject."""
        obj = GameObject((120, 80), main.PLAYER_COLOR)

        self.assertEqual(obj.position, (120, 80))
        self.assertEqual(obj.color, main.PLAYER_COLOR)
        self.assertEqual(obj.rect.topleft, (120, 80))

    def test_UT_02_wall_properties(self):
        """UT-02: Проверка свойств кирпичной и стальной стены."""
        brick = Wall((100, 100), "brick")
        steel = Wall((140, 100), "steel")

        self.assertTrue(brick.destructible)
        self.assertFalse(steel.destructible)

    def test_UT_03_tank_move(self):
        """UT-03: Проверка перемещения танка в свободном направлении."""
        tank = Tank((100, 100), main.PLAYER_COLOR, 3)

        tank.move(RIGHT, [], [])

        self.assertEqual(tank.rect.x, 103)
        self.assertEqual(tank.direction, RIGHT)

    def test_UT_04_tank_collision(self):
        """UT-04: Проверка блокировки движения при столкновении со стеной."""
        tank = Tank((100, 100), main.PLAYER_COLOR, 3)
        wall = Wall((tank.rect.right, 100), "steel")
        old_position = tank.rect.topleft

        tank.move(RIGHT, [wall], [])
        self.assertEqual(tank.rect.topleft, old_position)

    def test_UT_05_tank_shoot_cooldown(self):
        """UT-05: Проверка создания снаряда и перезарядки танка."""
        tank = Tank((100, 100), main.PLAYER_COLOR, 3)

        bullet = tank.shoot()

        self.assertIsInstance(bullet, Bullet)
        self.assertEqual(bullet.direction, UP)
        self.assertIsNone(tank.shoot())

    def test_UT_06_bullet_move_and_screen_exit(self):
        """UT-06: Проверка движения снаряда и выхода за границы экрана."""
        bullet = Bullet((0, 100), LEFT, main.PLAYER_COLOR)
        bullet.update()

        self.assertFalse(bullet.alive)

if __name__ == "__main__":
    unittest.main()
