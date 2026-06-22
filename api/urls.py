from django.urls import path
from . import views

urlpatterns = [
    path('fortune/', views.fortune_cookie),
    path('random/', views.random_number),
    path('random/range/', views.random_number_range),
    path('random/set/', views.random_number_set),
    path('poems/random/', views.random_poem),
    path('poems/random/author/<str:author>/', views.random_poem_by_author),
    path('poems/random/theme/<str:theme>/', views.random_poem_by_theme),
    path('poems/titles/author/<str:author>/', views.poem_titles_by_author),
    path('poems/authors/', views.all_authors),
    path('poems/themes/', views.all_themes),
    path('poems/titles/theme/<str:theme>/', views.poem_titles_by_theme),
]