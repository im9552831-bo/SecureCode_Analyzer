
from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path("editor/", views.code_editor, name="code_editor"),

    path("results/", views.scan_results, name="scan_results"),

    path("history/", views.scan_history, name="scan_history"),

    path("reports/", views.reports, name="reports"),

    path(
        "reports/<int:scan_id>/pdf/",
        views.download_report,
        name="download_report",
    ),
]
