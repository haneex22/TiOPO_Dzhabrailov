import subprocess
import time
import psutil
import sys

def test_desktop_app_resources():
    """Автотест: Мониторинг ресурсов десктопного приложения."""

    print("Запуск приложения 'Танки'...")

    process = subprocess.Popen([sys.executable, "main.py"])

    try:
        # Ожидание инициализации игры
        time.sleep(2)

        # Получение объекта процесса
        p = psutil.Process(process.pid)

        # Замер ресурсов в течение 5 секунд
        print("Сбор метрик (5 секунд)...")
        cpu_usages = []
        mem_usages = []

        for _ in range(10):
            cpu = p.cpu_percent(interval=0.5)
            mem = p.memory_info().rss / (1024 * 1024)

            cpu_usages.append(cpu)
            mem_usages.append(mem)

        # Вычисление средних значений
        avg_cpu = sum(cpu_usages) / len(cpu_usages)
        avg_mem = sum(mem_usages) / len(mem_usages)

        print("\n--- РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ ---")
        print(f"Средняя нагрузка на CPU: {avg_cpu:.2f}%")
        print(f"Среднее потребление RAM: {avg_mem:.2f} MB")

        # Проверки
        assert avg_mem < 100, "Слишком высокое потребление памяти!"
        assert avg_cpu < 30, "Слишком высокая нагрузка на CPU!"

        print("Тест пройден успешно. Приложение работает стабильно.")

    finally:
        # Закрытие игры после тестирования
        print("Закрытие приложения...")
        process.terminate()
        process.wait(timeout=5)

if __name__ == "__main__":
    test_desktop_app_resources()
