from django import forms
from .models import Document


class DocumentCreateForm(forms.ModelForm):
    """ドキュメント作成用フォーム"""

    class Meta:
        model = Document
        fields = ["file"]
        widgets = {
            "file": forms.FileInput(attrs={"class": "form-control-file"}),
        }
