"""Render a code-native social preview graphic with no external assets."""
from pathlib import Path
from io import BytesIO
from reportlab.pdfgen import canvas
import pymupdf
root=Path(__file__).parent
buffer=BytesIO();c=canvas.Canvas(buffer,pagesize=(1200,630))
c.setFillColorRGB(.028,.102,.149);c.rect(0,0,1200,630,fill=1,stroke=0)
c.setFillColorRGB(.62,.90,.78);c.setFont('Helvetica-Bold',24);c.drawString(70,540,'PAVAN KALYAN')
c.setFillColorRGB(.96,.95,.91);c.setFont('Helvetica-Bold',60);c.drawString(70,410,'Backend engineering.')
c.setFillColorRGB(.62,.90,.78);c.setFont('Helvetica-Bold',44);c.drawString(70,335,'Python. Pipelines. Reliability.')
c.setFillColorRGB(.96,.95,.91);c.setFont('Helvetica',22);c.drawString(70,200,'Projects with source code, tests and design decisions.')
c.setFont('Helvetica',18);c.drawString(70,85,'pavankalyan-1718.github.io/Portfolio')
c.save();doc=pymupdf.open(stream=buffer.getvalue(),filetype='pdf');doc[0].get_pixmap().save(root/'assets'/'social-preview.png')
