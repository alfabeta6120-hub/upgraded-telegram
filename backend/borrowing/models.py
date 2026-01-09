from django.db import models
from books.models import Book
from users.models import User


"""Создаем класс экземпляр книги"""
class BookCopy(models.Model):
    
    # Инвентарный номер книги
    inventory_number = models.PositiveIntegerField()
    
    # Статус книги
    status = models.CharField(choices=[
        ('available','доступна'),
        ('issued','выдана'),
        ('repaired','ремонт')
    ])
    # Передаю класс книга по первичному ключу
    book = models.ForeignKey(Book,on_delete=models.CASCADE)
    
    # Количество книг
    quantity = models.CharField(max_length=5)
    
    def __str__(self) -> str:
        return self.quantity
    
    
"""Создаю класс выдача книги"""
class Borrowing(models.Model):
    
    # бронирование книг
    book_booking = models.CharField(choices=[
        ('Three days','три дня'),
        ('seven days','семь дней'),
    ])
        
    # Дата выдачи книги
    date_of_issue = models.DateTimeField(auto_now=True)
    
    # Срок сдачи книги
    deadline = models.DateTimeField(auto_now=True)
    
    # Штраф
    fine = models.PositiveIntegerField()
    
    """Передаю классы по первичному ключу"""
    bookCopy = models.ForeignKey(BookCopy,on_delete=models.CASCADE)   
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    
