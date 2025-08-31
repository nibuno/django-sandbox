from django.db import models


class Document(models.Model):
    file = models.FileField("ファイル", upload_to="uploads/")
    created_at = models.DateTimeField(verbose_name="作成日時", auto_now_add=True)
    updated_at = models.DateTimeField(verbose_name="更新日時", auto_now=True)

    class Meta:
        verbose_name = "ドキュメント"
        verbose_name_plural = "ドキュメント"
        db_table = "documents"

    def __str__(self):
        return self.file.name
