from django.shortcuts import redirect
from django.views.generic import ListView
from .models import Document
from django.shortcuts import render, get_object_or_404
from django.contrib import messages


class DocumentListView(ListView):
    """ドキュメント一覧"""

    model = Document
    template_name = "documents/list.html"
    context_object_name = "documents"

    def dispatch(self, request, *args, **kwargs):
        # ログインしていない場合は管理画面のログインにリダイレクト
        if not request.user.is_authenticated:
            return redirect("/admin/login/?next=" + request.path)
        return super().dispatch(request, *args, **kwargs)


def delete_document(request, pk):
    """ドキュメント削除"""
    # ログインしていない場合は管理画面のログインにリダイレクト
    if not request.user.is_authenticated:
        return redirect("/admin/login/?next=" + request.path)

    document = get_object_or_404(Document, pk=pk)

    if request.method == "POST":
        document.file.delete(save=False)  # ファイルを削除
        document.delete()  # レコードを削除
        messages.success(request, "ファイルが削除されました。")
        return redirect("document_list")

    return redirect("document_list")
