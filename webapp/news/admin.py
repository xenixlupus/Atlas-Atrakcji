from django.contrib import admin

from .models import Articles, Attraction, Country


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Attraction)
class AttractionAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'slug')
    list_filter = ('country',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Articles)
class ArticlesAdmin(admin.ModelAdmin):
    list_display = ('title', 'country', 'attraction', 'author', 'published_at')
    list_filter = ('country', 'attraction', 'published_at')
    search_fields = ('title', 'excerpt', 'body')
