from bs4 import BeautifulSoup
import requests
from .models import Post
from django.shortcuts import render
from django.views.generic import ListView

# class PostListView(ListView):
#     model = Post
#     template_name = 'post_list.html'
#     context_object_name = 'my_post_list'

def index(request):
    content = {'list': 'list'}
    return render(request, 'index.html', {'content': content})

def add(request):
    url = 'https://myrusakov.ru/python-tutorial.html'
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    uls = soup.find_all("li")

    for li in uls[50:55]:
        a_tag = li.find("a")
        if a_tag and a_tag.get('href') and a_tag.text.strip():
            title = a_tag.text[:100]
            link = a_tag['href']
            article  = requests.get('https://myrusakov.ru' + link)
            #print(f'get url: ' + 'https://myrusakov.ru/' + link)
            page_html = BeautifulSoup(article.content, "html.parser")
            page_html = page_html.get_text(strip=True, separator='   ')

            one_record = Post(title=title, content=page_html[3000:3500])
            one_record.save()

    content= 'записи добавлены'
    return render(request, 'add.html', {'content': content})


def list(request):
    records = Post.objects.all()
    return render(request, 'list.html', {'posts': records})

def delete(request):
    Post.objects.all().delete()
    content = {'list': 'Записи очищены'}
    return render(request, 'delete.html', {'content': content})


class PostListView(ListView):
    model = Post
    template_name = 'post_list.html'  # Optional: Django infers 'books/book_list.html' by default
    context_object_name = 'post_list'