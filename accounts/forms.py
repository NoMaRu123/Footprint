from django.contrib.auth.forms import UserCreationForm

from .models import User


class SignUpForm(UserCreationForm):
    """Django's sign up form, pointed at our own User model."""

    class Meta(UserCreationForm.Meta):
        model = User
