from django.conf import settings
from django.db import models
from django.utils import timezone


class Country(models.Model):
    name = models.CharField('Country name', max_length=80, unique=True)
    slug = models.SlugField('Country slug', max_length=80, unique=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Country'
        verbose_name_plural = 'Countries'

    def __str__(self):
        return self.name


class Attraction(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='attractions')
    name = models.CharField('Attraction name', max_length=120)
    slug = models.SlugField('Attraction slug', max_length=120)

    class Meta:
        ordering = ['country__name', 'name']
        unique_together = ('country', 'slug')
        verbose_name = 'Attraction'
        verbose_name_plural = 'Attractions'

    def __str__(self):
        return f'{self.name} ({self.country.name})'


class Articles(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='articles',
    )
    country = models.ForeignKey(
        Country,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='articles',
    )
    attraction = models.ForeignKey(
        Attraction,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='articles',
    )
    title = models.CharField('Article title', max_length=100, null=False, blank=False)
    excerpt = models.CharField('Article excerpt', max_length=250, null=False, blank=False)
    body = models.TextField('Article body', null=False, blank=True)
    wallpaper = models.ImageField('Article wallpaper', upload_to='news/wallpapers/', null=True, blank=True)
    published_at = models.DateTimeField('Article published at', default=timezone.now, null=False, blank=False)

    class Meta:
        ordering = ['-published_at']
        verbose_name = 'Article'
        verbose_name_plural = 'Articles'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return f'/forum/{self.id}'
