from django import template

register = template.Library()


@register.simple_tag
def get_links():
    return [{
        'name': 'Start',
        'href': '/',
        'icon': 'fa-house',
    }, {
        'name': 'Kraje',
        'href': '/kraje',
        'icon': 'fa-earth-europe',
    }, {
        'name': 'O serwisie',
        'href': '/about',
        'icon': 'fa-address-card',
    }, {
        'name': 'Forum',
        'href': '/forum/',
        'icon': 'fa-comments',
    }, {
        'name': 'Dodaj post',
        'href': '/forum/create',
        'icon': 'fa-plus',
    }, {
        'name': 'Aktualności',
        'href': '/news/',
        'icon': 'fa-bullhorn',
    }]
