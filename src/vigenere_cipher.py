# -*- coding: utf-8 -*-

from utils import RussianTextProcessor

class VigenereCipher:
    """Класс для шифра Виженера"""
    
    def encrypt(self, text, keyword):
        """
        Шифрование текста методом Виженера
        
        Args:
            text (str): исходный текст
            keyword (str): ключевое слово
            
        Returns:
            str: зашифрованный текст
        """
        clean_text = RussianTextProcessor.prepare_text(text)
        clean_keyword = RussianTextProcessor.prepare_text(keyword)
        
        if not clean_keyword:
            return clean_text.upper()
        
        # Расширение ключевого слова до длины текста
        extended_key = (clean_keyword * (len(clean_text) // len(clean_keyword) + 1))[:len(clean_text)]
        
        ciphertext = ''
        for i in range(len(clean_text)):
            text_char = clean_text[i]
            key_char = extended_key[i]
            
            text_num = RussianTextProcessor.letter_to_number(text_char)
            key_num = RussianTextProcessor.letter_to_number(key_char)
            
            # Шифрование: (текст + ключ) mod длина_алфавита
            cipher_num = (text_num + key_num) % RussianTextProcessor.ALPHABET_LENGTH
            cipher_char = RussianTextProcessor.number_to_letter(cipher_num)
            
            ciphertext += cipher_char
        
        return ciphertext.upper()
    
    def decrypt(self, ciphertext, keyword):
        """
        Дешифрование текста, зашифрованного методом Виженера
        
        Args:
            ciphertext (str): зашифрованный текст
            keyword (str): ключевое слово
            
        Returns:
            str: расшифрованный текст
        """
        clean_ciphertext = RussianTextProcessor.prepare_text(ciphertext)
        clean_keyword = RussianTextProcessor.prepare_text(keyword)
        
        if not clean_keyword:
            return clean_ciphertext
        
        # Расширение ключевого слова
        extended_key = (clean_keyword * (len(clean_ciphertext) // len(clean_keyword) + 1))[:len(clean_ciphertext)]
        
        plaintext = ''
        for i in range(len(clean_ciphertext)):
            cipher_char = clean_ciphertext[i]
            key_char = extended_key[i]
            
            cipher_num = RussianTextProcessor.letter_to_number(cipher_char)
            key_num = RussianTextProcessor.letter_to_number(key_char)
            
            # Дешифрование: (шифртекст - ключ) mod длина_алфавита
            text_num = (cipher_num - key_num) % RussianTextProcessor.ALPHABET_LENGTH
            text_char = RussianTextProcessor.number_to_letter(text_num)
            
            plaintext += text_char
        
        return plaintext