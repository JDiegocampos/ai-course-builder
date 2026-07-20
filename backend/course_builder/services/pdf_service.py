"""
PDF Service.

Generates educational PDF documents using WeasyPrint.
"""

from django.core.files.base import ContentFile
from weasyprint import HTML


class PDFService:
    """
    Generates a professional PDF for a module.
    """

    def generate(self, module):
        """
        Generates the PDF resource.
        """

        html = f"""
        <html>

        <head>

        <style>

        body {{

            font-family: Arial, sans-serif;

            margin:40px;

            color:#333;

        }}

        h1 {{

            color:#000000;

            text-align:center;

        }}

        h2 {{

            color:#000000;

            border-bottom:1px solid #ddd;

            padding-bottom:5px;

        }}

        p {{

            line-height:1.7;

            text-align:justify;

        }}

        .footer {{

            margin-top:40px;

            font-size:12px;

            color:#888;

            text-align:center;

        }}

        </style>

        </head>

        <body>

            <h1>{module.title}</h1>

            <p>{module.description}</p>

            <h2>Learning Objectives</h2>

            <ul>

                <li>Understand the concepts presented in this lesson.</li>

                <li>Apply the acquired knowledge.</li>

                <li>Continue learning independently.</li>

            </ul>

            <h2>Lesson Content</h2>

            <p>{(module.content or "").replace(chr(10), "<br>")}</p>

            <div class="footer">

                Generated automatically by AI Course Builder.

            </div>

        </body>

        </html>
        """

        pdf = HTML(
            string=html,
        ).write_pdf()

        filename = f"module_{module.id}.pdf"

        module.pdf_file.save(
            filename,
            ContentFile(pdf),
            save=False,
        )

        return module.pdf_file