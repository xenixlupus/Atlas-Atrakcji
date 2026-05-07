from django.db import migrations


def seed_more_countries(apps, schema_editor):
    Country = apps.get_model('news', 'Country')

    countries = [
        ('Włochy', 'wlochy'),
        ('Francja', 'francja'),
        ('Hiszpania', 'hiszpania'),
        ('Grecja', 'grecja'),
        ('Islandia', 'islandia'),
        ('Norwegia', 'norwegia'),
        ('Japonia', 'japonia'),
        ('Tajlandia', 'tajlandia'),
        ('Indonezja', 'indonezja'),
        ('Chiny', 'chiny'),
        ('Zjednoczone Emiraty Arabskie', 'zjednoczone-emiraty-arabskie'),
        ('Maroko', 'maroko'),
        ('Egipt', 'egipt'),
        ('RPA', 'rpa'),
        ('USA', 'usa'),
        ('Meksyk', 'meksyk'),
        ('Brazylia', 'brazylia'),
        ('Peru', 'peru'),
        ('Australia', 'australia'),
    ]

    for name, slug in countries:
        Country.objects.get_or_create(name=name, slug=slug)


class Migration(migrations.Migration):
    dependencies = [
        ('news', '0002_travel_news_schema'),
    ]

    operations = [
        migrations.RunPython(seed_more_countries, migrations.RunPython.noop),
    ]
