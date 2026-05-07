from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


def seed_countries_and_attractions(apps, schema_editor):
    Country = apps.get_model('news', 'Country')
    Attraction = apps.get_model('news', 'Attraction')

    countries = [
        (
            'Japonia',
            'japonia',
            [
                ('Tokio i dzielnica Shibuya', 'tokio-shibuya'),
                ('Kioto z kompleksami świątynnymi', 'kioto-swiatynie'),
                ('Góra Fuji i jeziora Fuji Five Lakes', 'gora-fuji-five-lakes'),
            ],
        ),
        (
            'Włochy',
            'wlochy',
            [
                ('Rzym i Koloseum', 'rzym-koloseum'),
                ('Wenecja z placem św. Marka', 'wenecja-sw-marka'),
                ('Wybrzeże Amalfi', 'wybrzeze-amalfi'),
            ],
        ),
        (
            'Islandia',
            'islandia',
            [
                ('Złoty Krąg', 'zloty-krag'),
                ('Laguna lodowcowa Jokulsarlon', 'jokulsarlon'),
                ('Wodospad Skogafoss', 'skogafoss'),
            ],
        ),
        (
            'Maroko',
            'maroko',
            [
                ('Marrakesz i ogród Majorelle', 'marrakesz-majorelle'),
                ('Sahara w okolicach Merzougi', 'sahara-merzouga'),
                ('Chefchaouen', 'chefchaouen'),
            ],
        ),
    ]

    for country_name, country_slug, attractions in countries:
        country, _ = Country.objects.get_or_create(name=country_name, slug=country_slug)
        for attraction_name, attraction_slug in attractions:
            Attraction.objects.get_or_create(
                country=country,
                name=attraction_name,
                slug=attraction_slug,
            )


class Migration(migrations.Migration):
    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('news', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Country',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=80, unique=True, verbose_name='Country name')),
                ('slug', models.SlugField(max_length=80, unique=True, verbose_name='Country slug')),
            ],
            options={
                'ordering': ['name'],
                'verbose_name': 'Country',
                'verbose_name_plural': 'Countries',
            },
        ),
        migrations.CreateModel(
            name='Attraction',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=120, verbose_name='Attraction name')),
                ('slug', models.SlugField(max_length=120, verbose_name='Attraction slug')),
                ('country', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='attractions', to='news.country')),
            ],
            options={
                'ordering': ['country__name', 'name'],
                'verbose_name': 'Attraction',
                'verbose_name_plural': 'Attractions',
                'unique_together': {('country', 'slug')},
            },
        ),
        migrations.AddField(
            model_name='articles',
            name='attraction',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='articles', to='news.attraction'),
        ),
        migrations.AddField(
            model_name='articles',
            name='author',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='articles', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='articles',
            name='country',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='articles', to='news.country'),
        ),
        migrations.AddField(
            model_name='articles',
            name='wallpaper',
            field=models.ImageField(blank=True, null=True, upload_to='news/wallpapers/', verbose_name='Article wallpaper'),
        ),
        migrations.AlterField(
            model_name='articles',
            name='published_at',
            field=models.DateTimeField(default=django.utils.timezone.now, verbose_name='Article published at'),
        ),
        migrations.RunPython(seed_countries_and_attractions, migrations.RunPython.noop),
    ]
