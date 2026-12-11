from django.contrib import admin
from django.utils.html import format_html

from blog.models import Category, Comment, Location, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'created_at')
    list_editable = ('is_published',)
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'description', 'slug')
    prepopulated_fields = {'slug': ('title',)}
    list_display_links = ('title',)
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published', 'created_at')
    list_editable = ('is_published',)
    list_filter = ('is_published', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'author', 'category', 'location',
        'pub_date', 'is_published', 'image_preview',
    )
    list_editable = ('is_published',)
    list_filter = (
        'is_published', 'category', 'location', 'pub_date', 'author',
    )
    search_fields = ('title', 'text')
    list_select_related = ('author', 'category', 'location')
    date_hierarchy = 'pub_date'
    ordering = ('-pub_date',)
    autocomplete_fields = ('category', 'location')
    readonly_fields = ('created_at',)

    @admin.display(description='Миниатюра')
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" />',
                obj.image.url,
            )
        return '—'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'author', 'text', 'created_at')
    list_filter = ('created_at', 'author')
    search_fields = ('text', 'post__title', 'author__username')
    list_select_related = ('post', 'author')
    readonly_fields = ('created_at',)
