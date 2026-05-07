from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import Http404
from django.shortcuts import redirect, render

ATTRACTION_PAGES = {
    'france': {
        'eiffel-tower': {
            'name': 'Wieża Eiffla',
            'image': 'anthony-delanoix-Q0-fOL2nqZc-unsplash.jpg',
            'media_class': 'attraction-hero-media--portrait',
            'image_class': 'attraction-hero-media__image--eiffel',
            'intro': 'Wieża Eiffla (fr. Tour Eiffel) to żelazna konstrukcja kratowa na Polu Marsowym w Paryżu, jeden z najbardziej rozpoznawalnych symboli Francji i światowej architektury. Wzniesiona w 1889 roku jako brama wejściowa na Wystawę Światową 1889, dziś jest najczęściej odwiedzanym płatnym zabytkiem na świecie i co roku przyciąga około 7 milionów turystów.',
            'facts': [
                'Lokalizacja: Champ de Mars, 7. dzielnica Paryża',
                'Wysokość: 330 m z anteną',
                'Projektant: Gustave Eiffel',
                'Budowa: 1887-1889',
                'Poziomy dla zwiedzających: 3 tarasy i 2 restauracje',
            ],
            'sections': [
                {
                    'title': 'Historia i konstrukcja',
                    'paragraphs': [
                        'Wieża powstała w ciągu dwóch lat z ponad 18 000 elementów kutego żelaza połączonych 2,5 milionem nitów. Po ukończeniu była najwyższą budowlą świata, aż do powstania Chrysler Building w Nowym Jorku.',
                        'Początkowo konstrukcja była krytykowana przez część artystów, ale szybko stała się ikoną nowoczesności. Dzięki wykorzystaniu anten radiowych uniknęła planowanej rozbiórki w 1909 roku.',
                    ],
                },
                {
                    'title': 'Zwiedzanie i atrakcje',
                    'paragraphs': [
                        'Wieża ma trzy poziomy dostępne dla publiczności. Na pierwszym znajduje się kawiarnia, sklep z pamiątkami i przestrzeń dla odwiedzających, a na drugim taras widokowy oraz restauracja Le Jules Verne.',
                        'Na szczycie, 276 metrów nad ziemią, działa bar z szampanem oraz zrekonstruowane biuro Gustave’a Eiffla. Każdego wieczoru konstrukcja rozświetla się pokazem 20 000 migoczących lamp.',
                    ],
                },
                {
                    'title': 'Znaczenie i okolice',
                    'paragraphs': [
                        'Wieża Eiffla symbolizuje innowacyjność techniczną końca XIX wieku i jest jednym z najbardziej fotografowanych obiektów na świecie. To również miejsce wydarzeń kulturalnych i ważny element panoramy Paryża.',
                        'W najbliższym otoczeniu znajdują się Champ de Mars, Jardins du Trocadéro oraz muzea Musée du Quai Branly i Cité de l’Architecture et du Patrimoine.',
                    ],
                },
            ],
        },
        'louvre-museum': {
            'name': 'Louvre Museum',
            'image': 'gloria-villa-GjYw5xyMI3w-unsplash.jpg',
            'intro': 'Muzeum Louvre Museum (Musée du Louvre) to największe i najczęściej odwiedzane muzeum sztuki na świecie, mieszczące się w dawnej rezydencji królewskiej w centrum Paryża. Jego kolekcja obejmuje ponad 35 000 dzieł od starożytnych cywilizacji po XIX wiek, a znakiem rozpoznawczym stała się szklana piramida projektu I.M. Peia z 1989 roku.',
            'facts': [
                'Lokalizacja: Rue de Rivoli, 1. dzielnica Paryża',
                'Otwarcie jako muzeum: 1793',
                'Powierzchnia ekspozycyjna: około 73 000 m²',
                'Roczni odwiedzający: ponad 8,9 mln w 2023 roku',
                'Najbardziej znane dzieła: Mona Lisa, Wenus z Milo, Nike z Samotraki',
            ],
            'sections': [
                {
                    'title': 'Historia i architektura',
                    'paragraphs': [
                        'Początki kompleksu sięgają 1190 roku, gdy król Filip II August wzniósł w tym miejscu fortecę obronną. W XVI wieku Franciszek I rozpoczął przekształcanie jej w pałac renesansowy, gromadząc królewskie zbiory sztuki.',
                        'Po rewolucji francuskiej, w 1793 roku, pałac otwarto dla publiczności jako muzeum narodowe. W 1989 roku modernizację zwieńczyła szklana piramida na dziedzińcu Cour Napoléon, która stała się symbolem nowoczesnego oblicza Louvru.',
                    ],
                },
                {
                    'title': 'Zbiory i działy',
                    'paragraphs': [
                        'Louvre dzieli się na trzy skrzydła: Denon, Sully i Richelieu, oraz osiem działów tematycznych obejmujących między innymi starożytności egipskie, greckie, rzymskie, sztukę islamu, malarstwo i sztukę dekoracyjną.',
                        'Wśród arcydzieł znajdują się Mona Lisa Leonarda da Vinci, Wolność wiodąca lud na barykady Delacroix, Ślub w Kanie Veronese’a, Kodeks Hammurabiego i Galeria Apollina z klejnotami królewskimi.',
                    ],
                },
                {
                    'title': 'Zwiedzanie i znaczenie',
                    'paragraphs': [
                        'Główne wejście prowadzi przez Piramidę Louvru do hali Napoléon, ale dostępne są także wejścia Carrousel du Louvre i Porte des Lions. Muzeum jest czynne od środy do poniedziałku, z dłuższymi godzinami w środy i piątki.',
                        'Louvre pozostaje symbolem francuskiego dziedzictwa i jednym z najważniejszych punktów odniesienia dla światowego muzealnictwa, łącząc historię, sztukę i nowoczesność.',
                    ],
                },
            ],
        },
        'mont-saint-michel': {
            'name': 'Mont-Saint-Michel',
            'image': 'jordi-vich-navarro-CAkdQ1z1SOQ-unsplash.jpg',
            'intro': 'Mont-Saint-Michel to skalista wyspa pływowa położona w Normandii, znana z malowniczego opactwa benedyktyńskiego górującego nad średniowiecznym miasteczkiem. To jeden z najbardziej rozpoznawalnych zabytków Francji i symbol dziedzictwa kulturowego wpisany na listę UNESCO.',
            'facts': [
                'Lokalizacja: Normandia, Francja',
                'Data założenia opactwa: około 708 roku',
                'Status UNESCO: od 1979 roku',
                'Typ: wyspa pływowa i sanktuarium pielgrzymkowe',
                'Główna atrakcja: opactwo św. Michała Archanioła',
            ],
            'sections': [
                {
                    'title': 'Historia i znaczenie',
                    'paragraphs': [
                        'Korzenie Mont-Saint-Michel sięgają VIII wieku, gdy biskup Aubert z Avranches zbudował tu sanktuarium ku czci św. Michała Archanioła. W średniowieczu miejsce stało się ważnym ośrodkiem pielgrzymkowym i twierdzą o strategicznym znaczeniu wojskowym.',
                        'Podczas wojny stuletniej wyspa nigdy nie została zdobyta przez Anglików, co dodatkowo wzmocniło jej legendę niezdobytej świętości i odporności.',
                    ],
                },
                {
                    'title': 'Architektura i krajobraz',
                    'paragraphs': [
                        'Kompleks opactwa wznosi się spiralnie wokół skalistego wzniesienia, łącząc funkcję sakralną i obronną. Budowle reprezentują style od romańskiego po gotycki, z dominującą sylwetką kościoła opactwa na szczycie.',
                        'U podnóża znajdują się średniowieczne mury, wąskie uliczki i domy dawnych rzemieślników. Całość tworzy wyjątkowy pejzaż architektoniczny i historyczny.',
                    ],
                },
                {
                    'title': 'Pływy i turystyka',
                    'paragraphs': [
                        'Wyspa słynie z wyjątkowo dużych pływów, przy których różnica poziomu wody może przekraczać 14 metrów. Podczas odpływu można dojść pieszo z lądu, a podczas przypływu wyspa staje się odcięta od kontynentu.',
                        'Dziś Mont-Saint-Michel przyciąga kilka milionów turystów rocznie i pozostaje zarówno miejscem życia religijnego, jak i jednym z najbardziej rozpoznawalnych widoków całej Francji.',
                    ],
                },
            ],
        },
    }
}


def make_attraction(name, slug, has_page=False, description=''):
    return {
        'name': name,
        'slug': slug,
        'has_page': has_page,
        'description': description,
    }


COUNTRIES = [
    {
        'name': 'Włochy',
        'slug': 'italy',
        'continent': 'Europa',
        'tagline': 'Sztuka, kuchnia i miasta pełne historii.',
        'best_time': 'kwiecień - czerwiec',
        'attractions': [
            make_attraction('Rzym i Koloseum', 'rome-colosseum', False, 'Ikoniczny amfiteatr i historyczne centrum miasta robią wrażenie o każdej porze dnia.'),
            make_attraction('Wenecja z placem św. Marka', 'venice-st-marks-square', False, 'Kanały, pałace i słynny plac tworzą jeden z najbardziej romantycznych widoków w Europie.'),
            make_attraction('Wybrzeże Amalfi', 'amalfi-coast', False, 'Malownicza trasa nad klifami prowadzi przez kolorowe miasteczka i panoramy Morza Tyrreńskiego.'),
        ],
    },
    {
        'name': 'Francja',
        'slug': 'france',
        'continent': 'Europa',
        'tagline': 'Klasyczne miasta, winnice i alpejskie krajobrazy.',
        'best_time': 'maj - czerwiec',
        'attractions': [
            make_attraction('Wieża Eiffla', 'eiffel-tower', True),
            make_attraction('Louvre Museum', 'louvre-museum', True),
            make_attraction('Mont-Saint-Michel', 'mont-saint-michel', True),
        ],
    },
    {
        'name': 'Hiszpania',
        'slug': 'spain',
        'continent': 'Europa',
        'tagline': 'Słońce, architektura i nadmorski klimat.',
        'best_time': 'maj - wrzesień',
        'attractions': [
            make_attraction('Barcelona i Sagrada Familia', 'barcelona-sagrada-familia', False, 'Najsłynniejsza bazylika Gaudíego przyciąga niezwykłą formą i detalami.'),
            make_attraction('Sewilla i Plaza de España', 'seville-plaza-de-espana', False, 'Monumentalny plac i andaluzyjska atmosfera sprawiają, że to jedno z najpiękniejszych miast Hiszpanii.'),
            make_attraction('Majorka i zatoka Cala dOr', 'mallorca-cala-dor', False, 'Turkusowa woda i kameralne plaże przyciągają tu na spokojny wypoczynek.'),
        ],
    },
    {
        'name': 'Grecja',
        'slug': 'greece',
        'continent': 'Europa',
        'tagline': 'Wyspy, starożytne zabytki i śródziemnomorska atmosfera.',
        'best_time': 'maj - wrzesień',
        'attractions': [
            make_attraction('Ateny i Akropol', 'athens-acropolis', False, 'Wzgórze z Partenonem pozwala poczuć klimat starożytnej Grecji w samym sercu miasta.'),
            make_attraction('Santorini i Oia', 'santorini-oia', False, 'Białe domy na klifach i zachody słońca nad kalderą są wizytówką wyspy.'),
            make_attraction('Meteory', 'meteora', False, 'Klasztory zawieszone na skałach tworzą jeden z najbardziej niezwykłych krajobrazów w kraju.'),
        ],
    },
    {
        'name': 'Islandia',
        'slug': 'iceland',
        'continent': 'Europa',
        'tagline': 'Wodospady, gejzery i surowe krajobrazy północy.',
        'best_time': 'czerwiec - wrzesień',
        'attractions': [
            make_attraction('Złoty Krąg', 'golden-circle', False, 'Klasyczna trasa prowadzi przez gejzery, wodospady i miejsce dawnych zgromadzeń islandzkiego parlamentu.'),
            make_attraction('Laguna lodowcowa Jokulsarlon', 'jokulsarlon', False, 'Pływające bryły lodu i spokojna tafla wody tworzą jeden z najbardziej filmowych widoków Islandii.'),
            make_attraction('Wodospad Skogafoss', 'skogafoss', False, 'Potężna ściana wody i mgła unosząca się nad rzeką robią duże wrażenie z bliska.'),
        ],
    },
    {
        'name': 'Norwegia',
        'slug': 'norway',
        'continent': 'Europa',
        'tagline': 'Fiordy, góry i drogi z epickimi widokami.',
        'best_time': 'czerwiec - sierpień',
        'attractions': [
            make_attraction('Geirangerfjord', 'geirangerfjord', False, 'Słynny fiord zachwyca stromymi zboczami, wodospadami i rejsami z widokiem na surową naturę.'),
            make_attraction('Lofoty', 'lofoten', False, 'Rybackie wioski, góry i plaże tworzą krajobraz, który trudno pomylić z jakimkolwiek innym.'),
            make_attraction('Trolltunga', 'trolltunga', False, 'Charakterystyczna skalna półka jest jednym z najbardziej spektakularnych punktów widokowych w Norwegii.'),
        ],
    },
    {
        'name': 'Japonia',
        'slug': 'japan',
        'continent': 'Azja',
        'tagline': 'Neonowe metropolie, świątynie i widoki na Fuji.',
        'best_time': 'marzec - maj',
        'attractions': [
            make_attraction('Tokio i dzielnica Shibuya', 'tokyo-shibuya', False, 'Energia miasta, neonowe ulice i słynne skrzyżowanie pokazują nowoczesne oblicze Japonii.'),
            make_attraction('Kioto z kompleksami świątynnymi', 'kyoto-temples', False, 'Dawna stolica zachwyca ogrodami, drewnianą architekturą i spokojem tradycyjnych świątyń.'),
            make_attraction('Góra Fuji i jeziora Fuji Five Lakes', 'mount-fuji-five-lakes', False, 'Najbardziej rozpoznawalny szczyt Japonii najlepiej prezentuje się z punktów widokowych wokół jezior.'),
        ],
    },
    {
        'name': 'Tajlandia',
        'slug': 'thailand',
        'continent': 'Azja',
        'tagline': 'Świątynie, plaże i uliczne jedzenie.',
        'best_time': 'listopad - marzec',
        'attractions': [
            make_attraction('Bangkok i Wielki Pałac Królewski', 'bangkok-grand-palace', False, 'Złocone świątynie i tętniące życiem ulice dobrze oddają charakter stolicy.'),
            make_attraction('Phi Phi Islands', 'phi-phi-islands', False, 'Wapienne skały i przejrzysta woda sprawiają, że to jeden z najbardziej pocztówkowych zakątków Tajlandii.'),
            make_attraction('Chiang Mai i Wat Phra That Doi Suthep', 'chiang-mai-doi-suthep', False, 'Świątynia na wzgórzu pozwala połączyć panoramę miasta z klimatem północnej Tajlandii.'),
        ],
    },
    {
        'name': 'Indonezja',
        'slug': 'indonesia',
        'continent': 'Azja',
        'tagline': 'Wyspy, wulkany i tropikalny klimat.',
        'best_time': 'maj - wrzesień',
        'attractions': [
            make_attraction('Bali i tarasy ryżowe Tegallalang', 'bali-tegallalang', False, 'Soczysta zieleń tarasów i klimat wyspy przyciągają miłośników natury i relaksu.'),
            make_attraction('Świątynia Borobudur', 'borobudur', False, 'Monumentalna buddyjska świątynia imponuje skalą i położeniem wśród jawajskich wzgórz.'),
            make_attraction('Park Narodowy Komodo', 'komodo-national-park', False, 'Rejsy między wyspami i spotkania z waranami to jedna z najbardziej wyjątkowych atrakcji kraju.'),
        ],
    },
    {
        'name': 'Chiny',
        'slug': 'china',
        'continent': 'Azja',
        'tagline': 'Wielkie miasta, zabytki i ogromna różnorodność regionów.',
        'best_time': 'kwiecień - maj',
        'attractions': [],
    },
    {
        'name': 'Zjednoczone Emiraty Arabskie',
        'slug': 'united-arab-emirates',
        'continent': 'Azja',
        'tagline': 'Nowoczesne miasta, pustynne krajobrazy i luksusowe kurorty.',
        'best_time': 'listopad - marzec',
        'attractions': [
            make_attraction('Dubaj i Burj Khalifa', 'dubai-burj-khalifa', False, 'Najwyższy budynek świata oferuje panoramę miasta pełnego futurystycznej architektury.'),
            make_attraction('Abu Zabi i Wielki Meczet Szejka Zajida', 'abu-dhabi-sheikh-zayed-mosque', False, 'Biały meczet zachwyca rozmachem, detalami i eleganckim wnętrzem.'),
            make_attraction('Safari na pustyni', 'desert-safari', False, 'Przejażdżka po wydmach i wieczór na pustyni to klasyczne doświadczenie w Emiratach.'),
        ],
    },
    {
        'name': 'Maroko',
        'slug': 'morocco',
        'continent': 'Afryka',
        'tagline': 'Kolorowe medyny, pustynia i atlantyckie wybrzeże.',
        'best_time': 'marzec - maj',
        'attractions': [
            make_attraction('Marrakesz i ogród Majorelle', 'marrakesh-majorelle', False, 'Tętniąca medyna i słynny ogród pokazują najbardziej kolorowe oblicze Maroka.'),
            make_attraction('Sahara w okolicach Merzougi', 'merzouga-sahara', False, 'Złote wydmy i nocleg na pustyni to jedna z najbardziej pamiętnych przygód w kraju.'),
            make_attraction('Chefchaouen', 'chefchaouen', False, 'Niebieskie uliczki górskiego miasteczka przyciągają spokojem i fotogenicznym klimatem.'),
        ],
    },
    {
        'name': 'Egipt',
        'slug': 'egypt',
        'continent': 'Afryka',
        'tagline': 'Piramidy, Nil i kurorty nad Morzem Czerwonym.',
        'best_time': 'październik - kwiecień',
        'attractions': [
            make_attraction('Piramidy w Gizie', 'giza-pyramids', False, 'Najbardziej znany zespół starożytnych zabytków nadal robi ogromne wrażenie skalą.'),
            make_attraction('Luksor i Dolina Królów', 'luxor-valley-of-the-kings', False, 'Świątynie i grobowce faraonów pokazują najcenniejsze skarby dawnego Egiptu.'),
            make_attraction('Hurghada', 'hurghada', False, 'Słoneczne plaże i rafy Morza Czerwonego przyciągają miłośników wypoczynku i nurkowania.'),
        ],
    },
    {
        'name': 'RPA',
        'slug': 'south-africa',
        'continent': 'Afryka',
        'tagline': 'Safari, wybrzeże i miasta między oceanami.',
        'best_time': 'wrzesień - listopad',
        'attractions': [
            make_attraction('Kapsztad i Góra Stołowa', 'cape-town-table-mountain', False, 'Połączenie miejskiego klimatu z widokami z charakterystycznej góry to znak rozpoznawczy RPA.'),
            make_attraction('Park Narodowy Krugera', 'kruger-national-park', False, 'Jedno z najlepszych miejsc w Afryce, by zobaczyć dzikie zwierzęta podczas safari.'),
            make_attraction('Przylądek Dobrej Nadziei', 'cape-of-good-hope', False, 'Surowe klify i oceaniczne panoramy tworzą widowiskowy koniec Półwyspu Przylądkowego.'),
        ],
    },
    {
        'name': 'USA',
        'slug': 'usa',
        'continent': 'Ameryka',
        'tagline': 'Parki narodowe, wielkie miasta i roadtripy.',
        'best_time': 'kwiecień - październik',
        'attractions': [
            make_attraction('Nowy Jork i Times Square', 'new-york-times-square', False, 'Ikoniczne wieżowce, światła reklam i tempo miasta robią wrażenie od pierwszej chwili.'),
            make_attraction('Wielki Kanion', 'grand-canyon', False, 'Ogrom kanionu i punkty widokowe nad rzeką Kolorado należą do największych klasyków USA.'),
            make_attraction('Park Narodowy Yosemite', 'yosemite-national-park', False, 'Granitowe ściany, wodospady i leśne doliny przyciągają miłośników natury przez cały sezon.'),
        ],
    },
    {
        'name': 'Meksyk',
        'slug': 'mexico',
        'continent': 'Ameryka',
        'tagline': 'Kolorowe miasta, plaże i ślady dawnych cywilizacji.',
        'best_time': 'listopad - kwiecień',
        'attractions': [
            make_attraction('Chichén Itzá', 'chichen-itza', False, 'Jedno z najsłynniejszych miast Majów przyciąga monumentalną piramidą Kukulkana.'),
            make_attraction('Cancún i Riviera Maya', 'cancun-riviera-maya', False, 'Białe plaże i karaibska woda sprawiają, że to jeden z najpopularniejszych regionów wypoczynkowych.'),
            make_attraction('Meksyk i Centro Histórico', 'mexico-city-centro-historico', False, 'Historyczne centrum stolicy łączy zabytki, place i intensywny miejski klimat.'),
        ],
    },
    {
        'name': 'Brazylia',
        'slug': 'brazil',
        'continent': 'Ameryka',
        'tagline': 'Rio, dżungla i długie wybrzeże Atlantyku.',
        'best_time': 'maj - wrzesień',
        'attractions': [
            make_attraction('Rio de Janeiro i Chrystus Odkupiciel', 'rio-christ-the-redeemer', False, 'Panorama miasta z posągiem na wzgórzu Corcovado należy do najbardziej rozpoznawalnych na świecie.'),
            make_attraction('Wodospady Iguazú', 'iguazu-falls', False, 'Setki kaskad na granicy z Argentyną tworzą jeden z najbardziej widowiskowych krajobrazów Ameryki Południowej.'),
            make_attraction('Amazonia', 'amazon-rainforest', False, 'Rejs po dżungli pozwala zobaczyć zupełnie inne, dzikie oblicze Brazylii.'),
        ],
    },
    {
        'name': 'Peru',
        'slug': 'peru',
        'continent': 'Ameryka',
        'tagline': 'Andy, kultura Inków i trasy trekkingowe.',
        'best_time': 'maj - wrzesień',
        'attractions': [
            make_attraction('Machu Picchu', 'machu-picchu', False, 'Ruiny inkaskiego miasta położone wysoko w Andach są największą ikoną Peru.'),
            make_attraction('Cusco', 'cusco', False, 'Dawna stolica Inków zachwyca kamienną architekturą i klimatem górskiego miasta.'),
            make_attraction('Tęczowe Góry Vinicunca', 'vinicunca', False, 'Kolorowe zbocza na dużej wysokości są efektownym celem jednodniowej wyprawy.'),
        ],
    },
    {
        'name': 'Australia',
        'slug': 'australia',
        'continent': 'Oceania',
        'tagline': 'Surfing, outback i nowoczesne miasta nad oceanem.',
        'best_time': 'wrzesień - listopad',
        'attractions': [
            make_attraction('Sydney Opera House', 'sydney-opera-house', False, 'Najbardziej znany budynek Australii najlepiej prezentuje się na tle zatoki i Harbour Bridge.'),
            make_attraction('Wielka Rafa Koralowa', 'great-barrier-reef', False, 'Kolorowy podwodny świat przyciąga nurków i osoby szukające tropikalnych widoków.'),
            make_attraction('Uluru', 'uluru', False, 'Monumentalna skała w sercu outbacku robi największe wrażenie o wschodzie i zachodzie słońca.'),
        ],
    },
]


def group_countries_by_continent():
    grouped = {}
    for country in COUNTRIES:
        grouped.setdefault(country['continent'], []).append(country)

    continent_order = ['Europa', 'Azja', 'Afryka', 'Ameryka', 'Oceania']
    return [
        {'name': continent, 'countries': grouped.get(continent, [])}
        for continent in continent_order
        if grouped.get(continent)
    ]


def get_country_or_404(country_slug):
    for country in COUNTRIES:
        if country['slug'] == country_slug:
            return country
    raise Http404('Country not found')


def get_country_attraction_or_404(country, attraction_slug):
    for attraction in country['attractions']:
        if attraction['slug'] == attraction_slug:
            return attraction
    raise Http404('Attraction not found')


def build_generic_attraction_page(country, attraction):
    description = attraction.get('description') or country['tagline']
    return {
        'name': attraction['name'],
        'intro': f"{attraction['name']} to jedna z najpopularniejszych atrakcji w kraju {country['name']}, wybierana przez osoby szukające krótkiego i konkretnego planu zwiedzania.",
        'facts': [
            f'Kraj: {country["name"]}',
            f'Kontynent: {country["continent"]}',
            f'Najlepszy czas na podróż: {country["best_time"]}',
            f'Charakter miejsca: {description}',
        ],
        'sections': [
            {
                'title': 'Dlaczego warto',
                'paragraphs': [
                    description,
                    f"{country['name']} łączy tę atrakcję z klimatem całego kierunku, dlatego łatwo dodać ją do krótkiego city breaku albo dłuższej podróży objazdowej.",
                ],
            },
            {
                'title': 'Plan wizyty',
                'paragraphs': [
                    f"Najlepiej połączyć wizytę z okresem {country['best_time']}, kiedy warunki do zwiedzania są zwykle najbardziej komfortowe.",
                    f"To dobre miejsce na zdjęcia, spokojny spacer i zobaczenie jednego z najbardziej rozpoznawalnych punktów w kraju {country['name']}.",
                ],
            },
        ],
    }


def get_attraction_page_or_404(country_slug, attraction_slug):
    country = get_country_or_404(country_slug)
    attraction = get_country_attraction_or_404(country, attraction_slug)
    attraction_page = ATTRACTION_PAGES.get(country_slug, {}).get(attraction_slug)
    if not attraction_page:
        attraction_page = build_generic_attraction_page(country, attraction)

    return country, attraction_page


def build_home_context():
    featured_country = get_country_or_404('france')
    continents = group_countries_by_continent()

    return {
        'countries': COUNTRIES[:6],
        'continents': continents,
        'stats': [
            {'value': len(COUNTRIES), 'label': 'kraje w katalogu'},
            {'value': len(continents), 'label': 'kontynentów w podziale'},
            {'value': sum(len(country['attractions']) for country in COUNTRIES), 'label': 'atrakcji dodanych na start'},
        ],
        'featured_country': featured_country,
    }


def index(request):
    return render(request, 'main/index.html', build_home_context())


def countries(request):
    return render(request, 'main/countries.html', {
        'continents': group_countries_by_continent(),
    })


def attraction_detail(request, country_slug, attraction_slug):
    country, attraction = get_attraction_page_or_404(country_slug, attraction_slug)
    return render(request, 'main/attraction_detail.html', {
        'country': country,
        'attraction': attraction,
    })


def about(request):
    return render(request, 'main/about.html', {
        'reasons': [
            'Szybkie porównanie kilku krajów w jednym miejscu',
            'Skupienie na konkretnych atrakcjach zamiast ogólników',
            'Układ gotowy do dalszej rozbudowy o zdjęcia, filtry i szczegóły wyjazdu',
        ]
    })


def login_user(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        user = authenticate(username=request.POST['username'], password=request.POST['password'])
        if user is not None:
            login(request, user)
            if request.session.get('next'):
                return redirect(request.session.pop('next'))

            return redirect('home')

        messages.error(request, 'Invalid credentials')
        return redirect('login_user')

    if request.GET.get('next'):
        request.session['next'] = request.GET['next']

    return render(request, 'main/users/login.html')


def register(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST['username'].strip()
        email = request.POST['email'].strip()
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Ta nazwa użytkownika już istnieje.')
            return redirect('register_user')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Konto z tym adresem e-mail już istnieje.')
            return redirect('register_user')

        user = User.objects.create_user(username, email, password)
        login(request, user)
        return redirect('home')

    return render(request, 'main/users/register.html')


def logout_user(request):
    logout(request)
    return redirect('home')
