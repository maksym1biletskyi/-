from django.contrib import admin
from .models import Tag, Article, Comment


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'status', 'created_at', 'updated_at']
    list_filter = ['status', 'tags', 'author']
    search_fields = ['title', 'text']
    filter_horizontal = ['tags']
    raw_id_fields = ['author']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('author')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['article', 'author', 'created_at']
    list_filter = ['author', 'created_at']
    search_fields = ['text', 'author__username', 'article__title']
    raw_id_fields = ['article', 'author']
