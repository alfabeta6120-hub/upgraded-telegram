
from django.db import models

"""Создаем модель Author и берем импорт из Базы данных Django"""
class Author(models.Model):
    
    """Передает стандартные атрибуты"""
    
    name = models.CharField(max_length=20)
    # год рождения
    year_of_birth = models.CharField(max_length=10)
    # биография
    bio = models.TextField(blank=True)
    # страна
    country = models.CharField(max_length=15)
    
    """Передаем магический метот str"""
    def __str__(self) -> str:
        return self.name
    
     
    """Создаем класс жанр книги"""  
class Genre(models.Model):
    
    title = models.CharField(max_length=20,choices=[
        ('drama','драма' ),
        ('comedi','комедия'),
        ('fantastic','фантастика'),
    ])

    def __str__(self) -> str:
        return self.title
    
    
    """создаем класс тип книги"""
class  BookType(models.Model):
    
    book_type = models.CharField(max_length=100,choices=[
        ('glossy','глянцевая'),
        ('hardcover books','твердый переплет'),
        ('softcover books','мягкий переплет'),   
    ])
       
    def __str__(self) -> str:
         return self.book_type  

    """Создаем класс книга"""
class Book(models.Model):
    
    title = models.CharField(max_length=20)
    
    """Эти атрибуты передаются по первичному ключу"""
    book_type = models.ManyToManyField(BookType,blank=True)
    author = models.ForeignKey(Author,on_delete=models.CASCADE)
    genre = models.ManyToManyField(Genre,blank=True)
    
    def __str__(self) -> str:
        return self.title