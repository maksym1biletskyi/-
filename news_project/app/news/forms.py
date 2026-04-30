from django import forms
from .models import Article, Comment, Tag


class ArticleForm(forms.ModelForm):
    """Форма для створення/редагування статті"""
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label='Теги'
    )

    class Meta:
        model = Article
        fields = ['title', 'text', 'image', 'status', 'tags']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Заголовок статті'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': 'Текст статті'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'title': 'Заголовок',
            'text': 'Текст',
            'image': 'Ілюстрація',
            'status': 'Статус',
        }


class CommentForm(forms.ModelForm):
    """Форма для додавання коментаря"""
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Ваш коментар...'
            }),
        }
        labels = {'text': 'Коментар'}
