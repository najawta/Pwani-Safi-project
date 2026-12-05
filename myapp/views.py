from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import AllowAny, IsAdminUser
from .models import Report
from .serializers import ReportSerializer, StatusSerializer, AdminReportSerializer


class ReportCreateView(generics.CreateAPIView):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [AllowAny]
    parser_classes = [MultiPartParser, FormParser]


class ReportStatusView(generics.RetrieveAPIView):
    queryset = Report.objects.all()
    serializer_class = StatusSerializer
    permission_classes = [AllowAny]


class AdminReportList(generics.ListAPIView):
    queryset = Report.objects.all().order_by("-created_at")
    serializer_class = AdminReportSerializer
    permission_classes = [IsAdminUser]


class AdminReportUpdate(generics.UpdateAPIView):
    queryset = Report.objects.all()
    serializer_class = AdminReportSerializer
    permission_classes = [IsAdminUser]