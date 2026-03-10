from django.shortcuts import get_object_or_404, render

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


# Product pages
def products_view(request):
    products = Product.objects.select_related('category').order_by('-created_at')
    context = {'products': products}
    context.update(_page_context('product-list'))
    return render(request, 'categories/category-list.html', context)


def product_detail_view(request, product_id):
    product = get_object_or_404(
        Product.objects.select_related('category'),
        id=product_id,
    )
    related_products = (
        Product.objects
        .filter(category=product.category)
        .exclude(id=product.id)
        .order_by('-created_at')[:4]
    )
    context = {
        'product': product,
        'related_products': related_products,
    }
    context.update(_page_context('product-detail'))
    return render(request, 'products/product.html', context)


def products_list_view(request):
    return products_view(request)
