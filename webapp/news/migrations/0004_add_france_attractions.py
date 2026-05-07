from django.db import migrations


def seed_france_attractions(apps, schema_editor):
    Country = apps.get_model('news', 'Country')
    Attraction = apps.get_model('news', 'Attraction')

    france, _ = Country.objects.get_or_create(name='Francja', slug='francja')

    attractions = [
        ('Wieża Eiffla', 'wieza-eiffla'),
        ('Louvre Museum', 'louvre-museum'),
        ('Mont-Saint-Michel', 'mont-saint-michel'),
    ]

    for name, slug in attractions:
        Attraction.objects.get_or_create(country=france, name=name, slug=slug)


class Migration(migrations.Migration):
    dependencies = [
        ('news', '0003_add_more_countries'),
    ]

    operations = [
        migrations.RunPython(seed_france_attractions, migrations.RunPython.noop),
    ]
