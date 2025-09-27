#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from vigenere_cipher import VigenereCipher

def test_vigenere_cipher_basic():
    """Базовый тест шифра Виженера"""
    cipher = VigenereCipher()
    
    text = "криптография"
    keyword = "математика"
    
    encrypted = cipher.encrypt(text, keyword)
    decrypted = cipher.decrypt(encrypted, keyword)
    
    print("Тест 1 - Базовый:")
    print(f"Исходный: {text}")
    print(f"Зашифрованный: {encrypted}")
    print(f"Расшифрованный: {decrypted}")
    print(f"Совпадение: {text == decrypted}")
    print()

def test_vigenere_cipher_example():
    """Тест примера из лабораторной работы"""
    cipher = VigenereCipher()
    
    text = "криптографиясерьезнаянаука"
    keyword = "математика"
    
    encrypted = cipher.encrypt(text, keyword)
    
    print("Тест 2 - Пример из лабораторной работы:")
    print(f"Исходный: {text}")
    print(f"Ожидаемый: ЦРЬФЯОХШКФФЯДКЭЬЧПЧАЛНТШЦА")
    print(f"Полученный: {encrypted}")
    print()

if __name__ == "__main__":
    test_vigenere_cipher_basic()
    test_vigenere_cipher_example()