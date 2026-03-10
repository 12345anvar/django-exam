
from django.urls import path

from shared.views import (
    home_view, category_view, category_list_view,
    cart_view, checkout_view, dashboard_view,
    elements_list_view,
    element_accordions_view,
    element_banners_view,
    element_blog_posts_view,
    element_buttons_view,
    element_cta_view,
    element_icon_boxes_view,
    element_portfolio_view,
    element_product_category_view,
    element_products_view,
    element_testimonials_view,
    element_typography_view,
    element_video_banners_view,
    element_titles_view,
    element_tabs_view,
)

app_name = 'shared'

urlpatterns = [
    path('', home_view, name='home'),
    path('category/', category_view, name='category'),
    path('category-list/', category_list_view, name='category-list'),
    path('cart/', cart_view, name='cart'),
    path('checkout/', checkout_view, name='checkout'),
    path('dashboard/', dashboard_view, name='dashboard'),

    # elements overview and individual examples
    path('elements/', elements_list_view, name='elements'),
    path('elements/accordions/', element_accordions_view, name='elements-accordions'),
    path('elements/banners/', element_banners_view, name='elements-banners'),
    path('elements/blog-posts/', element_blog_posts_view, name='elements-blog-posts'),
    path('elements/buttons/', element_buttons_view, name='elements-buttons'),
    path('elements/cta/', element_cta_view, name='elements-cta'),
    path('elements/icon-boxes/', element_icon_boxes_view, name='elements-icon-boxes'),
    path('elements/portfolio/', element_portfolio_view, name='elements-portfolio'),
    path('elements/product-category/', element_product_category_view, name='elements-product-category'),
    path('elements/products/', element_products_view, name='elements-products'),
    path('elements/testimonials/', element_testimonials_view, name='elements-testimonials'),
    path('elements/typography/', element_typography_view, name='elements-typography'),
    path('elements/video-banners/', element_video_banners_view, name='elements-video-banners'),
    path('elements/titles/', element_titles_view, name='elements-titles'),
    path('elements/tabs/', element_tabs_view, name='elements-tabs'),
]
