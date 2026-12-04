from reportlab.pdfgen import canvas

file_name = "signing/government_certificate.pdf"

pdf = canvas.Canvas(file_name)
pdf.setTitle("Government Income Certificate")

pdf.drawString(100, 750, "GOVERNMENT OF INDIA")
pdf.drawString(100, 710, "INCOME CERTIFICATE")
pdf.drawString(100, 660, "Certificate ID: GOV-2026-001")
pdf.drawString(100, 620, "Name: Demo Citizen")
pdf.drawString(100, 580, "Purpose: E-Governance Security Project")
pdf.drawString(100, 520, "This is a sample certificate for demonstration.")

pdf.save()

print("Government certificate PDF created successfully!")
