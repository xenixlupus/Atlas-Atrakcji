from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect, render
from django.views.generic import DeleteView, DetailView, UpdateView

from .forms import ArticlesForm
from .models import Articles, Attraction, Country


def news_home(request):
    selected_country = request.GET.get('country', '')
    selected_attraction = request.GET.get('attraction', '')

    articles = Articles.objects.select_related('country', 'attraction', 'author').all()
    attractions = Attraction.objects.select_related('country').all()

    if selected_country:
        articles = articles.filter(country__slug=selected_country)
        attractions = attractions.filter(country__slug=selected_country)

    if selected_attraction:
        articles = articles.filter(attraction__slug=selected_attraction)

    context = {
        'news': articles,
        'countries': Country.objects.all(),
        'attractions': attractions,
        'selected_country': selected_country,
        'selected_attraction': selected_attraction,
    }
    return render(request, 'news/index.html', context)


@login_required
def news_create(request):
    if request.method == 'POST':
        form = ArticlesForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect('news_show', pk=article.pk)
    else:
        form = ArticlesForm()

    return render(request, 'news/create.html', {'form': form})


class NewsAuthorRequiredMixin(UserPassesTestMixin):
    raise_exception = True

    def test_func(self):
        article = self.get_object()
        return self.request.user.is_authenticated and article.author_id == self.request.user.id


class NewsDetailView(DetailView):
    model = Articles
    template_name = 'news/show.html'
    context_object_name = 'article'


class NewsUpdateView(LoginRequiredMixin, NewsAuthorRequiredMixin, UpdateView):
    model = Articles
    template_name = 'news/update.html'
    form_class = ArticlesForm


class NewsDeleteView(LoginRequiredMixin, NewsAuthorRequiredMixin, DeleteView):
    model = Articles
    template_name = 'news/delete.html'
    context_object_name = 'article'
    success_url = '/forum/'
