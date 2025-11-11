from buggy_code import calculate_discount, validate_password, get_temperature_status


def test_calculate_discount():
    """Тесты для функции calculate_discount"""
    print("Тестирование calculate_discount...")

    # Тест 1: Обычный покупатель
    result = calculate_discount(1000, 25, False)
    print(f"Взрослый не студент: {result}")

    # Тест 2: Несовершеннолетний
    result = calculate_discount(1000, 16, False)
    print(f"Несовершеннолетний: {result}")

    # Тест 3: Пенсионер
    result = calculate_discount(1000, 65, False)
    print(f"Пенсионер: {result}")

    # Тест 4: Студент
    result = calculate_discount(1000, 20, True)
    print(f"Студент: {result}")

    # Тест 5: Студент-пенсионер (максимальная скидка)
    result = calculate_discount(1000, 65, True)
    print(f"Студент-пенсионер: {result}")

    # Тест 6: Граничный возраст 18 лет
    result = calculate_discount(1000, 18, False)
    print(f"Возраст 18 лет: {result}")

    # Тест 7: Граничный возраст 60 лет
    result = calculate_discount(1000, 60, False)
    print(f"Возраст 60 лет: {result}")


def test_validate_password():
    """Тесты для функции validate_password"""
    print("\nТестирование validate_password...")

    # Тест 1: Слишком короткий пароль
    result = validate_password("Ab1")
    print(f"Короткий пароль: {result}")

    # Тест 2: Надежный пароль
    result = validate_password("Password123")
    print(f"Надежный пароль: {result}")

    # Тест 3: Без заглавных букв
    result = validate_password("password123")
    print(f"Без заглавных: {result}")

    # Тест 4: Без цифр
    result = validate_password("Password")
    print(f"Без цифр: {result}")

    # Тест 5: Только заглавные
    result = validate_password("PASSWORD123")
    print(f"Только заглавные: {result}")

    # Тест 6: Граничная длина
    result = validate_password("Abc12")
    print(f"Пароль из 5 символов: {result}")

    result = validate_password("Abc123")
    print(f"Пароль из 6 символов: {result}")


def test_get_temperature_status():
    """Тесты для функции get_temperature_status"""
    print("\nТестирование get_temperature_status...")

    # Тест всех температурных диапазонов
    test_cases = [
        (-5, "Лед"),
        (0, "Лед"),
        (5, "Холодно"),
        (10, "Прохладно"),
        (15, "Прохладно"),
        (20, "Тепло"),
        (25, "Тепло"),
        (30, "Жарко"),
        (35, "Жарко")
    ]

    for temp, expected in test_cases:
        result = get_temperature_status(temp)
        print(f"Температура {temp}°C: {result} (ожидается: {expected})")
        assert result == expected, f"Ошибка при температуре {temp}°C"


def run_all_tests():
    """Запуск всех тестов"""
    print("🔍 ЗАПУСК ТЕСТИРОВАНИЯ БЕЛЫМ ЯЩИКОМ")
    print("=" * 50)

    try:
        test_calculate_discount()
        test_validate_password()
        test_get_temperature_status()
        print("\n✅ Все тесты завершены!")
    except Exception as e:
        print(f"\n❌ Обнаружена ошибка: {e}")


if __name__ == "__main__":
    run_all_tests()


def analyze_code_coverage():
    """
    Анализ покрытия кода и поиск потенциальных ошибок
    """
    print("\n" + "=" * 60)
    print("АНАЛИЗ ПОКРЫТИЯ КОДА И ПОИСК ОШИБОК")
    print("=" * 60)

    print("\n1. Функция calculate_discount():")
    print("   Проанализируйте следующие аспекты:")
    print("   - Граничные значения возраста (18 и 60 лет)")
    print("   - Комбинации скидок (возраст + студент)")
    print("   - Максимальное ограничение скидки")
    print("   - Ошибка: ❌ Не учтен случай, когда возраст равен 18 или 60")

    print("\n2. Функция validate_password():")
    print("   Проанализируйте следующие аспекты:")
    print("   - Минимальная длина пароля")
    print("   - Наличие заглавных, строчных букв и цифр")
    print("   - Граничное значение длины (6 символов)")
    print("   - Ошибка: ❌ Нет проверки на наличие строчных букв в условии")

    print("\n3. Функция get_temperature_status():")
    print("   Проанализируйте следующие аспекты:")
    print("   - Все температурные диапазоны")
    print("   - Граничные значения температур")
    print("   - Ошибка: ❌ Неправильные границы диапазонов")


def find_and_fix_bugs():
    """
    Инструкция по поиску и исправлению ошибок
    """
    print("\n" + "=" * 60)
    print("ИНСТРУКЦИЯ ПО ПОИСКУ И ИСПРАВЛЕНИЮ ОШИБОК")
    print("=" * 60)

    print("\n🔍 ШАГ 1: Запустите тесты и посмотрите, какие из них не проходят")
    print("   python test_buggy_code.py")

    print("\n🔍 ШАГ 2: Проанализируйте код функций и найдите:")
    print("   - calculate_discount: Что происходит при возрасте ровно 18 или 60 лет?")
    print("   - validate_password: Все ли условия правильно проверяются?")
    print("   - get_temperature_status: Правильно ли заданы границы диапазонов?")

    print("\n🔧 ШАГ 3: Исправьте ошибки в файле buggy_code.py")
    print("   - Исправьте условия в функциях")
    print("   - Убедитесь, что все граничные случаи обрабатываются")

    print("\n🔍 ШАГ 4: Запустите тесты снова")
    print("   Убедитесь, что все тесты проходят успешно!")


if __name__ == "__main__":
    run_all_tests()
    analyze_code_coverage()
    find_and_fix_bugs()