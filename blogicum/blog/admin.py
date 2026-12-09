from django.contrib import admin

from .models import Category, Location, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'slug',
        'is_published',
        'created_at',
    )
    list_editable = ('is_published',)
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'description', 'slug')
    prepopulated_fields = {'slug': ('title',)}
    list_display_links = ('title',)
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'is_published',
        'created_at',
    )
    list_editable = ('is_published',)
    list_filter = ('is_published', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'category',
        'location',
        'pub_date',
        'is_published',
    )
    list_editable = ('is_published',)
    list_filter = (
        'is_published',
        'category',
        'location',
        'pub_date',
        'author',
    )
    search_fields = ('title', 'text')
    list_select_related = ('author', 'category', 'location')
    date_hierarchy = 'pub_date'
    ordering = ('-pub_date',)
    autocomplete_fields = ('category', 'location')
    readonly_fields = ('created_at',)
    fieldsets = (
        (None, {
            'fields': ('title', 'text', 'author'),
        }),
        ('Публикация', {
            'fields': ('pub_date', 'is_published'),
        }),
        ('Связи', {
            'fields': ('category', 'location'),
        }),
        ('Служебное', {
            'fields': ('created_at',),
        }),
    )
