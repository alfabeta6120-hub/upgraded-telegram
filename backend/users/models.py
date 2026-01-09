from django.db import models

"""Создаем класс пользователь"""
class User(models.Model):
    # передаем данные пользователя
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    email = models.EmailField()
    phone = models.CharField(max_length=12)

    
