from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Footprint's own user model.

    It is the same as Django's built-in user for now. Having our own model
    from the start means we can add fields later (for example a public
    portfolio name) without a difficult database change.
    """
