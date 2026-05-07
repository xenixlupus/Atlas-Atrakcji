from django import forms
from django.forms import ModelForm, Select, TextInput, Textarea, ClearableFileInput

from .models import Articles, Attraction, Country


class AttractionSelect(Select):
    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option = super().create_option(name, value, label, selected, index, subindex=subindex, attrs=attrs)

        if value:
            try:
                attraction_id = getattr(value, 'value', value)
                attraction = self.choices.queryset.get(pk=attraction_id)
                option['attrs']['data-country-id'] = str(attraction.country_id)
            except Attraction.DoesNotExist:
                pass

        return option


class ArticlesForm(ModelForm):
    class Meta:
        model = Articles
        fields = ['title', 'excerpt', 'body', 'wallpaper', 'country', 'attraction']
        widgets = {
            'title': TextInput(attrs={'class': 'form-control', 'placeholder': 'Temat wpisu'}),
            'excerpt': TextInput(attrs={'class': 'form-control', 'placeholder': 'Krótki opis wpisu'}),
            'body': Textarea(attrs={'class': 'form-control', 'placeholder': 'Treść wpisu', 'rows': 6}),
            'wallpaper': ClearableFileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'country': Select(attrs={'class': 'form-select', 'id': 'id_country'}),
            'attraction': AttractionSelect(attrs={'class': 'form-select', 'id': 'id_attraction'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['country'].queryset = Country.objects.all()
        self.fields['country'].empty_label = 'Wybierz kraj'
        self.fields['attraction'].queryset = Attraction.objects.select_related('country').all()
        self.fields['attraction'].empty_label = 'Wybierz atrakcję'

    def clean(self):
        cleaned_data = super().clean()
        country = cleaned_data.get('country')
        attraction = cleaned_data.get('attraction')

        if not country:
            self.add_error('country', 'Wybierz kraj.')

        if not attraction:
            self.add_error('attraction', 'Wybierz atrakcję.')

        if country and attraction and attraction.country_id != country.id:
            self.add_error('attraction', 'Wybrana atrakcja nie należy do wskazanego kraju.')

        return cleaned_data
