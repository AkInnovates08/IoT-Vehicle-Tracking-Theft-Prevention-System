from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

def create_pdf():

    pdf = SimpleDocTemplate(
        "reports/vehicle_report.pdf"
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "Vehicle Tracking Report",
            styles['Title']
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            "Virtual IoT Vehicle Tracking System",
            styles['Normal']
        )
    )

    pdf.build(content)

    print("PDF Generated")