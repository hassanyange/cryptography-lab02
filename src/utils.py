# -*- coding: utf-8 -*-

class RussianTextProcessor:
    """Класс для обработки русского текста"""
    
    # Русский алфавит (32 буквы)
    ALPHABET = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
    ALPHABET_LENGTH = len(ALPHABET)
    
    @staticmethod
    def prepare_text(text):
        """
        Подготовка текста: приведение к нижнему регистру, 
        удаление не-алфавитных символов
        """
        if text is None:
            return ""
        
        text = text.lower()
        # Оставляем только русские буквы
        cleaned_text = ''.join(char for char in text if char in RussianTextProcessor.ALPHABET)
        return cleaned_text
    
    @staticmethod
    def letter_to_number(char):
        """Преобразование буквы в число (0-31)"""
        if char not in RussianTextProcessor.ALPHABET:
            raise ValueError(f"Символ '{char}' не найден в русском алфавите")
        return RussianTextProcessor.ALPHABET.index(char)
    
    @staticmethod
    def number_to_letter(number):
        """Преобразование числа в букву"""
        return RussianTextProcessor.ALPHABET[number % RussianTextProcessor.ALPHABET_LENGTH]
    
    @staticmethod
    def remove_duplicates(text):
        """Удаление дубликатов с сохранением порядка"""
        seen = set()
        result = []
        for char in text:
            if char not in seen:
                seen.add(char)
                result.append(char)
        return ''.join(result)