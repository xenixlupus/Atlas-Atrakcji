from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import ArticlesForm
from .models import Articles, Attraction, Country


class NewsPermissionsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='secret123')
        self.other_user = User.objects.create_user(username='other', password='secret123')
        self.country = Country.objects.create(name='Japan test', slug='japan-test')
        self.attraction = Attraction.objects.create(
            country=self.country,
            name='Tokyo test',
            slug='tokyo-test',
        )
        self.article = Articles.objects.create(
            author=self.user,
            country=self.country,
            attraction=self.attraction,
            title='Test post',
            excerpt='Short excerpt',
            body='Post body',
        )

    def test_create_requires_login(self):
        response = self.client.get(reverse('news_create'))

        self.assertEqual(response.status_code, 302)
        self.assertIn('/login', response.url)

    def test_only_author_can_edit(self):
        self.client.login(username='other', password='secret123')

        response = self.client.get(reverse('news_update', args=[self.article.pk]))

        self.assertEqual(response.status_code, 403)


class ArticlesFormTests(TestCase):
    def setUp(self):
        self.country = Country.objects.create(name='Italy test', slug='italy-test')
        self.other_country = Country.objects.create(name='Iceland test', slug='iceland-test')
        self.attraction = Attraction.objects.create(
            country=self.country,
            name='Rome test',
            slug='rome-test',
        )
        self.invalid_attraction = Attraction.objects.create(
            country=self.other_country,
            name='Golden Circle test',
            slug='golden-circle-test',
        )

    def test_form_rejects_attraction_from_other_country(self):
        form = ArticlesForm(data={
            'title': 'Entry',
            'excerpt': 'Excerpt',
            'body': 'Body',
            'country': self.country.pk,
            'attraction': self.invalid_attraction.pk,
        })

        self.assertFalse(form.is_valid())
        self.assertIn('attraction', form.errors)

    def test_form_accepts_valid_country_and_attraction(self):
        form = ArticlesForm(data={
            'title': 'Entry',
            'excerpt': 'Excerpt',
            'body': 'Body',
            'country': self.country.pk,
            'attraction': self.attraction.pk,
        })

        self.assertTrue(form.is_valid())
