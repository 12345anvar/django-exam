from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from shared.models import ManagedPage
from users.forms import SignInForm, SignUpForm
from users.models import ContactDetail, FAQItem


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


def about_view(request):
    return render(request, 'users/about.html', _page_context('about'))


def contact_view(request):
    context = {'contact_details': ContactDetail.objects.filter(is_active=True)}
    context.update(_page_context('contact'))
    return render(request, 'users/contact.html', context)


def faq_view(request):
    context = {'faq_items': FAQItem.objects.filter(is_active=True)}
    context.update(_page_context('faq'))
    return render(request, 'users/faq.html', context)


def login_view(request):
    active_tab = 'signin'
    if request.user.is_authenticated and request.method == 'POST':
        return redirect('shared:home')

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'register':
            register_form = SignUpForm(request.POST)
            login_form = SignInForm(request)
            active_tab = 'register'
            if register_form.is_valid():
                user = register_form.save()
                login(request, user)
                messages.success(request, 'Account created successfully.')
                return redirect('shared:home')
        else:
            login_form = SignInForm(request, data=request.POST)
            register_form = SignUpForm()
            active_tab = 'signin'
            if login_form.is_valid():
                login(request, login_form.get_user())
                messages.success(request, 'You are signed in.')
                return redirect('shared:home')
    else:
        login_form = SignInForm(request)
        register_form = SignUpForm()

    context = {
        'login_form': login_form,
        'register_form': register_form,
        'active_tab': active_tab,
    }
    context.update(_page_context('login'))
    return render(request, 'users/login.html', context)


@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You are signed out.')
    return redirect('users:login')


def wishlist_view(request):
    return render(request, 'users/wishlist.html', _page_context('wishlist'))


def error_view(request):
    return render(request, 'users/404.html', _page_context('error-404'))


def coming_soon_view(request):
    return render(request, 'users/coming-soon.html', _page_context('coming-soon'))
