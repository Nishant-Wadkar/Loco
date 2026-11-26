import sys
import subprocess

try:
    from docx import Document
except ImportError:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'python-docx'])
    from docx import Document

doc = Document()
doc.add_heading('LOCO App - Demo Credentials', 0)

doc.add_heading('Admin / Superuser', level=1)
doc.add_paragraph('Username: admin')
doc.add_paragraph('Password: admin123')
doc.add_paragraph('Login URL: http://127.0.0.1:8000/admin/')

doc.add_heading('Dummy Users (Residents)', level=1)
doc.add_paragraph('You can log in with any of these users at http://127.0.0.1:8000/users/login/')
doc.add_paragraph('Username: rahul\nPassword: password123')
doc.add_paragraph('Username: ayesha\nPassword: password123')
doc.add_paragraph('Username: rohan\nPassword: password123')

doc.save('d:/projects/loco/credentials.docx')
print("Docx created successfully.")
