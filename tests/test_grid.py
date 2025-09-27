#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from grid_cipher import GridCipher

def test_grid_cipher_basic():
    """Базовый тест шифра решетками"""
    cipher = GridCipher()
    
    text = "договорподписали"
    password = "шифр"
    k = 2
    
    encrypted = cipher.encrypt(text, password, k)
    decrypted = cipher.decrypt(encrypted, password, k)
    
    print("Тест 1 - Базовый:")
    print(f"Исходный: {text}")
    print(f"Зашифрованный: {encrypted}")
    print(f"Расшифрованный: {decrypted}")
    print(f"Совпадение: {text == decrypted}")
    print()

def test_grid_cipher_example():
    """Тест примера из лабораторной работы"""
    cipher = GridCipher()
    
    text = "договорподписали"
    password = "шифр"
    k = 2
    
    encrypted = cipher.encrypt(text, password, k)
    
    print("Тест 2 - Пример из лабораторной работы:")
    print(f"Исходный: {text}")
    print(f"Ожидаемый: ОВОРДЛГПАПИОСДОИ")
    print(f"Полученный: {encrypted}")
    print()

if __name__ == "__main__":
    test_grid_cipher_basic()
    test_grid_cipher_example()