
from django.urls import path

from blogs.views import blogs_view, blog_single_view

app_name = 'blogs'

urlpatterns = [
    path('', blogs_view, name='blogs'),
    path('single/', blog_single_view, name='blog-single'),

]