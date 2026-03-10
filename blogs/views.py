from django.shortcuts import render

from blogs.models import BlogPost
from shared.models import ManagedPage


def _page_context(slug):
    page = (
        ManagedPage.objects
        .prefetch_related('sections')
        .filter(slug=slug, is_active=True)
        .first()
    )
    sections = page.sections.filter(is_active=True) if page else []
    return {
        'page_content': page,
        'page_sections': sections,
    }


def blogs_view(request):
    posts = BlogPost.objects.filter(is_published=True).select_related('category')
    context = {'posts': posts}
    context.update(_page_context('blog'))
    return render(request, 'blogs/blog.html', context)


def blog_single_view(request):
    post = (
        BlogPost.objects
        .filter(is_published=True)
        .select_related('category')
        .first()
    )
    context = {'post': post}
    context.update(_page_context('blog-single'))
    return render(request, 'single.html', context)
