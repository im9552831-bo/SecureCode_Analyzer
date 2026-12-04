
from django.contrib import admin
from .models import ScanRecord, VulnerabilityFinding


class VulnerabilityFindingInline(admin.TabularInline):
    model = VulnerabilityFinding
    extra = 0


@admin.register(ScanRecord)
class ScanRecordAdmin(admin.ModelAdmin):
    list_display = (
        "file_name",
        "status",
        "total_issues",
        "created_at",
    )

    list_filter = ("status", "created_at")
    search_fields = ("file_name",)
    inlines = [VulnerabilityFindingInline]


@admin.register(VulnerabilityFinding)
class VulnerabilityFindingAdmin(admin.ModelAdmin):
    list_display = (
        "rule_id",
        "name",
        "severity",
        "line_number",
    )

    list_filter = ("severity",)
    search_fields = ("name", "rule_id")
