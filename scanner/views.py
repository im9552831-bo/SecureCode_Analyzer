
from io import BytesIO
from xml.sax.saxutils import escape

from django.http import HttpResponse
from django.shortcuts import render, redirect

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from .models import ScanRecord, VulnerabilityFinding
from analyzer.engine import analyze_python_code


MAX_FILE_SIZE = 1024 * 1024  # 1 MB


# =====================================================
# 1. DASHBOARD
# =====================================================


def dashboard(request):

    total_scans = ScanRecord.objects.count()

    total_issues = ScanRecord.objects.filter(
        status="Issues Found"
    ).count()

    safe_scans = ScanRecord.objects.filter(
        status="Safe"
    ).count()

    critical_issues = ScanRecord.objects.filter(
        critical_count__gt=0
    ).count()

    high_issues = ScanRecord.objects.filter(
        high_count__gt=0
    ).count()

    medium_issues = ScanRecord.objects.filter(
        medium_count__gt=0
    ).count()

    low_issues = ScanRecord.objects.filter(
        low_count__gt=0
    ).count()

    recent_scans = ScanRecord.objects.order_by(
        "-created_at"
    )[:5]

    context = {
        "total_scans": total_scans,
        "total_issues": total_issues,
        "safe_scans": safe_scans,
        "critical_issues": critical_issues,
        "high_issues": high_issues,
        "medium_issues": medium_issues,
        "low_issues": low_issues,
        "recent_scans": recent_scans,
    }

    return render(
        request,
        "scanner/dashboard.html",
        context
    )

# =====================================================
# 2. PYTHON CODE SCANNER
# =====================================================

def code_editor(request):

    if request.method == "POST":

        uploaded_file = request.FILES.get("python_file")
        source_code = request.POST.get(
            "source_code", ""
        ).strip()

        file_name = "Pasted Code"

        # Validate uploaded Python file
        if uploaded_file:

            if not uploaded_file.name.lower().endswith(".py"):
                return render(
                    request,
                    "scanner/code_editor.html",
                    {
                        "error": "Please upload a Python (.py) file."
                    }
                )

            if uploaded_file.size > MAX_FILE_SIZE:
                return render(
                    request,
                    "scanner/code_editor.html",
                    {
                        "error": "File size must not exceed 1 MB."
                    }
                )

            try:
                source_code = uploaded_file.read().decode("utf-8")
                file_name = uploaded_file.name

            except UnicodeDecodeError:
                return render(
                    request,
                    "scanner/code_editor.html",
                    {
                        "error": (
                            "Unable to read the file. "
                            "Please upload UTF-8 Python code."
                        )
                    }
                )

        # Validate source code
        if not source_code:

            return render(
                request,
                "scanner/code_editor.html",
                {
                    "error": "Please enter or upload Python code."
                }
            )

        if len(source_code.encode("utf-8")) > MAX_FILE_SIZE:

            return render(
                request,
                "scanner/code_editor.html",
                {
                    "error": "Source code must not exceed 1 MB."
                }
            )

        # Analyze Python code
        result = analyze_python_code(source_code)

        lexical = result.get("lexical_analysis") or {}
        syntax = result.get("syntax_analysis") or {}
        vulnerability = result.get("vulnerability_analysis") or {}

        findings = vulnerability.get("findings", [])

        # Count severity levels
        critical_count = sum(
            1 for item in findings
            if item["severity"] == "Critical"
        )

        high_count = sum(
            1 for item in findings
            if item["severity"] == "High"
        )

        medium_count = sum(
            1 for item in findings
            if item["severity"] == "Medium"
        )

        low_count = sum(
            1 for item in findings
            if item["severity"] == "Low"
        )

        # Determine scan status
        status = (
            "Error" if not result["success"]
            else "Issues Found" if findings
            else "Safe"
        )

        # Save scan record
        scan = ScanRecord.objects.create(
            file_name=file_name,
            source_code=source_code,
            total_tokens=lexical.get("total_tokens", 0),
            total_ast_nodes=syntax.get("total_nodes", 0),
            total_issues=len(findings),
            critical_count=critical_count,
            high_count=high_count,
            medium_count=medium_count,
            low_count=low_count,
            status=status,
        )

        # Save vulnerability findings
        for finding in findings:

            VulnerabilityFinding.objects.create(
                scan=scan,
                rule_id=finding["id"],
                name=finding["name"],
                severity=finding["severity"],
                line_number=finding["line"],
                description=finding["description"],
                recommendation=finding["recommendation"],
                evidence=finding.get("evidence", ""),
            )

        request.session["latest_scan_id"] = scan.id

        return redirect("scan_results")

    return render(
        request,
        "scanner/code_editor.html"
    )


# =====================================================
# 3. SCAN RESULTS
# =====================================================

def scan_results(request):

    scan_id = request.session.get("latest_scan_id")

    scan = ScanRecord.objects.filter(
        id=scan_id
    ).first()

    findings = (
        VulnerabilityFinding.objects.filter(
            scan=scan
        ).order_by("line_number")
        if scan
        else VulnerabilityFinding.objects.none()
    )

    return render(
        request,
        "scanner/scan_results.html",
        {
            "scan": scan,
            "findings": findings,
        }
    )


# =====================================================
# 4. SCAN HISTORY
# =====================================================

def scan_history(request):

    scans = ScanRecord.objects.order_by(
        "-created_at"
    )

    issues_count = ScanRecord.objects.filter(
        status="Issues Found"
    ).count()

    safe_count = ScanRecord.objects.filter(
        status="Safe"
    ).count()

    return render(
        request,
        "scanner/scan_history.html",
        {
            "scans": scans,
            "issues_count": issues_count,
            "safe_count": safe_count,
        }
    )


# =====================================================
# 5. REPORTS PAGE
# =====================================================

def reports(request):

    scans = ScanRecord.objects.order_by(
        "-created_at"
    )

    total_reports = scans.count()

    issues_count = ScanRecord.objects.filter(
        status="Issues Found"
    ).count()

    safe_count = ScanRecord.objects.filter(
        status="Safe"
    ).count()

    context = {
        "scans": scans,
        "total_reports": total_reports,
        "issues_count": issues_count,
        "safe_count": safe_count,
    }

    return render(
        request,
        "scanner/reports.html",
        context
    )


# =====================================================
# 6. DOWNLOAD PDF REPORT
# =====================================================

def download_report(request, scan_id):

    scan = ScanRecord.objects.filter(
        id=scan_id
    ).first()

    if scan is None:
        return HttpResponse(
            "Scan report not found.",
            status=404
        )

    findings = scan.findings.all().order_by(
        "line_number"
    )

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=45,
        bottomMargin=40,
    )

    styles = getSampleStyleSheet()

    story = []

    # Report heading
    story.append(
        Paragraph(
            "SecureCode Analyzer",
            styles["Title"]
        )
    )

    story.append(
        Paragraph(
            "Python Code Security Analysis Report",
            styles["Heading2"]
        )
    )

    story.append(Spacer(1, 18))

    # Scan information
    scan_data = [
        ["Scan Information", "Details"],
        ["Scan ID", str(scan.id)],
        ["File Name", escape(scan.file_name)],
        [
            "Scan Date",
            scan.created_at.strftime("%d-%m-%Y %H:%M")
        ],
        ["Scan Status", escape(scan.status)],
        ["Total Tokens", str(scan.total_tokens)],
        ["AST Nodes", str(scan.total_ast_nodes)],
        ["Total Findings", str(scan.total_issues)],
        ["Critical Findings", str(scan.critical_count)],
        ["High Findings", str(scan.high_count)],
        ["Medium Findings", str(scan.medium_count)],
        ["Low Findings", str(scan.low_count)],
    ]

    info_table = Table(
        scan_data,
        colWidths=[170, 300]
    )

    info_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#17365D")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.lightgrey
            ),
            (
                "PADDING",
                (0, 0),
                (-1, -1),
                8
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            ),
        ])
    )

    story.append(info_table)
    story.append(Spacer(1, 22))

    # Vulnerability findings
    story.append(
        Paragraph(
            "Detected Security Findings",
            styles["Heading2"]
        )
    )

    if findings.exists():

        for finding in findings:

            story.append(Spacer(1, 10))

            story.append(
                Paragraph(
                    escape(
                        f"{finding.rule_id}: {finding.name}"
                    ),
                    styles["Heading3"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Severity:</b> "
                    f"{escape(finding.severity)}",
                    styles["BodyText"]
                )
            )

            story.append(
                Paragraph(
                    f"<b>Line Number:</b> "
                    f"{finding.line_number}",
                    styles["BodyText"]
                )
            )

            story.append(
                Paragraph(
                    "<b>Description:</b> "
                    + escape(finding.description),
                    styles["BodyText"]
                )
            )

            story.append(
                Paragraph(
                    "<b>Recommendation:</b> "
                    + escape(finding.recommendation),
                    styles["BodyText"]
                )
            )

            if finding.evidence:

                story.append(
                    Paragraph(
                        "<b>Evidence:</b> "
                        + escape(finding.evidence),
                        styles["BodyText"]
                    )
                )

    else:

        story.append(
            Paragraph(
                "No vulnerabilities were detected by the "
                "configured security rules.",
                styles["BodyText"]
            )
        )

    story.append(Spacer(1, 20))

    # Report disclaimer
    story.append(
        Paragraph(
            "Note: Findings are based on static analysis "
            "rules and should be reviewed manually.",
            styles["Italic"]
        )
    )

    # Generate PDF
    document.build(story)

    pdf = buffer.getvalue()
    buffer.close()

    response = HttpResponse(
        pdf,
        content_type="application/pdf"
    )

    response["Content-Disposition"] = (
        f'attachment; filename="SecureCode_Report_{scan.id}.pdf"'
    )

    return response
