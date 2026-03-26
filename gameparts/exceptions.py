class FieldIndexError(IndexError):

    def __str__(self):
        return 'Введенное значение за границами игрового поля'
    
class CellOcupiedError(Exception):
    
    def __str__(self):
        return 'Попытка изменить занятую ячейку'