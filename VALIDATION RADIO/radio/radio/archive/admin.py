from django.contrib import admin
from .models import Category, Language, AudioFile, Favorite, Playlist

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']
    ordering = ['name']

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'created_at']
    search_fields = ['name', 'code']
    ordering = ['name']

@admin.register(AudioFile)
class AudioFileAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'language', 'producer', 'uploaded_at']
    list_filter = ['category', 'language', 'uploaded_at']
    search_fields = ['title', 'producer']
    readonly_fields = ['uploaded_at', 'play_count']

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'audio_file', 'added_at']
    search_fields = ['user__username', 'audio_file__title']

@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'is_public', 'created_at']
    list_filter = ['is_public', 'created_at']
    search_fields = ['name', 'user__username']
