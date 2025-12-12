from django.db import models


class ArticleStatus(models.IntegerChoices):
    """記事ステータス"""
    DRAFT = 1, "下書き"
    PUBLISHED = 2, "公開済"


class Article(models.Model):
    """ブログ記事"""
    title = models.CharField("タイトル", max_length=200)
    content = models.TextField("本文")
    published_at = models.DateTimeField("公開日時", null=True, blank=True)
    created_at = models.DateTimeField("作成日時", auto_now_add=True)
    updated_at = models.DateTimeField("更新日時", auto_now=True)

    class Meta:
        db_table = "articles"
        verbose_name = "記事"
        verbose_name_plural = "記事"

    def __str__(self):
        return self.title


def determine_article_status_return_article_status(article: Article) -> ArticleStatus:
    """記事のステータスを判定する

    返り値として、ArticleStatusを返すように記述

    article: 記事オブジェクト
    return: ArticleStatus
    """
    if article.published_at:
        # django-stubsが無いと、以下のエラーとなる
        # Incompatible return value type (got "tuple[int, str]", expected "ArticleStatus")  [return-value]
        return ArticleStatus.PUBLISHED
    # 上記と同じエラーが発生する
    return ArticleStatus.DRAFT


def determine_article_status_raises_(article: Article):
    """記事のステータスを判定する

    django-stubsが無いと怒られるケースだが、これでは実際には動作しない
    TODO: なぜなのかを調べる

    article: 記事オブジェクト
    return: ArticleStatus
    """
    if article.published_at:
        # django-stubsを導入すると、以下のエラーとなる
        # blogs/models.py:51: error: "ArticleStatus" object is not iterable  [misc]
        status, _ = ArticleStatus.PUBLISHED
        # django-stubsを導入すると、以下のエラーとなる
        # error: Cannot determine type of "status"  [has-type]
        return status
    # 上記と同じエラーが発生する
    status, _ = ArticleStatus.DRAFT
    return status



def determine_article_status_return_int(article: Article) -> int:
    """記事のステータスを判定する"""
    if article.published_at:
        # django-stubsが無いと、以下のエラーとなる
        # "tuple[int, str]" has no attribute "value"  [attr-defined]
        return ArticleStatus.PUBLISHED.value
    # 上記と同じエラーになる
    return ArticleStatus.DRAFT.value
