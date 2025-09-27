#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Лабораторная работа №2: Шифры перестановки
Реализация трех шифров: маршрутное шифрование, шифрование решетками, шифр Виженера
"""

from route_cipher import RouteCipher
from grid_cipher import GridCipher
from vigenere_cipher import VigenereCipher
from utils import RussianTextProcessor

def display_menu():
    """Отображение главного меню"""
    print("\n" + "="*60)
    print("ЛАБОРАТОРНАЯ РАБОТА №2: ШИФРЫ ПЕРЕСТАНОВКИ")
    print("="*60)
    print("1. Маршрутное шифрование (столбцовая перестановка)")
    print("2. Шифрование с помощью решеток (метод Флейснера)")
    print("3. Шифр Виженера")
    print("4. Тестовые примеры из лабораторной работы")
    print("5. Выход")
    print("="*60)

def test_route_cipher():
    """Тестирование маршрутного шифра"""
    print("\n--- Тестирование маршрутного шифра ---")
    
    route = RouteCipher()
    text = "нельзя недооценивать противника"
    password = "пароль"
    
    print(f"Исходный текст: {text}")
    print(f"Пароль: {password}")
    
    encrypted = route.encrypt(text, password)
    print(f"Зашифрованный текст: {encrypted}")
    
    decrypted = route.decrypt(encrypted, password)
    print(f"Расшифрованный текст: {decrypted}")
    
    # Проверка корректности
    processed_text = RussianTextProcessor.prepare_text(text)
    if decrypted == processed_text:
        print("✓ Шифрование/дешифрование выполнено корректно")
    else:
        print("✗ Ошибка в шифровании/дешифровании")

def test_grid_cipher():
    """Тестирование шифра решетками"""
    print("\n--- Тестирование шифра решетками ---")
    
    grid = GridCipher()
    text = "договор подписали"
    password = "шифр"
    k = 2
    
    print(f"Исходный текст: {text}")
    print(f"Пароль: {password}")
    print(f"k = {k}")
    
    encrypted = grid.encrypt(text, password, k)
    print(f"Зашифрованный текст: {encrypted}")
    
    decrypted = grid.decrypt(encrypted, password, k)
    print(f"Расшифрованный текст: {decrypted}")
    
    processed_text = RussianTextProcessor.prepare_text(text)
    if decrypted == processed_text:
        print("✓ Шифрование/дешифрование выполнено корректно")
    else:
        print("✗ Ошибка в шифровании/дешифровании")

def test_vigenere_cipher():
    """Тестирование шифра Виженера"""
    print("\n--- Тестирование шифра Виженера ---")
    
    vigenere = VigenereCipher()
    text = "криптография серьезная наука"
    keyword = "математика"
    
    print(f"Исходный текст: {text}")
    print(f"Ключевое слово: {keyword}")
    
    encrypted = vigenere.encrypt(text, keyword)
    print(f"Зашифрованный текст: {encrypted}")
    
    decrypted = vigenere.decrypt(encrypted, keyword)
    print(f"Расшифрованный текст: {decrypted}")
    
    processed_text = RussianTextProcessor.prepare_text(text)
    if decrypted == processed_text:
        print("✓ Шифрование/дешифрование выполнено корректно")
    else:
        print("✗ Ошибка в шифровании/дешифровании")

def run_lab_examples():
    """Запуск примеров из лабораторной работы"""
    print("\n=== ПРИМЕРЫ ИЗ ЛАБОРАТОРНОЙ РАБОТЫ ===")
    
    test_route_cipher()
    test_grid_cipher()
    test_vigenere_cipher()

def interactive_mode():
    """Интерактивный режим работы"""
    route = RouteCipher()
    grid = GridCipher()
    vigenere = VigenereCipher()
    
    while True:
        display_menu()
        choice = input("Выберите опцию (1-5): ").strip()
        
        if choice == '1':
            print("\n--- Маршрутное шифрование ---")
            text = input("Введите текст: ")
            password = input("Введите пароль: ")
            
            encrypted = route.encrypt(text, password)
            print(f"Зашифрованный текст: {encrypted}")
            
            decrypted = route.decrypt(encrypted, password)
            print(f"Расшифрованный текст: {decrypted}")
            
        elif choice == '2':
            print("\n--- Шифрование решетками ---")
            text = input("Введите текст: ")
            password = input("Введите пароль: ")
            k = int(input("Введите k: "))
            
            encrypted = grid.encrypt(text, password, k)
            print(f"Зашифрованный текст: {encrypted}")
            
            decrypted = grid.decrypt(encrypted, password, k)
            print(f"Расшифрованный текст: {decrypted}")
            
        elif choice == '3':
            print("\n--- Шифр Виженера ---")
            text = input("Введите текст: ")
            keyword = input("Введите ключевое слово: ")
            
            encrypted = vigenere.encrypt(text, keyword)
            print(f"Зашифрованный текст: {encrypted}")
            
            decrypted = vigenere.decrypt(encrypted, keyword)
            print(f"Расшифрованный текст: {decrypted}")
            
        elif choice == '4':
            run_lab_examples()
            
        elif choice == '5':
            print("Выход из программы...")
            break
            
        else:
            print("Неверный выбор! Попробуйте снова.")

if __name__ == "__main__":
    print("Лабораторная работа №2: Шифры перестановки")
    print("Автор: [Ваше имя]")
    print("Группа: [Ваша группа]")
    print("Дата: [Дата выполнения]")
    
    # Запуск интерактивного режима
    interactive_mode()