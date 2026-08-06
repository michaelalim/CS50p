# from fpdf import FPDF

# name = "Michael"

# pdf = FPDF(orientation="portrait", format="A4")
# pdf.set_margin(0)
# pdf.add_page()
# # pdf.set_auto_page_break()
# pdf.set_font("times", size=12, style="b")
# # pdf.cell(text=f"{name} took CS50")
# pdf.cell(60, 10, "CS50 Shirtificate", new_x="LMARGIN", new_y="NEXT", align='C')
# # pdf.image("shirtificate.png")
# # pdf.cell(text=f"{name} took CS50")
# pdf.output("shirtificate.pdf")

from fpdf import FPDF

class PDF(FPDF):
    def __init__(self, name):
        super().__init__()
        self.name = name

    def header(self):
        self.set_margin(0)
        # Rendering logo:
        self.image("shirtificate.png", w=self.epw*.75, h=self.eph*.75, x=self.epw*.125, y=self.eph*.1)
        # Setting font: helvetica bold 15
        self.set_font("helvetica", style="B", size=15)
        # Moving cursor to the right:
        self.cell(80)
        # Printing title:
        self.cell(50, 10, "CS50 Shirtificate", align="C")
        # Performing a line break:
        self.ln(20)

    def label(self):
        self.set_font("Helvetica", size=12)
        self.set_text_color("#ffffff")
        self.set_y(self.eph *.40)
        self.cell(w=self.epw, text=f"{self.name} took CS50", align="C")

    @classmethod
    def get(cls):
        name = input("Name: ")
        return cls(name)

# Instantiation of inherited class
pdf = PDF.get()
pdf.add_page()
# pdf.set_font("Times", size=12)
# for i in range(1, 41):
#     pdf.cell(0, 10, f"Printing line number {i}", new_x="LMARGIN", new_y="NEXT")
pdf.label()
pdf.output("shirtificate.pdf")
