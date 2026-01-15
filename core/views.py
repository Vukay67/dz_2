from django.shortcuts import render

def main_page(request):
    from .data import anime_list

    search_name = request.GET.get('name')
    search_genres = request.GET.get('genres')

    if search_name == "": search_name = None
    if search_genres == "": search_genres = None

    if search_name is not None:
        anime_list = list(filter(lambda item: search_name in item['name'], anime_list))

    if search_genres is not None:
        anime_list = list(filter(lambda item: item['genres'] == search_genres, anime_list))

    if search_name is None:
        anime_list = list(filter(lambda item: item['genres'] == search_genres, anime_list))

    if search_genres is None:
        anime_list = list(filter(lambda item: search_name in item['name'], anime_list))

    from .data import top_5_action
    from .data import top_5_romantics
    from .data import top_5

    context = {
        'anime_list': anime_list,
        'top_5_action': top_5_action,
        'top_5_romantics': top_5_romantics,
        'top_5': top_5
    }

    return render(request, "main_page.html", context)

def catalog_page(request):
    from .data import anime_list

    search_name = request.GET.get('name')
    search_genres = request.GET.get('genres')

    if search_name == "": search_name = None
    if search_genres == "": search_genres = None

    if search_name is not None:
        anime_list = list(filter(lambda item: search_name in item['name'], anime_list))

    if search_genres is not None:
        anime_list = list(filter(lambda item: item['genres'] == search_genres, anime_list))

    context = {
        'anime_list': anime_list
    }

    return render(request, "catalog_page.html", context)

def contacts_page(request):
    return render(request, "contacts_page.html", {})

def error_page(request):
    return render(request, "error_page.html", {})