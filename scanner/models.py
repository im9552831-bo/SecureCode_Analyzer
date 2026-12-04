
from django.db import models


class ScanRecord(models.Model):

    STATUS_CHOICES = [
        ("Safe", "Safe"),
        ("Issues Found", "Issues Found"),
        ("Error", "Error"),
    ]

    file_name = models.CharField(max_length=255, default="Pasted Code")
    source_code = models.TextField()
    total_tokens = models.PositiveIntegerField(default=0)
    total_ast_nodes = models.PositiveIntegerField(default=0)
    total_issues = models.PositiveIntegerField(default=0)
    critical_count = models.PositiveIntegerField(default=0)
    high_count = models.PositiveIntegerField(default=0)
    medium_count = models.PositiveIntegerField(default=0)
    low_count = models.PositiveIntegerField(default=0)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Safe"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.file_name} - {self.created_at}"


class VulnerabilityFinding(models.Model):

    SEVERITY_CHOICES = [
        ("Critical", "Critical"),
        ("High", "High"),
        ("Medium", "Medium"),
        ("Low", "Low"),
    ]

    scan = models.ForeignKey(
        ScanRecord,
        on_delete=models.CASCADE,
        related_name="findings"
    )

    rule_id = models.CharField(max_length=20)
    name = models.CharField(max_length=255)
    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES
    )
    line_number = models.PositiveIntegerField(default=0)
    description = models.TextField()
    recommendation = models.TextField()
    evidence = models.TextField(blank=True)

    def __str__(self):
        return f"{self.rule_id} - {self.name}"
