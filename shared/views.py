from django.shortcuts import render

from products.models import Product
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


def home_view(request):
    products = Product.objects.all()[:8]
    context = {'products': products}
    context.update(_page_context('home'))
    return render(request, 'shared/home.html', context)


# Category pages
def category_view(request):
    products = Product.objects.select_related('category').order_by('-created_at')
    context = {'products': products}
    context.update(_page_context('category'))
    return render(request, 'categories/category-list.html', context)


def category_list_view(request):
    products = Product.objects.select_related('category').order_by('-created_at')
    context = {'products': products}
    context.update(_page_context('category-list'))
    return render(request, 'categories/category-list.html', context)


# Cart and Checkout
def cart_view(request):
    return render(request, 'shared/cart.html', _page_context('cart'))


def checkout_view(request):
    return render(request, 'shared/checkout.html', _page_context('checkout'))


# Dashboard
def dashboard_view(request):
    return render(request, 'shared/dashboard.html', _page_context('dashboard'))


# Elements
def elements_list_view(request):
    return render(request, 'elements/list.html', _page_context('elements'))


def element_accordions_view(request):
    return render(request, 'elements/accordions.html', _page_context('elements-accordions'))


def element_banners_view(request):
    return render(request, 'elements/banners.html', _page_context('elements-banners'))


def element_blog_posts_view(request):
    return render(request, 'elements/blog-posts.html', _page_context('elements-blog-posts'))


def element_buttons_view(request):
    return render(request, 'elements/buttons.html', _page_context('elements-buttons'))


def element_cta_view(request):
    return render(request, 'elements/cta.html', _page_context('elements-cta'))


def element_icon_boxes_view(request):
    return render(request, 'elements/icon-boxes.html', _page_context('elements-icon-boxes'))


def element_portfolio_view(request):
    return render(request, 'elements/portfolio.html', _page_context('elements-portfolio'))


def element_product_category_view(request):
    return render(request, 'elements/product-category.html', _page_context('elements-product-category'))


def element_products_view(request):
    return render(request, 'elements/products.html', _page_context('elements-products'))


def element_testimonials_view(request):
    return render(request, 'elements/testimonials.html', _page_context('elements-testimonials'))


def element_typography_view(request):
    return render(request, 'elements/typography.html', _page_context('elements-typography'))


def element_video_banners_view(request):
    return render(request, 'elements/video-banners.html', _page_context('elements-video-banners'))


def element_titles_view(request):
    return render(request, 'elements/titles.html', _page_context('elements-titles'))


def element_tabs_view(request):
    return render(request, 'elements/tabs.html', _page_context('elements-tabs'))
