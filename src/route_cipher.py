# -*- coding: utf-8 -*-

import math
from utils import RussianTextProcessor

class RouteCipher:
    """Класс для маршрутного шифрования (столбцовая перестановка)"""
    
    def encrypt(self, text, password):
        """
        Шифрование текста методом маршрутного шифрования
        
        Args:
            text (str): исходный текст
            password (str): пароль для перестановки столбцов
            
        Returns:
            str: зашифрованный текст
        """
        # Подготовка текста и пароля
        clean_text = RussianTextProcessor.prepare_text(text)
        clean_password = RussianTextProcessor.prepare_text(password)
        
        if not clean_password:
            return clean_text.upper()
        
        # Удаление дубликатов из пароля
        unique_password = RussianTextProcessor.remove_duplicates(clean_password)
        n = len(unique_password)  # количество столбцов
        
        # Расчет количества строк
        m = math.ceil(len(clean_text) / n)
        
        # Дополнение текста до полных блоков
        padded_text = clean_text.ljust(m * n, 'а')
        
        # Создание таблицы m x n
        table = []
        for i in range(m):
            start_idx = i * n
            end_idx = (i + 1) * n
            table.append(list(padded_text[start_idx:end_idx]))
        
        # Определение порядка столбцов по алфавитному порядку пароля
        sorted_password = sorted(unique_password)
        column_order = [sorted_password.index(char) for char in unique_password]
        
        # Чтение по столбцам в новом порядке
        ciphertext = ''
        for col_index in column_order:
            for row in table:
                ciphertext += row[col_index]
        
        return ciphertext.upper()
    
    def decrypt(self, ciphertext, password):
        """
        Дешифрование текста, зашифрованного методом маршрутного шифрования
        
        Args:
            ciphertext (str): зашифрованный текст
            password (str): пароль для перестановки столбцов
            
        Returns:
            str: расшифрованный текст
        """
        clean_ciphertext = RussianTextProcessor.prepare_text(ciphertext)
        clean_password = RussianTextProcessor.prepare_text(password)
        
        if not clean_password:
            return clean_ciphertext
        
        # Удаление дубликатов из пароля
        unique_password = RussianTextProcessor.remove_duplicates(clean_password)
        n = len(unique_password)  # количество столбцов
        
        # Расчет количества строк
        m = len(clean_ciphertext) // n
        
        # Определение порядка столбцов
        sorted_password = sorted(unique_password)
        column_order = [sorted_password.index(char) for char in unique_password]
        
        # Обратный порядок для дешифрования
        reverse_order = [0] * n
        for original_pos, new_pos in enumerate(column_order):
            reverse_order[new_pos] = original_pos
        
        # Восстановление таблицы
        table = [[''] * n for _ in range(m)]
        
        # Заполнение столбцов в исходном порядке
        text_index = 0
        for col_index in reverse_order:
            for row in range(m):
                if text_index < len(clean_ciphertext):
                    table[row][col_index] = clean_ciphertext[text_index]
                    text_index += 1
        
        # Чтение текста по строкам
        plaintext = ''
        for row in table:
            plaintext += ''.join(row)
        
        return plaintext