

from django.shortcuts import render

movies = [
    {
        "id": 1,
        "title": "Avengers Endgame",
        "description": "Superheroes save the universe."
    },
    {
        "id": 2,
        "title": "Black Panther",
        "description": "King of Wakanda protects his people."
    },
    {
        "id": 3,
        "title": "Spider-Man",
        "description": "A young hero learns responsibility."
    }
]

def home(request):
    return render(request, 'home.html')

def movie_list(request):
    return render(request, 'movie_list.html', {'movies': movies})

def movie_detail(request, movie_id):
    movie = next((m for m in movies if m["id"] == movie_id), None)
    return render(request, 'movie_detail.html', {'movie': movie})

