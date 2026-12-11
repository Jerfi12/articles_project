import json

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Article
from .forms import ArticleForm


@require_http_methods(['GET', 'POST'])
def articles_api(request):
    if request.method == 'GET':
        articles = list(
            Article.objects.order_by('-created_at').values()
        )
        return JsonResponse(articles, safe=False)

    try:
        data = json.loads(request.body)
    except ValueError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    if not isinstance(data, dict):
        return JsonResponse({'error': 'Expected an object'}, status=400)

    form = ArticleForm(data)

    if form.is_valid():
        article = form.save()
        return JsonResponse({
            'id': article.id,
            'title': article.title,
            'content': article.content
        }, status=201)

    return JsonResponse({'errors': form.errors}, status=400)


@require_http_methods(['GET', 'PUT'])
def article_api(request, id):
    try:
        article = Article.objects.get(id=id)
    except Article.DoesNotExist:
        return JsonResponse({'error': 'Article not found'}, status=404)

    if request.method == 'GET':
        return JsonResponse({
            'id': article.id,
            'title': article.title,
            'content': article.content,
            'created_at': article.created_at,
            'updated_at': article.updated_at
        })

    try:
        data = json.loads(request.body)
    except ValueError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    if not isinstance(data, dict):
        return JsonResponse({'error': 'Expected an object'}, status=400)

    form = ArticleForm(data, instance=article)

    if form.is_valid():
        article = form.save()
        return JsonResponse({
            'id': article.id,
            'title': article.title,
            'content': article.content
        })

    return JsonResponse({'errors': form.errors}, status=400)