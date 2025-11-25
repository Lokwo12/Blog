from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .forms import ContactForm
from django.conf import settings

def contact_view(request):
    sent = False
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            send_mail(
                f"[Contact] {cd['subject']}",
                f"{cd['message']}\n\nFrom: {cd['name']} <{cd['email']}>",
                settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else cd['email'],
                [settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'admin@example.com'],
            )
            sent = True
    else:
        form = ContactForm()
    return render(request, 'contact/contact.html', {'form': form, 'sent': sent})
