from django.db import models
from django.contrib.auth.models import User

class Reader(models.Model):
    # Связываем читателя с пользователем 
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    phone = models.CharField(max_length=20, verbose_name="Контактный телефон")
    email = models.EmailField(verbose_name="Email")
    registration_date = models.DateField(auto_now_add=True, verbose_name="Дата записи")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название книги")
    author = models.CharField(max_length=100, verbose_name="Автор")
    pub_year = models.IntegerField(verbose_name="Год издания")
    style = models.CharField(max_length=100, verbose_name="Стиль/Жанр")
    publisher = models.CharField(max_length=100, verbose_name="Издательство")
    
    # Наличие в библиотеке
    is_available = models.BooleanField(default=True, verbose_name="В наличии")
    
    # Связь: у одной книги может быть один читатель в текущий момент. 
    # У одного читателя может быть много книг 
    borrowed_by = models.ForeignKey(
        Reader, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='borrowed_books',
        verbose_name="У какого читателя находится"
    )

    def __str__(self):
        return self.title