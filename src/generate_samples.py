"""Phase 3 - Create synthetic resumes (all names/emails are fictional).

Run:  python -m src.generate_samples
Creates 12 resumes in resumes/ as a mix of PDF, DOCX and TXT, mimicking what an
HR team would receive. The candidates deliberately range from strong to irrelevant.
"""
from pathlib import Path

from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

OUT = Path("resumes")

CANDIDATES = [
    # (file stem, format, name, email, summary, skills, experience lines, education)
    ("aarav_sharma", "pdf", "Aarav Sharma", "aarav.sharma@example.com",
     "Python developer with 3 years of experience building data pipelines and REST APIs.",
     "Python, Pandas, NumPy, SQL, Git, GitHub, Flask, scikit-learn, Machine Learning, NLP, Regex",
     ["Python Developer, DataNest Pvt Ltd (3 years): built ETL pipelines with Pandas and NumPy, "
      "created Flask REST APIs, wrote complex SQL queries on PostgreSQL.",
      "Built an NLP resume parser using regex and scikit-learn TF-IDF."],
     "B.Tech in Computer Science"),
    ("diya_patel", "docx", "Diya Patel", "diya.patel@example.com",
     "Data analyst moving into Python development, 2 years experience.",
     "Python, Pandas, NumPy, SQL, Excel, Power BI, Matplotlib, Git, Data Analysis",
     ["Data Analyst, InsightWorks (2 years): automated reports using Python and Pandas, "
      "wrote SQL queries, built Power BI dashboards.",
      "Used Git and GitHub for version control in an Agile team."],
     "Bachelor of Science in Statistics"),
    ("rohan_mehta", "txt", "Rohan Mehta", "rohan.mehta@example.com",
     "Machine learning engineer with 4 years of experience in NLP and deep learning.",
     "Python, NumPy, Pandas, scikit-learn, TensorFlow, PyTorch, NLP, Machine Learning, FastAPI, Docker, Git",
     ["ML Engineer, TextAI Labs (4 years): trained NLP classification models, deployed "
      "FastAPI REST API services in Docker.",
      "Worked with PostgreSQL for feature storage."],
     "M.Tech in Artificial Intelligence"),
    ("sneha_iyer", "pdf", "Sneha Iyer", "sneha.iyer@example.com",
     "Fresher Python enthusiast with strong project experience.",
     "Python, Pandas, NumPy, SQL, Git, GitHub, Flask, Regex, Streamlit",
     ["Project: Student Result Analyzer using Python, Pandas and SQLite.",
      "Project: Flask web app with REST API for library management.",
      "Internship (6 months): Python scripting and automation."],
     "B.Tech in Information Technology"),
    ("karan_verma", "docx", "Karan Verma", "karan.verma@example.com",
     "Java backend developer with 5 years of experience in enterprise applications.",
     "Java, Spring Boot, MySQL, Docker, AWS, Git, REST API, Agile",
     ["Senior Java Developer, FinCore (5 years): built microservices with Spring Boot, "
      "MySQL databases, REST API design.",
      "Learning Python in spare time."],
     "B.E. in Computer Engineering"),
    ("meera_nair", "txt", "Meera Nair", "meera.nair@example.com",
     "Frontend developer with 2 years of experience.",
     "JavaScript, HTML, CSS, React, Node.js, Git",
     ["Frontend Developer, PixelCraft (2 years): built responsive websites using React and CSS.",
      "Basic Python scripting."],
     "Bachelor of Computer Applications"),
    ("vikram_singh", "pdf", "Vikram Singh", "vikram.singh@example.com",
     "Python automation engineer, 6 years of experience in scripting, web scraping and APIs.",
     "Python, Pandas, SQL, Git, Flask, FastAPI, Selenium, BeautifulSoup, Regex, Linux, Docker, Web Scraping",
     ["Automation Engineer, AutoFlow (6 years): wrote Python automation scripts, web scrapers, "
      "and REST API services using FastAPI.",
      "Managed MySQL databases and Git workflows."],
     "Bachelor of Engineering in Electronics"),
    ("ananya_gupta", "docx", "Ananya Gupta", "ananya.gupta@example.com",
     "HR executive with 4 years of experience in recruitment and payroll.",
     "Recruitment, Payroll, MS Excel, Communication, Onboarding",
     ["HR Executive, PeopleFirst (4 years): handled end-to-end hiring, onboarding and payroll."],
     "MBA in Human Resources"),
    ("arjun_reddy", "txt", "Arjun Reddy", "arjun.reddy@example.com",
     "Computer science student seeking a Python internship.",
     "Python, Git, HTML, CSS, C++",
     ["Project: Calculator and to-do app in Python.",
      "Project: Personal portfolio website."],
     "B.Tech in Computer Science (pursuing)"),
    ("priya_kulkarni", "pdf", "Priya Kulkarni", "priya.kulkarni@example.com",
     "Data scientist with 3 years of experience in analytics and machine learning.",
     "Python, Pandas, NumPy, SQL, scikit-learn, Machine Learning, Matplotlib, Tableau, Git, Regex",
     ["Data Scientist, QuantEdge (3 years): built churn prediction models with scikit-learn, "
      "cleaned data with Pandas and NumPy, wrote SQL queries.",
      "Used Git for collaboration."],
     "M.Sc in Data Science"),
    ("sahil_khan", "docx", "Sahil Khan", "sahil.khan@example.com",
     "Digital marketing specialist, 3 years of experience.",
     "SEO, Google Ads, Content Marketing, Excel, Canva",
     ["Marketing Specialist, BrandBoost (3 years): ran paid campaigns and SEO strategy."],
     "Bachelor of Business Administration"),
    ("neha_joshi", "txt", "Neha Joshi", "neha.joshi@example.com",
     "Backend developer with 1 year of Python experience.",
     "Python, Django, SQL, Git, REST API",
     ["Junior Developer, CodeBase (1 year): built Django REST API endpoints and wrote SQL queries."],
     "B.Sc in Computer Science"),
]


def write_txt(path, c):
    _, _, name, email, summary, skills, exp, edu = c
    lines = [name, f"Email: {email} | Phone: +91 98765 43210", "", "SUMMARY", summary, "",
             "SKILLS", skills, "", "EXPERIENCE", *exp, "", "EDUCATION", edu]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_docx(path, c):
    _, _, name, email, summary, skills, exp, edu = c
    doc = Document()
    doc.add_heading(name, level=0)
    doc.add_paragraph(f"Email: {email} | Phone: +91 98765 43210")
    for title, body in [("SUMMARY", [summary]), ("SKILLS", [skills]),
                        ("EXPERIENCE", exp), ("EDUCATION", [edu])]:
        doc.add_heading(title, level=1)
        for line in body:
            doc.add_paragraph(line)
    doc.save(str(path))


def write_pdf(path, c):
    _, _, name, email, summary, skills, exp, edu = c
    styles = getSampleStyleSheet()
    story = [Paragraph(name, styles["Title"]),
             Paragraph(f"Email: {email} | Phone: +91 98765 43210", styles["Normal"]), Spacer(1, 10)]
    for title, body in [("SUMMARY", [summary]), ("SKILLS", [skills]),
                        ("EXPERIENCE", exp), ("EDUCATION", [edu])]:
        story.append(Paragraph(title, styles["Heading2"]))
        story += [Paragraph(line, styles["Normal"]) for line in body]
    SimpleDocTemplate(str(path), pagesize=A4).build(story)


def main():
    OUT.mkdir(exist_ok=True)
    writers = {"txt": write_txt, "docx": write_docx, "pdf": write_pdf}
    for c in CANDIDATES:
        writers[c[1]](OUT / f"{c[0]}.{c[1]}", c)
    print(f"Created {len(CANDIDATES)} synthetic resumes in '{OUT}/'")


if __name__ == "__main__":
    main()
