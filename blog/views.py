from django.shortcuts import render
from datetime import datetime

# Create your views here.

posts = [
    {
        'id': 1,
        'img_url': 'num1.jpeg',
        'title': 'nature at its beast',
        'body': 'Lorem ipsum dolor sit amet, consectetur adipisicing elit. Quas quos odio incidunt exercitationem sunt. Vel recusandae ea id quis impedit aliquam molestias eveniet suscipit ducimus. Explicabo assumenda obcaecati id optio!',
        'created_at': datetime(2026, 4, 7),
        'updated_at': None,
        'author': 'Mustafo'
    },
    {
        'id': 2,
        'img_url': 'num2.jpeg',
        'title': 'nature at its beast',
        'body': 'Lorem ipsum dolor sit amet, consectetur adipisicing elit. Quas quos odio incidunt exercitationem sunt. Vel recusandae ea id quis impedit aliquam molestias eveniet suscipit ducimus. Explicabo assumenda obcaecati id optio!',
        'created_at': datetime(2026, 4, 4),
        'updated_at': datetime(2026, 4, 7),
        'author': 'winner'
    },
    {
        'id': 3,
        'img_url': 'num3.jpeg',
        'title': 'nature at its beast',
        'body': 'Lorem ipsum dolor sit amet, consectetur adipisicing elit. Quas quos odio incidunt exercitationem sunt. Vel recusandae ea id quis impedit aliquam molestias eveniet suscipit ducimus. Explicabo assumenda obcaecati id optio!',
        'created_at': datetime(2026, 4, 1),
        'updated_at': datetime(2026, 4, 6),
        'author': 'Mustafo'
    },
    {
        'id': 4,
        'img_url': 'num1.jpeg',
        'title': 'nature at its beast',
        'body': 'Lorem ipsum dolor sit amet, consectetur adipisicing elit. Quas quos odio incidunt exercitationem sunt. Vel recusandae ea id quis impedit aliquam molestias eveniet suscipit ducimus. Explicabo assumenda obcaecati id optio!',
        'created_at': datetime(2026, 4, 7),
        'updated_at': None,
        'author': 'Mustafo'
    },
    {
        'id': 5,
        'img_url': 'num2.jpeg',
        'title': 'nature at its beast',
        'body': 'Lorem ipsum dolor sit amet, consectetur adipisicing elit. Quas quos odio incidunt exercitationem sunt. Vel recusandae ea id quis impedit aliquam molestias eveniet suscipit ducimus. Explicabo assumenda obcaecati id optio!',
        'created_at': datetime(2026, 4, 7),
        'updated_at': None,
        'author': 'Mustafo'
    },
    {
        'id': 6,
        'img_url': 'num3.jpeg',
        'title': 'nature at its beast',
        'body': 'Lorem ipsum dolor sit amet, consectetur adipisicing elit. Quas quos odio incidunt exercitationem sunt. Vel recusandae ea id quis impedit aliquam molestias eveniet suscipit ducimus. Explicabo assumenda obcaecati id optio!',
        'created_at': datetime(2026, 4, 7),
        'updated_at': None,
        'author': 'Mustafo'
    },
]

def home(request):
    context = {
        'posts': posts[-3:]
    }
    return render(request, 'blog/home.html', context)

def all_posts(request):
    context = {
        'posts': posts
    }
    return render(request, 'blog/posts.html', context)

def post(request, pk):
    post = None
    for p in posts:
        if p['id'] == pk:
            post = p
    context = {
        'post': post
    }
    return render(request, 'blog/post.html', context)