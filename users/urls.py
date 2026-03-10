
from django.urls import path
from django.views.generic import RedirectView

from users.views import (
    about_view, contact_view, faq_view, login_view,
    logout_view,
    wishlist_view, error_view, coming_soon_view
)

app_name = 'users'

urlpatterns = [
    path('about/', about_view, name='about'),
    path('coming-soon/', coming_soon_view, name='coming-soon'),
    path('contact/', contact_view, name='contact'),
    path('faq/', faq_view, name='faq'),
    path('login.html', RedirectView.as_view(pattern_name='users:login', permanent=False)),
    path('pages/login/', RedirectView.as_view(pattern_name='users:login', permanent=False)),
    path('pages/login.html', RedirectView.as_view(pattern_name='users:login', permanent=False)),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('wishlist/', wishlist_view, name='wishlist'),
    path('404/', error_view, name='error-404'),
]
