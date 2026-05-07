from django.shortcuts import render


def index(request):
    return render(request, 'forum/index.html', {
        'planned_sections': [
            'zmiany godzin otwarcia atrakcji',
            'remonty, zamknięcia i ograniczenia wejść',
            'nowe wystawy, wydarzenia sezonowe i trasy zwiedzania',
        ]
    })
