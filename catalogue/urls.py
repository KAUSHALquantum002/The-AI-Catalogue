from django.conf import settings
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("tools/plans/<uuid:plan_id>/", views.public_price, name="price"),
]

if not settings.HOSTED:
    from .preview import design_preview

    urlpatterns += [
        path("preview/", design_preview, name="design-preview"),
        path(
            "editor/login/",
            LoginView.as_view(template_name="login.html"),
            name="editor-login",
        ),
        path("editor/logout/", LogoutView.as_view(), name="editor-logout"),
        path("editor/", views.editor, name="editor"),
        path("editor/plans/<uuid:plan_id>/", views.edit_price, name="edit-price"),
        path(
            "editor/plans/<uuid:plan_id>/<uuid:revision_id>/",
            views.decide,
            name="decide",
        ),
    ]
