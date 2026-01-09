from django.db import models

"""Создаем модель класса отзывы"""
class Reviews(models.Model):
    # Автор отзыва
    review_author = models.CharField(max_length=30)
    text = models.TextField(blank=True)
    # оценка
    estimation = models.CharField(choices=[
        ('badly','плохо'),
        ('good','хорошо'),
        ('excellent','отлично'),
        
        
    ])
    def __str__(self) -> str:
        return self.review_author