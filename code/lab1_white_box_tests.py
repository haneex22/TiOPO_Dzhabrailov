import pytest
import pygame
from unittest.mock import patch

import main
from main import Player, Enemy, Bullet, Wall, UP, DOWN, LEFT, RIGHT

@pytest.fixture
def player():
    """Создание игрока перед каждым тестом."""
    return Player((100, 100))

def test_player_initialization(player):
    """Проверка начального состояния игрока (TC-01)."""
    assert player.lives == 3
    assert player.score == 0
    assert player.direction == UP

def test_tank_move_normal(player):
    """Проверка обычного движения танка (White Box: ветвь без столкновения)."""
    player.move(RIGHT, [], [])
    assert player.rect.x == 100 + player.speed
    assert player.direction == RIGHT

def test_tank_move_wall_collision(player):
    """Проверка блокировки движения при столкновении со стеной (TC-03)."""
    wall = Wall((player.rect.right, 100), "steel")
    old_position = player.rect.topleft

    player.move(RIGHT, [wall], [])

    assert player.rect.topleft == old_position

def test_tank_move_zero_direction(player):
    """Проверка ветви, при которой танк не получает направление движения."""
    old_position = player.rect.topleft

    player.move((0, 0), [], [])

    assert player.rect.topleft == old_position

def test_tank_shoot_and_cooldown(player):
    """Проверка создания снаряда и блокировки повторного выстрела (TC-04)."""
    bullet = player.shoot()

    assert isinstance(bullet, Bullet)
    assert bullet.direction == player.direction
    assert player.shoot() is None

def test_bullet_leaves_screen():
    """Проверка удаления снаряда при выходе за границы поля (TC-05)."""
    bullet = Bullet((0, 100), LEFT, main.PLAYER_COLOR)

    bullet.update()

    assert bullet.alive is False

def test_update_bullets_destroy_enemy(player):
    """Проверка уничтожения противника и начисления очков (TC-06)."""
    enemy = Enemy((150, 100))
    bullet = Bullet(enemy.rect.center, RIGHT, main.PLAYER_COLOR)
    enemies = [enemy]
    bullets = [bullet]

    main.update_bullets(bullets, [], player, enemies)

    assert enemies == []
    assert player.score == 100
    assert bullets == []

def test_update_bullets_destroy_brick_wall(player):
    """Проверка уничтожения кирпичной стены снарядом."""
    wall = Wall((150, 100), "brick")
    bullet = Bullet(wall.rect.center, RIGHT, main.PLAYER_COLOR)
    walls = [wall]
    bullets = [bullet]

    main.update_bullets(bullets, walls, player, [])

    assert walls == []
    assert bullets == []

def test_update_bullets_player_hit(player):
    """Проверка уменьшения количества жизней при попадании в игрока (TC-07)."""
    bullet = Bullet(player.rect.center, LEFT, main.ENEMY_COLOR)
    bullets = [bullet]

    main.update_bullets(bullets, [], player, [])

    assert player.lives == 2
    assert bullets == []

def test_enemy_ai_changes_direction(player):
    """Проверка ветви смены направления движения противника."""
    enemy = Enemy((300, 100))
    enemy.change_direction_timer = 44

    with patch("main.random.choice", return_value=DOWN):
        enemy.update_ai([], player)

    assert enemy.change_direction_timer == 0
    assert enemy.direction == DOWN
