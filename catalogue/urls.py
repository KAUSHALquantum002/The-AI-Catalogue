from django.urls import path
from django.views.generic import TemplateView

from .preview import preview_context

urlpatterns = [
    path(
        "",
        TemplateView.as_view(
            template_name="home.html", extra_context=preview_context()
        ),
        name="home",
    ),
]
