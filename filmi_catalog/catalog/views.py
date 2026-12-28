from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count
from .models import Genre, Movie
from .forms import MovieForm

def movie_list(request):
    query = request.GET.get('q')
    movies = Movie.objects.all()
    if query:
        movies = movies.filter(title__icontains=query)
    return render(request, 'catalog/movie_list.html', {'movies': movies, 'query': query})

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'catalog/movie_detail.html', {'movie': movie})

def genre_movies(request, pk):
    genre = get_object_or_404(Genre, pk=pk)
    movies = Movie.objects.filter(genre=genre)
    return render(request, 'catalog/genre_movies.html', {'genre': genre, 'movies': movies})

def genre_list(request):
    genres = Genre.objects.annotate(movie_count=Count('movie'))
    return render(request, 'catalog/genre_list.html', {'genres': genres})

def movie_add(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    else:
        form = MovieForm()
    return render(request, 'catalog/movie_form.html', {'form': form})

def movie_edit(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect('movie_detail', pk=movie.pk)
    else:
        form = MovieForm(instance=movie)
    return render(request, 'catalog/movie_form.html', {'form': form})

def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if request.method == 'POST':
        movie.delete()
        return redirect('movie_list')
    return render(request, 'catalog/movie_delete.html', {'movie': movie})