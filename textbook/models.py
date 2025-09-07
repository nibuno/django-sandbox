from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse


class Textbook(models.Model):
    """教科書モデル

    validatorsを使用するためのサンプルコードとして実装

    """

    title = models.CharField(_("タイトル"), max_length=200)
    author = models.CharField(_("著者"), max_length=100)
    pages = models.PositiveIntegerField(
        _("ページ数"),
        validators=[MinValueValidator(1), MaxValueValidator(300)],
    )

    class Meta:
        verbose_name = _("教科書")
        verbose_name_plural = _("教科書一覧")
        db_table = "textbook"

    def __str__(self):
        return f"{self.title} by {self.author}"
