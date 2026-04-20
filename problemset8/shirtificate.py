from fpdf import FPDF
name = input("Name: ")
image_path = "shirtificate.png"
def add_text(path):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font('Times', 'I', 16)
    pdf.cell(200, 10, txt="CS50 shirtificate", align='C')
    pdf.image(path, x=50, y=30, w=110)
    pdf.set_font('Courier', 'B', 12)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(80, 50)
    pdf.cell(60, 10, f'{name} took CS50', align='C')
    pdf.output('shirtificate.pdf')

add_text(image_path)
