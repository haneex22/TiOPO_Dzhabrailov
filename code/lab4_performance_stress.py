import os

# Включаем безголовый режим, чтобы не открывалось игровое окно
os.environ["SDL_VIDEODRIVER"] = "dummy"

import time
import tracemalloc
import unittest
from unittest.mock import patch
import pygame

import main
from main import Player, Enemy, Wall

class TestTanksPerformance(unittest.TestCase):
    """Нефункциональное тестирование: производительность и стресс."""

    @classmethod
    def setUpClass(cls):
        pygame.init()
        cls.patcher = patch("pygame.display.set_mode")
        cls.patcher.start()

    @classmethod
    def tearDownClass(cls):
        cls.patcher.stop()
        pygame.quit()

    def test_NFT_01_performance_testing(self):
        """NFT-01: Тестирование производительности при стандартной нагрузке."""
        player = Player((0, 0))

        # Стандартная игровая нагрузка: 10 стен и 3 противника.
        walls = [
            Wall((200 + (i % 5) * 40, 200 + (i // 5) * 40), "brick")
            for i in range(10)
        ]
        enemies = [
            Enemy((400, 100)),
            Enemy((480, 100)),
            Enemy((560, 100))
        ]

        iterations = 10000
        start_time = time.perf_counter()

        for _ in range(iterations):
            player._has_collision(walls, enemies)

        end_time = time.perf_counter()
        total_time = end_time - start_time
        avg_time_ms = (total_time / iterations) * 1000

        print(f"\n[NFT-01] Время {iterations} проверок: {total_time:.4f} сек.")
        print(f"[NFT-01] Среднее время одной проверки: {avg_time_ms:.6f} мс")

        # Целевое значение — менее 16 мс на одну операцию.
        self.assertLess(
            avg_time_ms, 16.0,
            "Ошибка: проверка столкновений выполняется слишком долго!"
        )

    def test_NFT_02_stress_testing(self):
        """NFT-02 и NFT-03: Стресс-тестирование и проверка памяти."""
        tracemalloc.start()

        player = Player((0, 0))

        # Экстремальная нагрузка: 500 препятствий и 100 противников.
        walls = [
            Wall((200 + (i % 25) * 40, 200 + (i // 25) * 40), "brick")
            for i in range(500)
        ]
        enemies = [
            Enemy((400 + (i % 10) * 30, 400 + (i // 10) * 30))
            for i in range(100)
        ]

        start_mem = tracemalloc.get_traced_memory()[0]

        iterations = 5000
        start_time = time.perf_counter()

        for _ in range(iterations):
            player._has_collision(walls, enemies)

        end_time = time.perf_counter()
        total_time = end_time - start_time
        avg_time_ms = (total_time / iterations) * 1000

        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        mem_diff_kb = (current_mem - start_mem) / 1024

        print(f"\n[NFT-02] Стресс-тест ({iterations} проверок):")
        print(f"[NFT-02] Среднее время одной проверки: {avg_time_ms:.6f} мс")
        print(
            f"[NFT-03] Изменение памяти: {mem_diff_kb:.2f} КБ "
            f"(Пик: {peak_mem / 1024:.2f} КБ)"
        )

        self.assertLess(
            avg_time_ms, 16.0,
            "Ошибка: стресс-тест провален, обработка слишком медленная!"
        )
        self.assertLess(
            mem_diff_kb, 500,
            "Ошибка: обнаружен чрезмерный рост потребления памяти!"
        )

if __name__ == "__main__":
    unittest.main()
