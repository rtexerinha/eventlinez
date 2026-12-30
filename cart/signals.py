from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver

from .utils import associate_session_cart_with_user


@receiver(user_logged_in)
def bind_session_cart_on_login(sender, request, user, **kwargs):
    associate_session_cart_with_user(request, user)
