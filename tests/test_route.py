#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from route_cipher import RouteCipher

def test_route_cipher_basic():
    """Базовый тест маршрутного шифра"""
    cipher = RouteCipher()
    
    # Тест из лабораторной работы
    text = "нельзяненоцениватьпротивника"
    password = "пароль"
    
    encrypted = cipher.encrypt(text, password)
    decrypted = cipher.decrypt(encrypted, password)
    
    print("Тест 1 - Базовый:")
    print(f"Исходный: {text}")
    print(f"Зашифрованный: {encrypted}")
    print(f"Расшифрованный: {decrypted}")
    print(f"Совпадение: {text == decrypted}")
    print()

def test_route_cipher_example():
    """Тест примера из лабораторной работы"""
    cipher = RouteCipher()
    
    text = "нельзянедооцениватьпротивника"
    password = "пароль"
    
    encrypted = cipher.encrypt(text, password)
    
    print("Тест 2 - Пример из лабораторной работы:")
    print(f"Исходный: {text}")
    print(f"Ожидаемый: ЕЕНПНЗОАТАЬОВОКННЕЬВЯЦТИА")
    print(f"Полученный: {encrypted}")
    print()

if __name__ == "__main__":
    test_route_cipher_basic()
    test_route_cipher_example()