from django.db import models


class Book(models.Model):
    """本モデル"""

    title = models.CharField("タイトル", max_length=200)
    author = models.CharField("著者", max_length=100)
    published_date = models.DateField("出版日", null=True, blank=True)
    isbn = models.CharField("ISBN", max_length=13, blank=True)

    class Meta:
        verbose_name = "本"
        verbose_name_plural = "本"
        db_table = "books"

    def __str__(self):
        return self.title
