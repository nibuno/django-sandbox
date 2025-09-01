from django.shortcuts import redirect
from django.views.generic import ListView
from .models import Document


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
