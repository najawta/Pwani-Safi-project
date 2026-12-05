from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views

urlpatterns = [
    path("reports", views.ReportCreateView.as_view()),
    path("reports/<int:pk>/status", views.ReportStatusView.as_view()),
    path("admin/reports", views.AdminReportList.as_view()),
    path("admin/reports/<int:pk>", views.AdminReportUpdate.as_view()),
    path("login", obtain_auth_token),
]