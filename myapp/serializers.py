from rest_framework import serializers

from myapp.models import Report


class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model=Report
        fields=["id", "location", "description","photo","status", "created_at"]
        read_only_fields=["id","location","status","created_at"]

class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model=Report
        fields=["id","location","status","created_at"]
        read_only_fields=["id","location","status","created_at"]

class AdminReportSerializer(serializers.ModelSerializer):
    class Meta:
        model=Report
        fields=["id", "location", "description","photo","status", "created_at"]
        read_only_fields=["id","location","description","photo", "created_at"]