# tests/conftest.py

import pytest
from django.urls import reverse

@pytest.fixture
def url_home():
    return reverse('home')

@pytest.fixture
def url_login():
    return reverse('login')

@pytest.fixture
def url_signup():
    return reverse('signup')

@pytest.fixture
def url_contact():
    return reverse('contact')

@pytest.fixture
def url_privacy_policy():
    return reverse('privacy_policy')

@pytest.fixture
def url_terms_of_service():
    return reverse('terms_of_service')