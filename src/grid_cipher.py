# -*- coding: utf-8 -*-

from utils import RussianTextProcessor

class GridCipher:
    """Класс для шифрования с помощью решеток (метод Флейснера)"""
    
    def rotate_matrix(self, matrix, k, rotation):
        """
        Поворот матрицы k x k на заданный угол
        
        Args:
            matrix: исходная матрица
            k: размер матрицы
            rotation: 1-90°, 2-180°, 3-270°
            
        Returns:
            list: повернутая матрица
        """
        if rotation == 0:  # 0°
            return matrix
        elif rotation == 1:  # 90° по часовой
            return [[matrix[k-1-j][i] for j in range(k)] for i in range(k)]
        elif rotation == 2:  # 180°
            return [[matrix[k-1-i][k-1-j] for j in range(k)] for i in range(k)]
        elif rotation == 3:  # 270° по часовой (90° против)
            return [[matrix[j][k-1-i] for j in range(k)] for i in range(k)]
    
    def create_grille(self, k):
        """
        Создание решетки Флейснера размером 2k x 2k
        
        Args:
            k (int): параметр решетки
            
        Returns:
            list: матрица решетки
        """
        size = 2 * k
        
        # Создание базового квадрата k x k с числами 1 до k²
        base_square = []
        counter = 1
        for i in range(k):
            row = []
            for j in range(k):
                row.append(counter)
                counter += 1
            base_square.append(row)
        
        # Создание большой матрицы 2k x 2k
        large_grid = [[0 for _ in range(size)] for _ in range(size)]
        
        # Заполнение четырех квадрантов с поворотами
        # Верхний левый (оригинал)
        for i in range(k):
            for j in range(k):
                large_grid[i][j] = base_square[i][j]
        
        # Верхний правый (поворот на 90° по часовой)
        rotated_90 = self.rotate_matrix(base_square, k, 1)
        for i in range(k):
            for j in range(k):
                large_grid[i][j + k] = rotated_90[i][j]
        
        # Нижний правый (поворот на 180°)
        rotated_180 = self.rotate_matrix(base_square, k, 2)
        for i in range(k):
            for j in range(k):
                large_grid[i + k][j + k] = rotated_180[i][j]
        
        # Нижний левый (поворот на 270°)
        rotated_270 = self.rotate_matrix(base_square, k, 3)
        for i in range(k):
            for j in range(k):
                large_grid[i + k][j] = rotated_270[i][j]
        
        return large_grid
    
    def get_cutout_positions(self, k):
        """
        Получение позиций для записи текста в решетке
        
        Args:
            k (int): параметр решетки
            
        Returns:
            list: список позиций (row, col) для записи
        """
        grille = self.create_grille(k)
        positions = []
        
        # Поиск позиций чисел от 1 до k²
        for number in range(1, k*k + 1):
            for i in range(2*k):
                for j in range(2*k):
                    if grille[i][j] == number:
                        positions.append((i, j))
                        break
                else:
                    continue
                break
        
        return positions
    
    def encrypt(self, text, password, k):
        """
        Шифрование текста с помощью решетки
        
        Args:
            text (str): исходный текст
            password (str): пароль для перестановки столбцов
            k (int): параметр решетки
            
        Returns:
            str: зашифрованный текст
        """
        clean_text = RussianTextProcessor.prepare_text(text)
        clean_password = RussianTextProcessor.prepare_text(password)
        
        size = 2 * k
        total_cells = size * size
        
        # Дополнение текста до размера решетки
        if len(clean_text) < total_cells:
            padded_text = clean_text.ljust(total_cells, 'а')
        else:
            padded_text = clean_text[:total_cells]
        
        # Создание пустой сетки
        grid = [['' for _ in range(size)] for _ in range(size)]
        
        # Получение позиций для записи
        positions = self.get_cutout_positions(k)
        
        # Заполнение решетки через 4 поворота
        text_index = 0
        for rotation in range(4):
            start_index = rotation * k*k
            end_index = start_index + k*k
            
            if start_index < len(positions):
                current_positions = positions[start_index:end_index]
                
                for row, col in current_positions:
                    if text_index < len(padded_text):
                        grid[row][col] = padded_text[text_index]
                        text_index += 1
        
        # Обработка пароля для столбцов
        unique_password = RussianTextProcessor.remove_duplicates(clean_password)
        if len(unique_password) >= size:
            column_password = unique_password[:size]
        else:
            column_password = unique_password.ljust(size, 'а')
        
        # Определение порядка столбцов
        sorted_password = sorted(column_password)
        column_order = [sorted_password.index(char) for char in column_password]
        
        # Чтение по столбцам в новом порядке
        ciphertext = ''
        for col_index in column_order:
            for row in range(size):
                ciphertext += grid[row][col_index]
        
        return ciphertext.upper()
    
    def decrypt(self, ciphertext, password, k):
        """
        Дешифрование текста, зашифрованного решеткой
        
        Args:
            ciphertext (str): зашифрованный текст
            password (str): пароль для перестановки столбцов
            k (int): параметр решетки
            
        Returns:
            str: расшифрованный текст
        """
        clean_ciphertext = RussianTextProcessor.prepare_text(ciphertext)
        clean_password = RussianTextProcessor.prepare_text(password)
        
        size = 2 * k
        
        # Обработка пароля
        unique_password = RussianTextProcessor.remove_duplicates(clean_password)
        if len(unique_password) >= size:
            column_password = unique_password[:size]
        else:
            column_password = unique_password.ljust(size, 'а')
        
        # Определение порядка столбцов
        sorted_password = sorted(column_password)
        column_order = [sorted_password.index(char) for char in column_password]
        
        # Обратный порядок для дешифрования
        reverse_order = [0] * size
        for original_pos, new_pos in enumerate(column_order):
            reverse_order[new_pos] = original_pos
        
        # Восстановление сетки из столбцов
        grid = [['' for _ in range(size)] for _ in range(size)]
        
        text_index = 0
        for col_index in reverse_order:
            for row in range(size):
                if text_index < len(clean_ciphertext):
                    grid[row][col_index] = clean_ciphertext[text_index]
                    text_index += 1
        
        # Извлечение текста с использованием позиций решетки
        positions = self.get_cutout_positions(k)
        plaintext = ''
        
        for rotation in range(4):
            start_index = rotation * k*k
            end_index = start_index + k*k
            
            if start_index < len(positions):
                current_positions = positions[start_index:end_index]
                
                for row, col in current_positions:
                    plaintext += grid[row][col]
        
        return plaintext