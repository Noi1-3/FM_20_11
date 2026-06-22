from rest_framework.decorators import api_view
from rest_framework.response import Response
import random
from .data import FORTUNES, POEMS

@api_view(['GET'])
def fortune_cookie(request):
    return Response({"prediction": random.choice(FORTUNES)})

@api_view(['GET'])
def random_number(request):
    return Response({"number": random.randint(1, 1000000)})

@api_view(['GET'])
def random_number_range(request):
    min_val = int(request.GET.get('min', 1))
    max_val = int(request.GET.get('max', 100))
    return Response({"number": random.randint(min_val, max_val)})

@api_view(['GET'])
def random_number_set(request):
    count = int(request.GET.get('count', 5))
    min_val = int(request.GET.get('min', 1))
    max_val = int(request.GET.get('max', 100))
    numbers = [random.randint(min_val, max_val) for _ in range(count)]
    return Response({"numbers": numbers})

@api_view(['GET'])
def random_poem(request):
    return Response(random.choice(POEMS))

@api_view(['GET'])
def random_poem_by_author(request, author):
    filtered_poems = [p for p in POEMS if p['author'].lower() == author.lower()]
    if filtered_poems:
        return Response(random.choice(filtered_poems))
    return Response({"error": "Author not found"}, status=404)

@api_view(['GET'])
def random_poem_by_theme(request, theme):
    filtered_poems = [p for p in POEMS if p['theme'].lower() == theme.lower()]
    if filtered_poems:
        return Response(random.choice(filtered_poems))
    return Response({"error": "Theme not found"}, status=404)

@api_view(['GET'])
def poem_titles_by_author(request, author):
    titles = [p['title'] for p in POEMS if p['author'].lower() == author.lower()]
    return Response({"author": author, "titles": titles})

@api_view(['GET'])
def all_authors(request):
    authors = list(set([p['author'] for p in POEMS]))
    return Response({"authors": authors})

@api_view(['GET'])
def all_themes(request):
    themes = list(set([p['theme'] for p in POEMS]))
    return Response({"themes": themes})

@api_view(['GET'])
def poem_titles_by_theme(request, theme):
    titles = [p['title'] for p in POEMS if p['theme'].lower() == theme.lower()]
    return Response({"theme": theme, "titles": titles})