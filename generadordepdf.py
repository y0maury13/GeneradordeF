from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import pandas as pd
# Crear PDF
pdf = canvas.Canvas("factura.pdf", pagesize=letter)

# Título
pdf.setFont("Helvetica-Bold", 18)
pdf.drawString(50, 750, "FACTURA")

# Datos de la empresa
pdf.setFont("Helvetica", 12)
pdf.drawString(50, 720, "Mi Empresa S.R.L.")
pdf.drawString(50, 705, "Correo: contacto@empresa.com")

# Datos del cliente
pdf.drawString(50, 670, "Cliente: Juan Pérez")
pdf.drawString(50, 655, "Fecha: 01/06/2026")

# Productos
productos = [
    ("Laptop", 1, 850),
    ("Mouse", 2, 25),
    ("Teclado", 1, 45)
]

y = 600
total = 0

pdf.drawString(50, y, "Producto")
pdf.drawString(250, y, "Cantidad")
pdf.drawString(350, y, "Precio")

y -= 20

for nombre, cantidad, precio in productos:
    subtotal = cantidad * precio
    total += subtotal

    pdf.drawString(50, y, nombre)
    pdf.drawString(250, y, str(cantidad))
    pdf.drawString(350, y, f"${subtotal:.2f}")

    y -= 20

# Total
pdf.setFont("Helvetica-Bold", 12)
pdf.drawString(50, y - 20, f"TOTAL: ${total:.2f}")

# Guardar PDF
pdf.save()

print("Factura creada correctamente.")