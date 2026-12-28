
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

pdf = canvas.Canvas("data/ai_overview.pdf", pagesize=A4)

pdf.setTitle("Artificial Intelligence Overview")

pdf.setFont("Helvetica-Bold", 18)
pdf.drawString(50, 800, "Artificial Intelligence Overview")

pdf.setFont("Helvetica", 11)

content = [
    "Artificial Intelligence is a field of computer science.",
    "It enables machines to perform tasks that require human intelligence.",
    "",
    "Machine Learning allows computers to learn from data.",
    "Deep Learning uses neural networks with multiple layers.",
    "",
    "Generative AI creates new content such as text, images and code.",
    "Large Language Models are trained on large text datasets.",
    "",
    "AI is used in healthcare, education, banking and cybersecurity.",
    "",
    "AI can automate tasks and support better decision-making.",
    "",
    "Responsible AI should focus on fairness, privacy and safety."
]

y = 760

for line in content:
    pdf.drawString(50, y, line)
    y -= 25

pdf.save()

print("PDF created successfully!")
