# -*- coding: utf-8 -*-
"""
ReportLab PDF Generator for Internship_Report_Ashutosh_Jaid.pdf
Produces an exact 51-page high-definition PDF matching the original layout,
with elegant typography, borders, headers/footers, and 100% humanized content.
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

import master_humanized_text as txt

# A4 dimensions in points: 595.2756 x 841.8898
PAGE_WIDTH, PAGE_HEIGHT = A4

class CustomReportCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pages = []

    def showPage(self):
        self.pages.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self.pages)
        for page in self.pages:
            self.__dict__.update(page)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, num_pages):
        page_num = self._pageNumber
        # Draw outer boundary on all pages
        self.saveState()
        self.setLineWidth(0.8)
        self.setStrokeColor(colors.HexColor("#333333"))
        margin_x = 0.55 * inch
        margin_y = 0.55 * inch
        self.rect(margin_x, margin_y, PAGE_WIDTH - 2 * margin_x, PAGE_HEIGHT - 2 * margin_y)

        # Cover page has no header or footer
        if page_num > 1:
            # Header
            self.setFont("Times-Roman", 9)
            self.setFillColor(colors.HexColor("#333333"))
            self.drawString(margin_x + 6, PAGE_HEIGHT - margin_y - 14, "Internship Report")
            self.drawRightString(PAGE_WIDTH - margin_x - 6, PAGE_HEIGHT - margin_y - 14, "Anvistar ITS Pvt. Ltd.")
            self.setLineWidth(0.4)
            self.setStrokeColor(colors.HexColor("#888888"))
            self.line(margin_x + 6, PAGE_HEIGHT - margin_y - 18, PAGE_WIDTH - margin_x - 6, PAGE_HEIGHT - margin_y - 18)

            # Footer
            roman_pages = {2: "i", 3: "ii", 4: "iii", 5: "iv", 6: "v"}
            if page_num in roman_pages:
                page_str = roman_pages[page_num]
            else:
                arabic_num = page_num - 6
                page_str = str(arabic_num)

            self.setFont("Times-Roman", 10)
            self.drawCentredString(PAGE_WIDTH / 2.0, margin_y + 10, page_str)

        self.restoreState()

def create_report():
    pdf_filename = "Internship_Report_Ashutosh_Jaid.pdf"
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=0.85 * inch,
        rightMargin=0.85 * inch,
        topMargin=0.85 * inch,
        bottomMargin=0.85 * inch
    )

    styles = getSampleStyleSheet()

    # Base typography styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=18,
        leading=23,
        alignment=1, # Center
        textColor=colors.HexColor("#111111")
    )
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=13,
        leading=18,
        alignment=1,
        textColor=colors.HexColor("#1B365D")
    )
    italic_center = ParagraphStyle(
        'ItalicCenter',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=11,
        leading=15,
        alignment=1,
        textColor=colors.HexColor("#222222")
    )
    bold_center = ParagraphStyle(
        'BoldCenter',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=16,
        alignment=1,
        textColor=colors.HexColor("#111111")
    )
    h1_style = ParagraphStyle(
        'Heading1Custom',
        parent=styles['Heading1'],
        fontName='Times-Bold',
        fontSize=14,
        leading=18,
        alignment=0, # Left
        textColor=colors.HexColor("#111111"),
        spaceBefore=0,
        spaceAfter=6
    )
    h2_style = ParagraphStyle(
        'Heading2Custom',
        parent=styles['Heading2'],
        fontName='Times-Bold',
        fontSize=11,
        leading=15,
        alignment=0,
        textColor=colors.HexColor("#1B365D"),
        spaceBefore=6,
        spaceAfter=3
    )
    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['BodyText'],
        fontName='Times-Roman',
        fontSize=9.5,
        leading=13.5,
        alignment=4, # Justified
        textColor=colors.HexColor("#1A1A1A"),
        spaceBefore=0,
        spaceAfter=5
    )
    body_dense = ParagraphStyle(
        'BodyDense',
        parent=styles['BodyText'],
        fontName='Times-Roman',
        fontSize=9.0,
        leading=12.0,
        alignment=4,
        textColor=colors.HexColor("#1A1A1A"),
        spaceBefore=0,
        spaceAfter=4
    )
    caption_style = ParagraphStyle(
        'CaptionCustom',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=8.5,
        leading=11,
        alignment=1, # Center
        textColor=colors.HexColor("#444444"),
        spaceBefore=3,
        spaceAfter=6
    )
    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8.0,
        leading=10.5,
        textColor=colors.HexColor("#111111")
    )
    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=8.0,
        leading=10.5,
        textColor=colors.HexColor("#111111")
    )
    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=8.5,
        leading=11,
        alignment=1,
        textColor=colors.white
    )

    story = []

    # Helper table styler
    def make_table(headers, data, col_widths, align_cols=None):
        hdr_row = [Paragraph(f"<b>{h}</b>", table_header) for h in headers]
        rows = [hdr_row]
        for r in data:
            row_items = []
            for c_idx, val in enumerate(r):
                st = table_cell
                if align_cols and c_idx in align_cols:
                    st = ParagraphStyle('AltAlign', parent=table_cell, alignment=align_cols[c_idx])
                row_items.append(Paragraph(str(val), st))
            rows.append(row_items)

        t = Table(rows, colWidths=col_widths)
        t_style = [
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1B365D")),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 3),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
            ('LEFTPADDING', (0, 0), (-1, -1), 4),
            ('RIGHTPADDING', (0, 0), (-1, -1), 4),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CCCCCC")),
        ]
        for i in range(1, len(rows)):
            if i % 2 == 0:
                t_style.append(('BACKGROUND', (0, i), (-1, i), colors.HexColor("#F8F9FA")))
        t.setStyle(TableStyle(t_style))
        return t

    # -------------------------------------------------------------------------
    # PAGE 1: COVER PAGE
    # -------------------------------------------------------------------------
    story.append(Spacer(1, 15))
    story.append(Paragraph("INTERNSHIP REPORT", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("On", italic_center))
    story.append(Spacer(1, 4))
    story.append(Paragraph("DataGate Quality Engine & ElectroMart Analytics:<br/>Data Quality Automation and Business Intelligence", subtitle_style))
    story.append(Spacer(1, 18))
    story.append(Paragraph("Submitted by", italic_center))
    story.append(Spacer(1, 3))
    story.append(Paragraph("Ashutosh Tukaram Jaid", bold_center))
    story.append(Paragraph("B.Tech Artificial Intelligence & Data Science<br/>Roll No. EN23107050", ParagraphStyle('SubSub', parent=italic_center, fontSize=10, leading=14)))
    story.append(Spacer(1, 15))
    story.append(Paragraph("In partial fulfillment of the requirements for the degree of", italic_center))
    story.append(Spacer(1, 3))
    story.append(Paragraph("Bachelor of Technology", bold_center))
    story.append(Paragraph("in", italic_center))
    story.append(Spacer(1, 2))
    story.append(Paragraph("ARTIFICIAL INTELLIGENCE & DATA SCIENCE", bold_center))
    story.append(Spacer(1, 15))
    story.append(Paragraph("Under the guidance of", italic_center))
    story.append(Spacer(1, 3))
    story.append(Paragraph("Mrs. Rajashree Ghule<br/><font size=9.5>Faculty Guide</font>", bold_center))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Mr. Amit Khojare<br/><font size=9.5>Industry Guide (Technical Director, Anvistar ITS Pvt. Ltd.)</font>", bold_center))
    story.append(Spacer(1, 15))
    if os.path.exists("report_assets/vpkbiet_logo.png"):
        story.append(Image("report_assets/vpkbiet_logo.png", width=1.5*inch, height=1.5*inch))
    story.append(Spacer(1, 12))
    story.append(Paragraph("DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE<br/>VIDYA PRATISHTHAN'S<br/>KAMALNAYAN BAJAJ INSTITUTE OF ENGINEERING<br/>AND TECHNOLOGY, BARAMATI<br/>2026 - 2027", ParagraphStyle('InstHead', parent=bold_center, fontSize=9.5, leading=13)))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 2: CERTIFICATE (Page i)
    # -------------------------------------------------------------------------
    story.append(Spacer(1, 5))
    story.append(Paragraph("CERTIFICATE", ParagraphStyle('CertHead', parent=title_style, fontSize=15, leading=20)))
    story.append(Spacer(1, 12))
    for para in txt.CERTIFICATE_TEXT.split("\n\n"):
        story.append(Paragraph(para, body_style))
        story.append(Spacer(1, 4))

    story.append(Spacer(1, 25))
    # Signatures Guide
    sig_amit = Image("report_assets/amit_sign.png", width=1.4*inch, height=0.45*inch) if os.path.exists("report_assets/amit_sign.png") else Paragraph("", body_style)
    sig_table = Table([
        [sig_amit, ""],
        [Paragraph("<b>Mr. Amit Khojare</b><br/>Industry Guide", table_cell), Paragraph("<b>Mrs. Rajashree Ghule</b><br/>Faculty Guide", table_cell)]
    ], colWidths=[3.0*inch, 3.0*inch])
    sig_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'BOTTOM')
    ]))
    story.append(sig_table)

    story.append(Spacer(1, 25))
    story.append(Paragraph("<b>External Examiner</b>", bold_center))
    story.append(Spacer(1, 25))

    exam_table = Table([
        [Paragraph("<b>Dr. Yogita Sinkar</b><br/><i>Internship Coordinator</i>", ParagraphStyle('tc1', parent=table_cell, alignment=1)),
         Paragraph("<b>Dr. C. S. Kulkarni</b><br/><i>Head of Department</i>", ParagraphStyle('tc2', parent=table_cell, alignment=1)),
         Paragraph("<b>Dr. S. B. Lande</b><br/><i>Principal</i>", ParagraphStyle('tc3', parent=table_cell, alignment=1))]
    ], colWidths=[2.0*inch, 2.0*inch, 2.0*inch])
    story.append(exam_table)

    story.append(Spacer(1, 30))
    stamp_img = Image("report_assets/aits_stamp.png", width=1.1*inch, height=1.1*inch) if os.path.exists("report_assets/aits_stamp.png") else Paragraph("", body_style)
    date_stamp = Table([
        [Paragraph("<b>Date:</b>", body_style), "", stamp_img]
    ], colWidths=[2.0*inch, 2.5*inch, 1.5*inch])
    date_stamp.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
    story.append(date_stamp)
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 3: ACKNOWLEDGEMENT (Page ii)
    # -------------------------------------------------------------------------
    story.append(Spacer(1, 10))
    story.append(Paragraph("ACKNOWLEDGEMENT", ParagraphStyle('AckHead', parent=title_style, fontSize=15, leading=20)))
    story.append(Spacer(1, 14))
    for p in txt.ACKNOWLEDGEMENT_PARAS:
        story.append(Paragraph(p, body_style))
        story.append(Spacer(1, 6))

    story.append(Spacer(1, 25))
    story.append(Paragraph("<b>Ashutosh Tukaram Jaid</b><br/>Roll No. EN23107050<br/>B. Tech. Artificial Intelligence and Data Science", ParagraphStyle('AckRight', parent=body_style, alignment=2, leading=14)))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 4: ABSTRACT (Page iii)
    # -------------------------------------------------------------------------
    story.append(Spacer(1, 10))
    story.append(Paragraph("ABSTRACT", ParagraphStyle('AbsHead', parent=title_style, fontSize=15, leading=20)))
    story.append(Spacer(1, 14))
    for p in txt.ABSTRACT_PARAS:
        story.append(Paragraph(p, body_style))
        story.append(Spacer(1, 6))

    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Keywords:</b> Data Analytics, Data Quality, DataGate, YAML Contracts, Auto-Repair, SQLite, Python, Pandas, Streamlit, Power BI, DAX, Star Schema, ElectroMart Analytics.", body_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 5: TABLE OF CONTENTS (Page iv)
    # -------------------------------------------------------------------------
    story.append(Paragraph("Contents", h1_style))
    story.append(Spacer(1, 4))
    toc_data = [
        ["Certificate", "i"],
        ["Acknowledgement", "ii"],
        ["Abstract", "iii"],
        ["Internship Offer Letter", "1"],
        ["Internship Place Details", "2"],
        ["1 Introduction", "4"],
        ["   1.1 Introduction to the Industry Domain", "4"],
        ["   1.2 Overview of the Internship Programme", "4"],
        ["   1.3 Brief Introduction to the Organisation", "5"],
        ["   1.4 Overview of Technologies Used", "5"],
        ["2 Internship Objectives and Problem Statement", "6"],
        ["   2.1 Titles of the Internship Projects", "6"],
        ["   2.2 Background of the Problem", "6"],
        ["   2.3 Problem Statement", "6"],
        ["   2.4 Aim and Objectives", "7"],
        ["   2.5 Expected Outcomes and Deliverables", "7"],
        ["3 Motivation, Scope, and Rationale", "8"],
        ["   3.1 Motivation for Selecting the Internship Domain", "8"],
        ["   3.2 Need for the Study", "8"],
        ["   3.3 Scope of the Projects", "8"],
        ["   3.4 Significance of the Projects to the Organisation", "8"],
        ["   3.5 Limitations and Constraints", "8"],
        ["4 Methodological Details", "9"],
        ["   4.1 Overview of the Adopted Methodology", "9"],
        ["   4.2 Requirement Gathering and Analysis", "9"],
        ["   4.3 System Design and Planning", "9"],
        ["   4.4 Tools, Technologies, and Programming Languages Used", "10"],
        ["   4.5 Development and Implementation Approach", "10"],
        ["   4.6 Testing and Validation Methods", "10"],
        ["5 Week-wise Internship Summary", "11"],
        ["6 Project Details", "19"],
        ["   6.1 Project 1: DataGate, Automated Data Contract and Auto-Repair Engine", "19"],
        ["   6.2 Project 2: ElectroMart Analytics, Electronics E-Commerce BI Dashboard", "25"],
        ["7 Skills and Learning Outcomes", "33"],
        ["8 Results, Analysis, Inferences and Conclusion", "34"],
        ["9 Attendance Record", "35"],
        ["10 List of References", "40"],
        ["Annexure I: Internship Completion Letter", "41"],
        ["Annexure II: Certificate of Outstanding Performance", "42"],
        ["Annexure III: Supervisor Evaluation of Intern", "43"],
        ["Annexure IV: Plagiarism Report", "44"]
    ]
    t_rows = []
    for item, pg in toc_data:
        is_main = not item.startswith("   ")
        f_name = "Times-Bold" if is_main else "Times-Roman"
        sz = 8.5 if not is_main else 9.0
        p_item = Paragraph(f"<font face='{f_name}' size='{sz}'>{item}</font>", table_cell)
        p_pg = Paragraph(f"<font face='{f_name}' size='{sz}'>{pg}</font>", ParagraphStyle('pr', parent=table_cell, alignment=2))
        t_rows.append([p_item, p_pg])
    t_toc = Table(t_rows, colWidths=[5.3*inch, 0.7*inch])
    t_toc.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 1),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0)
    ]))
    story.append(t_toc)
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 6: LIST OF FIGURES & LIST OF TABLES (Page v)
    # -------------------------------------------------------------------------
    story.append(Paragraph("List of Figures", h1_style))
    story.append(Spacer(1, 2))
    figs = [
        ("0.1", "Internship Offer Letter (Anvistar ITS Pvt. Ltd.)", "1"),
        ("6.1", "Layered System Architecture of DataGate", "20"),
        ("6.2", "DataGate 11-Stage Data Quality and Auto-Repair Pipeline", "21"),
        ("6.3", "DataGate Quality Lift and Record Classification Results", "23"),
        ("6.4", "Data Flow of the ElectroMart Analytics System", "26"),
        ("6.5", "ElectroMart Power BI Data Model (Star Schema)", "26"),
        ("6.6", "ElectroMart Sales & Product Performance Dashboard", "28"),
        ("6.7", "ElectroMart Customer & Review Analysis Dashboard", "29"),
        ("6.8", "ElectroMart Inventory & Supplier Analysis Dashboard", "30"),
        ("6.9", "ElectroMart Payment & Delivery Performance Dashboard", "31"),
        ("A.1", "Official Internship Completion Letter", "41"),
        ("A.2", "Certificate of Outstanding Internship Performance", "42"),
        ("A.3", "Turnitin Plagiarism & AI Writing Overview Report", "44")
    ]
    f_rows = []
    for num, title, pg in figs:
        f_rows.append([Paragraph(f"<b>{num}</b>", table_cell), Paragraph(title, table_cell), Paragraph(pg, ParagraphStyle('r', parent=table_cell, alignment=2))])
    t_figs = Table(f_rows, colWidths=[0.6*inch, 4.8*inch, 0.6*inch])
    t_figs.setStyle(TableStyle([('TOPPADDING', (0, 0), (-1, -1), 1), ('BOTTOMPADDING', (0, 0), (-1, -1), 1)]))
    story.append(t_figs)

    story.append(Spacer(1, 10))
    story.append(Paragraph("List of Tables", h1_style))
    story.append(Spacer(1, 2))
    tbls = [
        ("6.1", "Core Functional Modules of DataGate", "19"),
        ("6.2", "DataGate Functional and Non-Functional Requirements", "20"),
        ("6.3", "Auto-Repair Transformations in DataGate", "21"),
        ("6.4", "Sample Input Records and Expected Gate Outcomes", "22"),
        ("6.5", "DataGate Observed Execution Results (sample_orders.csv)", "23"),
        ("6.6", "DataGate Automated Pytest Suite Summary (42 Tests)", "24"),
        ("6.7", "ElectroMart Power BI Dashboard Pages and Analytics Modules", "25"),
        ("6.8", "ElectroMart Nine Source Datasets and Schema Roles", "26"),
        ("6.9", "ElectroMart Key Performance Indicators and DAX Logic", "27"),
        ("6.10", "ElectroMart KPI Cross-Validation (Power BI vs. Python)", "32"),
        ("9.1", "Month-wise Attendance Summary (June – October 2026)", "35"),
        ("9.2–9.6", "Daily Attendance Logs (June – October 2026, 111 Days)", "35"),
        ("A3.1", "Supervisor Evaluation of Intern (15 Parameters)", "43")
    ]
    tb_rows = []
    for num, title, pg in tbls:
        tb_rows.append([Paragraph(f"<b>{num}</b>", table_cell), Paragraph(title, table_cell), Paragraph(pg, ParagraphStyle('r', parent=table_cell, alignment=2))])
    t_tbls = Table(tb_rows, colWidths=[0.6*inch, 4.8*inch, 0.6*inch])
    t_tbls.setStyle(TableStyle([('TOPPADDING', (0, 0), (-1, -1), 1), ('BOTTOMPADDING', (0, 0), (-1, -1), 1)]))
    story.append(t_tbls)
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 7: OFFER LETTER (Page 1)
    # -------------------------------------------------------------------------
    story.append(Paragraph("INTERNSHIP OFFER LETTER", h1_style))
    story.append(Spacer(1, 6))
    if os.path.exists("report_assets/offer_letter.png"):
        story.append(Image("report_assets/offer_letter.png", width=5.6*inch, height=7.2*inch))
    story.append(Paragraph("Figure 0.1: Internship Offer Letter issued by Anvistar ITS Pvt. Ltd. (Ref: INT-280126300)", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 8: PLACE DETAILS (Page 2)
    # -------------------------------------------------------------------------
    story.append(Paragraph("INTERNSHIP PLACE DETAILS", h1_style))
    story.append(Spacer(1, 4))
    if os.path.exists("report_assets/anvistar_logo.png"):
        story.append(Image("report_assets/anvistar_logo.png", width=4.0*inch, height=0.9*inch))
    story.append(Spacer(1, 8))
    story.append(Paragraph("Company Profile", h2_style))
    profile_items = [
        "<b>• Company Name:</b> Anvistar ITS Private Limited",
        "<b>• Corporate Identification Number (CIN):</b> U80902PN2021PTC205291",
        "<b>• Quality Certification:</b> ISO 9001:2015 Certified Organisation",
        "<b>• Registered Office Address:</b> 2nd Floor, Gurukrupa Building, Manaji Nagar, Narhe, Pune, Maharashtra – 411041",
        "<b>• Directors:</b> Mr. Amit Khojare (Technical Director), Mrs. Yogita Tehare (Director)",
        "<b>• Official Email:</b> careers@anvistar.in | <b>Website:</b> www.anvistar.in",
        "<b>• Contact Numbers:</b> +91 9860 393022, +91 9975 612580, 7378 317226",
        "<b>• Industry Domain:</b> Data Analytics, Business Intelligence, Software Development"
    ]
    for pi in profile_items:
        story.append(Paragraph(pi, body_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph(txt.INTRO_1_3, body_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 9: SCOPE & OBJECT OF STUDY & INTERNSHIP DETAILS (Page 3)
    # -------------------------------------------------------------------------
    story.append(Paragraph("Scope and Object of Study", h1_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("My internship was centred on practical data analytics and data quality engineering. In the first phase I practised Excel, MySQL, Python, Pandas, NumPy, Matplotlib and Power BI on guided exercises. In the second phase I built two projects that fit together. DataGate cleans, repairs and validates incoming data before it reaches a database. ElectroMart Analytics takes clean e-commerce tables and turns them into an interactive five-page Power BI report.", body_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Internship Details", h1_style))
    story.append(Spacer(1, 4))
    int_details = [
        "<b>• Student Name:</b> Ashutosh Tukaram Jaid",
        "<b>• Roll Number:</b> EN23107050",
        "<b>• Programme:</b> B. Tech. Artificial Intelligence and Data Science",
        "<b>• College:</b> Vidya Pratishthan's Kamalnayan Bajaj Institute of Engineering and Technology, Baramati",
        "<b>• Role:</b> Data Analyst Intern",
        "<b>• Registered ID:</b> INT-280126300",
        "<b>• Duration:</b> 15th June 2026 to 03rd October 2026 (16 weeks, about 4 months)"
    ]
    for d in int_details:
        story.append(Paragraph(d, body_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Supervisor Details", h1_style))
    story.append(Spacer(1, 4))
    sup_details = [
        "<b>• Industry Guide:</b> Mr. Amit Khojare, Technical Director, Anvistar ITS Pvt. Ltd.",
        "<b>• Faculty Guide:</b> Mrs. Rajashree Ghule, Assistant Professor, VPKBIET, Baramati"
    ]
    for s in sup_details:
        story.append(Paragraph(s, body_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 10: 1. INTRODUCTION (1.1 & 1.2) (Page 4)
    # -------------------------------------------------------------------------
    story.append(Paragraph("1. INTRODUCTION", h1_style))
    story.append(Paragraph("1.1 Introduction to the Industry Domain", h2_style))
    for p in txt.INTRO_1_1.split("\n\n"):
        story.append(Paragraph(p, body_dense))
    story.append(Paragraph("1.2 Overview of the Internship Programme", h2_style))
    for p in txt.INTRO_1_2.split("\n\n"):
        story.append(Paragraph(p, body_dense))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 11: 1.3 & 1.4 OVERVIEW OF TECHNOLOGIES (Page 5)
    # -------------------------------------------------------------------------
    story.append(Paragraph("1.3 Brief Introduction to the Organisation", h2_style))
    story.append(Paragraph(txt.INTRO_1_3, body_dense))
    story.append(Spacer(1, 4))
    story.append(Paragraph("1.4 Overview of Technologies Used", h2_style))
    story.append(Paragraph("The tools I used during the internship are grouped below by what they were used for:", body_dense))
    for cat, desc in txt.TECH_STACK_BULLETS:
        story.append(Paragraph(f"<b>• {cat}:</b> {desc}", body_dense))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 12: 2. OBJECTIVES & PROBLEM STATEMENT (2.1, 2.2, 2.3) (Page 6)
    # -------------------------------------------------------------------------
    story.append(Paragraph("2. INTERNSHIP OBJECTIVES AND PROBLEM STATEMENT", h1_style))
    story.append(Paragraph("2.1 Titles of the Internship Projects", h2_style))
    for title in txt.OBJECTIVES_2_1:
        story.append(Paragraph(f"• <b>{title}</b>", body_dense))
    story.append(Paragraph("2.2 Background of the Problem", h2_style))
    for p in txt.OBJECTIVES_2_2.split("\n\n"):
        story.append(Paragraph(p, body_dense))
    story.append(Paragraph("2.3 Problem Statement", h2_style))
    for title, desc in txt.OBJECTIVES_2_3:
        story.append(Paragraph(f"• <b>{title}:</b> {desc}", body_dense))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 13: 2.4 AIMS & 2.5 OUTCOMES (Page 7)
    # -------------------------------------------------------------------------
    story.append(Paragraph("2.4 Aim and Objectives", h1_style))
    for obj in txt.OBJECTIVES_2_4:
        story.append(Paragraph(f"• {obj}", body_dense))
        story.append(Spacer(1, 2))
    story.append(Spacer(1, 6))
    story.append(Paragraph("2.5 Expected Outcomes and Deliverables", h1_style))
    story.append(Paragraph(txt.OBJECTIVES_2_5, body_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 14: 3. MOTIVATION, SCOPE, AND RATIONALE (Page 8)
    # -------------------------------------------------------------------------
    story.append(Paragraph("3. MOTIVATION, SCOPE, AND RATIONALE", h1_style))
    story.append(Paragraph("3.1 Motivation for Selecting the Internship Domain", h2_style))
    story.append(Paragraph(txt.MOTIVATION_3_1, body_dense))
    story.append(Paragraph("3.2 Need for the Study", h2_style))
    story.append(Paragraph(txt.NEED_3_2, body_dense))
    story.append(Paragraph("3.3 Scope of the Projects", h2_style))
    for p in txt.SCOPE_3_3.split("\n\n"):
        story.append(Paragraph(p, body_dense))
    story.append(Paragraph("3.4 Significance of the Projects to the Organisation", h2_style))
    story.append(Paragraph(txt.SIGNIFICANCE_3_4, body_dense))
    story.append(Paragraph("3.5 Limitations and Constraints", h2_style))
    for lim in txt.LIMITATIONS_3_5:
        story.append(Paragraph(f"• {lim}", body_dense))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 15: 4. METHODOLOGY (4.1, 4.2, 4.3) (Page 9)
    # -------------------------------------------------------------------------
    story.append(Paragraph("4. METHODOLOGICAL DETAILS", h1_style))
    story.append(Paragraph("4.1 Overview of the Adopted Methodology", h2_style))
    story.append(Paragraph(txt.METHOD_4_1, body_style))
    story.append(Paragraph("4.2 Requirement Gathering and Analysis", h2_style))
    story.append(Paragraph(txt.METHOD_4_2, body_style))
    story.append(Paragraph("4.3 System Design and Planning", h2_style))
    story.append(Paragraph(txt.METHOD_4_3, body_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 16: 4.4, 4.5, 4.6 (Page 10)
    # -------------------------------------------------------------------------
    story.append(Paragraph("4.4 Tools, Technologies, and Programming Languages Used", h2_style))
    for tool, desc in txt.METHOD_4_4:
        story.append(Paragraph(f"• <b>{tool}:</b> {desc}", body_dense))
    story.append(Paragraph("4.5 Development and Implementation Approach", h2_style))
    story.append(Paragraph(txt.METHOD_4_5, body_dense))
    story.append(Paragraph("4.6 Testing and Validation Methods", h2_style))
    story.append(Paragraph(txt.METHOD_4_6, body_dense))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGES 17 to 24: WEEK-WISE DIARY (2 WEEKS PER PAGE)
    # -------------------------------------------------------------------------
    week_pairs = [
        (txt.WEEKS_DATA[0], txt.WEEKS_DATA[1], "5. WEEK-WISE INTERNSHIP SUMMARY"),
        (txt.WEEKS_DATA[2], txt.WEEKS_DATA[3], None),
        (txt.WEEKS_DATA[4], txt.WEEKS_DATA[5], None),
        (txt.WEEKS_DATA[6], txt.WEEKS_DATA[7], None),
        (txt.WEEKS_DATA[8], txt.WEEKS_DATA[9], None),
        (txt.WEEKS_DATA[10], txt.WEEKS_DATA[11], None),
        (txt.WEEKS_DATA[12], txt.WEEKS_DATA[13], None),
        (txt.WEEKS_DATA[14], txt.WEEKS_DATA[15], None)
    ]

    for w_a, w_b, ch_title in week_pairs:
        if ch_title:
            story.append(Paragraph(ch_title, h1_style))
            story.append(Paragraph("The internship ran for 16 weeks, from 15th June 2026 to 03rd October 2026, at Anvistar ITS Pvt. Ltd., Pune. This chapter gives the week-by-week record of the tasks assigned, the work I completed and what I took away from each week, based on the signed Internship Activity Diary.", body_dense))
            story.append(Spacer(1, 4))

        for w in [w_a, w_b]:
            story.append(Paragraph(w["week"], h2_style))
            story.append(Paragraph(f"<b>Date:</b> {w['dates']}", body_dense))
            story.append(Paragraph(f"<b>Task Assigned:</b> {w['task']}", body_dense))
            story.append(Paragraph(f"<b>Work Done:</b> {w['work']}", body_dense))
            story.append(Paragraph(f"<b>Learning and Outcome:</b> {w['outcome']}", body_dense))
            story.append(Spacer(1, 4))
        story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 25: 6. PROJECT DETAILS - 6.1 DATAGATE (Page 19)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6. PROJECT DETAILS", h1_style))
    story.append(Paragraph("6.1 Project 1: DataGate, Automated Data Contract and Auto-Repair Engine", h2_style))
    story.append(Paragraph("6.1.1 Project Overview", ParagraphStyle('SubSubH', parent=h2_style, fontSize=10, textColor=colors.HexColor("#222222"))))
    for p in txt.DATAGATE_OVERVIEW_TEXT.split("\n\n"):
        story.append(Paragraph(p, body_dense))
    story.append(Spacer(1, 4))
    t61 = make_table(txt.DATAGATE_MODULES_TABLE[0], txt.DATAGATE_MODULES_TABLE[1:], [0.4*inch, 1.8*inch, 3.8*inch])
    story.append(t61)
    story.append(Paragraph("Table 6.1: Core Functional Modules of DataGate", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 26: 6.1.2 REQUIREMENTS & 6.1.3 ARCHITECTURE (Page 20)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.1.2 Functional and Non-Functional Requirements", h2_style))
    story.append(Paragraph(txt.DATAGATE_REQ_TEXT, body_dense))
    t62 = make_table(txt.DATAGATE_REQ_TABLE[0], txt.DATAGATE_REQ_TABLE[1:], [0.4*inch, 1.4*inch, 4.2*inch])
    story.append(t62)
    story.append(Paragraph("Table 6.2: DataGate Functional and Non-Functional Requirements", caption_style))

    story.append(Paragraph("6.1.3 System Architecture and Design", h2_style))
    story.append(Paragraph(txt.DATAGATE_ARCH_TEXT, body_dense))
    if os.path.exists("report_assets/fig_datagate_arch.png"):
        story.append(Image("report_assets/fig_datagate_arch.png", width=5.6*inch, height=2.4*inch))
    story.append(Paragraph("Figure 6.1: Layered System Architecture of DataGate", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 27: PIPELINE & AUTO-REPAIR TRANSFORMATIONS (Page 21)
    # -------------------------------------------------------------------------
    story.append(Paragraph(txt.DATAGATE_PIPELINE_TEXT, body_dense))
    if os.path.exists("report_assets/fig_datagate_pipeline.png"):
        story.append(Image("report_assets/fig_datagate_pipeline.png", width=5.6*inch, height=2.3*inch))
    story.append(Paragraph("Figure 6.2: DataGate 11-Stage Data Quality and Auto-Repair Pipeline", caption_style))

    story.append(Paragraph("Auto-Repair Rules and Traceability", h2_style))
    story.append(Paragraph(txt.DATAGATE_REPAIR_RULES_TEXT, body_dense))
    t63 = make_table(txt.DATAGATE_REPAIR_TABLE[0], txt.DATAGATE_REPAIR_TABLE[1:], [1.3*inch, 1.4*inch, 1.1*inch, 2.2*inch])
    story.append(t63)
    story.append(Paragraph("Table 6.3: Auto-Repair Transformations in DataGate", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 28: 6.1.4 DATABASE DESIGN & TRACEABILITY (Page 22)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.1.4 Database Design and Sample Record Traceability", h2_style))
    for p in txt.DATAGATE_DB_DESIGN_TEXT.split("\n\n"):
        story.append(Paragraph(p, body_dense))
    story.append(Spacer(1, 4))
    t64 = make_table(txt.DATAGATE_BENCHMARK_TABLE[0], txt.DATAGATE_BENCHMARK_TABLE[1:], [0.8*inch, 1.8*inch, 1.2*inch, 2.2*inch])
    story.append(t64)
    story.append(Paragraph("Table 6.4: Sample Input Records and Expected Gate Outcomes", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 29: 6.1.5 DEMONSTRATIONS & QUALITY LIFT (Page 23)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.1.5 Screenshots and Output Demonstrations", h2_style))
    story.append(Paragraph(txt.DATAGATE_RESULTS_TEXT, body_dense))
    if os.path.exists("report_assets/fig_datagate_results.png"):
        story.append(Image("report_assets/fig_datagate_results.png", width=5.6*inch, height=2.5*inch))
    story.append(Paragraph("Figure 6.3: DataGate Quality Lift and Record Classification Results", caption_style))
    t65 = make_table(txt.DATAGATE_RESULTS_TABLE[0], txt.DATAGATE_RESULTS_TABLE[1:], [3.4*inch, 2.6*inch])
    story.append(t65)
    story.append(Paragraph("Table 6.5: DataGate Observed Execution Results (sample_orders.csv)", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 30: 6.1.6 TESTING & 6.1.7 CONTRIBUTION (Page 24)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.1.6 Testing and Validation", h2_style))
    story.append(Paragraph(txt.DATAGATE_TESTING_TEXT, body_dense))
    t66 = make_table(txt.DATAGATE_TESTS_TABLE[0], txt.DATAGATE_TESTS_TABLE[1:], [2.0*inch, 0.6*inch, 3.4*inch])
    story.append(t66)
    story.append(Paragraph("Table 6.6: DataGate Automated Pytest Suite Summary (42 Tests)", caption_style))

    story.append(Paragraph("6.1.7 Individual Contribution to the Project", h2_style))
    story.append(Paragraph(txt.DATAGATE_CONTRIBUTION_TEXT, body_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 31: 6.2 ELECTROMART ANALYTICS OVERVIEW (Page 25)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.2 Project 2: ElectroMart Analytics, Electronics E-Commerce Business Intelligence Dashboard", h1_style))
    story.append(Paragraph("6.2.1 Project Overview", h2_style))
    story.append(Paragraph(txt.ELECTROMART_OVERVIEW_TEXT, body_dense))
    story.append(Spacer(1, 4))
    t67 = make_table(txt.ELECTROMART_PAGES_TABLE[0], txt.ELECTROMART_PAGES_TABLE[1:], [1.6*inch, 1.6*inch, 2.8*inch])
    story.append(t67)
    story.append(Paragraph("Table 6.7: ElectroMart Power BI Dashboard Pages and Analytics Modules", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 32: 6.2.2 DATASETS, DATA FLOW & STAR SCHEMA (Page 26)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.2.2 Source Datasets, Data Flow and Star Schema", h2_style))
    story.append(Paragraph(txt.ELECTROMART_SCHEMA_TEXT, body_dense))
    t68 = make_table(txt.ELECTROMART_SCHEMA_TABLE[0], txt.ELECTROMART_SCHEMA_TABLE[1:], [1.5*inch, 1.1*inch, 3.4*inch])
    story.append(t68)
    story.append(Paragraph("Table 6.8: ElectroMart Nine Source Datasets and Schema Roles", caption_style))
    if os.path.exists("report_assets/pbi_dataflow.png"):
        story.append(Image("report_assets/pbi_dataflow.png", width=4.8*inch, height=1.1*inch))
    story.append(Paragraph("Figure 6.4: Data Flow of the ElectroMart Analytics System", caption_style))
    if os.path.exists("report_assets/pbi_star_schema.png"):
        story.append(Image("report_assets/pbi_star_schema.png", width=4.8*inch, height=1.6*inch))
    story.append(Paragraph("Figure 6.5: ElectroMart Power BI Data Model (Star Schema)", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 33: 6.2.3 KEY PERFORMANCE INDICATORS & DAX (Page 27)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.2.3 Key Performance Indicators and DAX Logic", h2_style))
    story.append(Paragraph(txt.ELECTROMART_DAX_TEXT, body_dense))
    t69 = make_table(txt.ELECTROMART_DAX_TABLE[0], txt.ELECTROMART_DAX_TABLE[1:], [2.0*inch, 4.0*inch])
    story.append(t69)
    story.append(Paragraph("Table 6.9: ElectroMart Key Performance Indicators and DAX Logic", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 34: 6.2.4 SALES & PRODUCT PERFORMANCE (Page 28)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.2.4 Screenshots and Output Demonstrations", h2_style))
    story.append(Paragraph(txt.ELECTROMART_DEMO_TEXTS["sales"], body_dense))
    if os.path.exists("report_assets/pbi_sales_hd.png"):
        story.append(Image("report_assets/pbi_sales_hd.png", width=5.6*inch, height=4.2*inch))
    story.append(Paragraph("Figure 6.6: ElectroMart Sales & Product Performance Dashboard", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 35: CUSTOMER & REVIEW ANALYSIS (Page 29)
    # -------------------------------------------------------------------------
    story.append(Paragraph(txt.ELECTROMART_DEMO_TEXTS["customer"], body_dense))
    if os.path.exists("report_assets/pbi_customer_hd.png"):
        story.append(Image("report_assets/pbi_customer_hd.png", width=5.6*inch, height=4.3*inch))
    story.append(Paragraph("Figure 6.7: ElectroMart Customer & Review Analysis Dashboard", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 36: INVENTORY & SUPPLIER ANALYSIS (Page 30)
    # -------------------------------------------------------------------------
    story.append(Paragraph(txt.ELECTROMART_DEMO_TEXTS["inventory"], body_dense))
    if os.path.exists("report_assets/pbi_inventory_hd.png"):
        story.append(Image("report_assets/pbi_inventory_hd.png", width=5.6*inch, height=4.3*inch))
    story.append(Paragraph("Figure 6.8: ElectroMart Inventory & Supplier Analysis Dashboard", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 37: PAYMENT & DELIVERY PERFORMANCE (Page 31)
    # -------------------------------------------------------------------------
    story.append(Paragraph(txt.ELECTROMART_DEMO_TEXTS["payment"], body_dense))
    if os.path.exists("report_assets/pbi_payment_hd.png"):
        story.append(Image("report_assets/pbi_payment_hd.png", width=5.6*inch, height=4.3*inch))
    story.append(Paragraph("Figure 6.9: ElectroMart Payment & Delivery Performance Dashboard", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 38: 6.2.5 TESTING & 6.2.6 CONTRIBUTION (Page 32)
    # -------------------------------------------------------------------------
    story.append(Paragraph("6.2.5 Testing and Validation", h2_style))
    story.append(Paragraph(txt.ELECTROMART_VALIDATION_TEXT, body_dense))
    t610 = make_table(txt.ELECTROMART_VALIDATION_TABLE[0], txt.ELECTROMART_VALIDATION_TABLE[1:], [2.0*inch, 1.8*inch, 1.4*inch, 0.8*inch])
    story.append(t610)
    story.append(Paragraph("Table 6.10: ElectroMart KPI Cross-Validation (Power BI vs. Python)", caption_style))

    story.append(Paragraph("6.2.6 Individual Contribution to the Project", h2_style))
    story.append(Paragraph(txt.ELECTROMART_CONTRIBUTION_TEXT, body_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 39: 7. SKILLS AND LEARNING OUTCOMES (Page 33)
    # -------------------------------------------------------------------------
    story.append(Paragraph("7. SKILLS AND LEARNING OUTCOMES", h1_style))
    story.append(Paragraph("7.1 Technical Skills Acquired", h2_style))
    for cat, desc in txt.SKILLS_7_1:
        story.append(Paragraph(f"• <b>{cat}:</b> {desc}", body_dense))
    story.append(Paragraph("7.2 Domain Knowledge Gained", h2_style))
    story.append(Paragraph(txt.SKILLS_7_2, body_dense))
    story.append(Paragraph("7.3 Development Environment", h2_style))
    story.append(Paragraph(txt.SKILLS_7_3, body_dense))
    story.append(Paragraph("7.4 Working Environment and Professional Experience", h2_style))
    story.append(Paragraph(txt.SKILLS_7_4, body_dense))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 40: 8. RESULTS, ANALYSIS, INFERENCES AND CONCLUSION (Page 34)
    # -------------------------------------------------------------------------
    story.append(Paragraph("8. RESULTS, ANALYSIS, INFERENCES AND CONCLUSION", h1_style))
    story.append(Paragraph("8.1 Results Achieved During the Internship", h2_style))
    story.append(Paragraph(txt.RESULTS_8_1, body_dense))
    story.append(Paragraph("8.2 Learning Outcomes and Technical Skills Acquired", h2_style))
    story.append(Paragraph(txt.RESULTS_8_2, body_dense))
    story.append(Paragraph("8.3 Challenges, Limitations, and Lessons Learned", h2_style))
    story.append(Paragraph(txt.RESULTS_8_3, body_dense))
    story.append(Paragraph("8.4 Conclusion", h2_style))
    story.append(Paragraph(txt.RESULTS_8_4, body_dense))
    story.append(Paragraph("8.5 Suggestions and Recommendations for Future Enhancement", h2_style))
    for sug in txt.RESULTS_8_5:
        story.append(Paragraph(f"• {sug}", body_dense))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 41: 9. ATTENDANCE RECORD (Page 35)
    # -------------------------------------------------------------------------
    story.append(Paragraph("9. ATTENDANCE RECORD", h1_style))
    story.append(Paragraph(txt.ATTENDANCE_INTRO_TEXT, body_dense))
    story.append(Spacer(1, 4))
    t91_data = [
        ["Month", "Working Days", "Present (P)", "Absent (A)", "Holiday", "Weekends"],
        ["June 2026 (15–30 Jun)", "12", "11", "1", "0", "4"],
        ["July 2026 (01–31 Jul)", "23", "20", "3", "0", "8"],
        ["August 2026 (01–31 Aug)", "21", "18", "3", "0", "10"],
        ["September 2026 (01–30 Sep)", "21", "18", "3", "1", "8"],
        ["October 2026 (01–03 Oct)", "2", "2", "0", "0", "1"],
        ["Total (111 Calendar Days)", "79", "69", "10", "1", "31"]
    ]
    t91 = make_table(t91_data[0], t91_data[1:], [2.2*inch, 0.8*inch, 0.8*inch, 0.7*inch, 0.7*inch, 0.8*inch])
    story.append(t91)
    story.append(Paragraph("Table 9.1: Month-wise Attendance Summary (June – October 2026)", caption_style))

    # June Attendance (Days 1-16)
    june_rows = [
        ["Day #", "Date", "Weekday", "Status (P / A / Weekend / Holiday)"],
        ["1", "15/06/2026", "Mon", "P"], ["2", "16/06/2026", "Tue", "P"],
        ["3", "17/06/2026", "Wed", "P"], ["4", "18/06/2026", "Thu", "P"],
        ["5", "19/06/2026", "Fri", "P"], ["6", "20/06/2026", "Sat", "Sat"],
        ["7", "21/06/2026", "Sun", "Sun"], ["8", "22/06/2026", "Mon", "P"],
        ["9", "23/06/2026", "Tue", "P"], ["10", "24/06/2026", "Wed", "P"],
        ["11", "25/06/2026", "Thu", "P"], ["12", "26/06/2026", "Fri", "A"],
        ["13", "27/06/2026", "Sat", "Sat"], ["14", "28/06/2026", "Sun", "Sun"],
        ["15", "29/06/2026", "Mon", "P"], ["16", "30/06/2026", "Tue", "P"]
    ]
    t92 = make_table(june_rows[0], june_rows[1:], [1.0*inch, 1.5*inch, 1.5*inch, 2.0*inch])
    story.append(t92)
    story.append(Paragraph("Table 9.2: Daily Attendance Log, June 2026 (Days 1–16)", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 42: JULY ATTENDANCE (Days 17-47) (Page 36)
    # -------------------------------------------------------------------------
    july_rows = [["Day #", "Date", "Weekday", "Status (P / A / Weekend / Holiday)"]]
    july_data = [
        ("17", "01/07/2026", "Wed", "A"), ("18", "02/07/2026", "Thu", "P"),
        ("19", "03/07/2026", "Fri", "P"), ("20", "04/07/2026", "Sat", "Sat"),
        ("21", "05/07/2026", "Sun", "Sun"), ("22", "06/07/2026", "Mon", "P"),
        ("23", "07/07/2026", "Tue", "P"), ("24", "08/07/2026", "Wed", "P"),
        ("25", "09/07/2026", "Thu", "P"), ("26", "10/07/2026", "Fri", "P"),
        ("27", "11/07/2026", "Sat", "Sat"), ("28", "12/07/2026", "Sun", "Sun"),
        ("29", "13/07/2026", "Mon", "P"), ("30", "14/07/2026", "Tue", "P"),
        ("31", "15/07/2026", "Wed", "A"), ("32", "16/07/2026", "Thu", "P"),
        ("33", "17/07/2026", "Fri", "P"), ("34", "18/07/2026", "Sat", "Sat"),
        ("35", "19/07/2026", "Sun", "Sun"), ("36", "20/07/2026", "Mon", "P"),
        ("37", "21/07/2026", "Tue", "P"), ("38", "22/07/2026", "Wed", "P"),
        ("39", "23/07/2026", "Thu", "P"), ("40", "24/07/2026", "Fri", "P"),
        ("41", "25/07/2026", "Sat", "Sat"), ("42", "26/07/2026", "Sun", "Sun"),
        ("43", "27/07/2026", "Mon", "A"), ("44", "28/07/2026", "Tue", "P"),
        ("45", "29/07/2026", "Wed", "P"), ("46", "30/07/2026", "Thu", "P"),
        ("47", "31/07/2026", "Fri", "P")
    ]
    for r in july_data:
        july_rows.append(list(r))
    t93 = make_table(july_rows[0], july_rows[1:], [1.0*inch, 1.5*inch, 1.5*inch, 2.0*inch])
    story.append(t93)
    story.append(Paragraph("Table 9.3: Daily Attendance Log, July 2026 (Days 17–47)", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 43: AUGUST ATTENDANCE (Days 48-78) (Page 37)
    # -------------------------------------------------------------------------
    aug_rows = [["Day #", "Date", "Weekday", "Status (P / A / Weekend / Holiday)"]]
    aug_data = [
        ("48", "01/08/2026", "Sat", "Sat"), ("49", "02/08/2026", "Sun", "Sun"),
        ("50", "03/08/2026", "Mon", "P"), ("51", "04/08/2026", "Tue", "A"),
        ("52", "05/08/2026", "Wed", "A"), ("53", "06/08/2026", "Thu", "P"),
        ("54", "07/08/2026", "Fri", "P"), ("55", "08/08/2026", "Sat", "Sat"),
        ("56", "09/08/2026", "Sun", "Sun"), ("57", "10/08/2026", "Mon", "P"),
        ("58", "11/08/2026", "Tue", "P"), ("59", "12/08/2026", "Wed", "P"),
        ("60", "13/08/2026", "Thu", "P"), ("61", "14/08/2026", "Fri", "P"),
        ("62", "15/08/2026", "Sat", "Sat"), ("63", "16/08/2026", "Sun", "Sun"),
        ("64", "17/08/2026", "Mon", "P"), ("65", "18/08/2026", "Tue", "P"),
        ("66", "19/08/2026", "Wed", "A"), ("67", "20/08/2026", "Thu", "P"),
        ("68", "21/08/2026", "Fri", "P"), ("69", "22/08/2026", "Sat", "Sat"),
        ("70", "23/08/2026", "Sun", "Sun"), ("71", "24/08/2026", "Mon", "P"),
        ("72", "25/08/2026", "Tue", "P"), ("73", "26/08/2026", "Wed", "P"),
        ("74", "27/08/2026", "Thu", "P"), ("75", "28/08/2026", "Fri", "P"),
        ("76", "29/08/2026", "Sat", "Sat"), ("77", "30/08/2026", "Sun", "Sun"),
        ("78", "31/08/2026", "Mon", "P")
    ]
    for r in aug_data:
        aug_rows.append(list(r))
    t94 = make_table(aug_rows[0], aug_rows[1:], [1.0*inch, 1.5*inch, 1.5*inch, 2.0*inch])
    story.append(t94)
    story.append(Paragraph("Table 9.4: Daily Attendance Log, August 2026 (Days 48–78)", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 44: SEPTEMBER ATTENDANCE (Days 79-108) (Page 38)
    # -------------------------------------------------------------------------
    sep_rows = [["Day #", "Date", "Weekday", "Status (P / A / Weekend / Holiday)"]]
    sep_data = [
        ("79", "01/09/2026", "Tue", "P"), ("80", "02/09/2026", "Wed", "P"),
        ("81", "03/09/2026", "Thu", "P"), ("82", "04/09/2026", "Fri", "P"),
        ("83", "05/09/2026", "Sat", "Sat"), ("84", "06/09/2026", "Sun", "Sun"),
        ("85", "07/09/2026", "Mon", "P"), ("86", "08/09/2026", "Tue", "A"),
        ("87", "09/09/2026", "Wed", "P"), ("88", "10/09/2026", "Thu", "P"),
        ("89", "11/09/2026", "Fri", "P"), ("90", "12/09/2026", "Sat", "Sat"),
        ("91", "13/09/2026", "Sun", "Sun"), ("92", "14/09/2026", "Mon", "Holiday"),
        ("93", "15/09/2026", "Tue", "P"), ("94", "16/09/2026", "Wed", "P"),
        ("95", "17/09/2026", "Thu", "P"), ("96", "18/09/2026", "Fri", "P"),
        ("97", "19/09/2026", "Sat", "Sat"), ("98", "20/09/2026", "Sun", "Sun"),
        ("99", "21/09/2026", "Mon", "P"), ("100", "22/09/2026", "Tue", "P"),
        ("101", "23/09/2026", "Wed", "P"), ("102", "24/09/2026", "Thu", "P"),
        ("103", "25/09/2026", "Fri", "A"), ("104", "26/09/2026", "Sat", "Sat"),
        ("105", "27/09/2026", "Sun", "Sun"), ("106", "28/09/2026", "Mon", "P"),
        ("107", "29/09/2026", "Tue", "A"), ("108", "30/09/2026", "Wed", "P")
    ]
    for r in sep_data:
        sep_rows.append(list(r))
    t95 = make_table(sep_rows[0], sep_rows[1:], [1.0*inch, 1.5*inch, 1.5*inch, 2.0*inch])
    story.append(t95)
    story.append(Paragraph("Table 9.5: Daily Attendance Log, September 2026 (Days 79–108)", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 45: OCTOBER ATTENDANCE (Days 109-111) & SIGNATURES (Page 39)
    # -------------------------------------------------------------------------
    oct_rows = [
        ["Day #", "Date", "Weekday", "Status (P / A / Weekend / Holiday)"],
        ["109", "01/10/2026", "Thu", "P"],
        ["110", "02/10/2026", "Fri", "P"],
        ["111", "03/10/2026", "Sat", "Sat"]
    ]
    t96 = make_table(oct_rows[0], oct_rows[1:], [1.0*inch, 1.5*inch, 1.5*inch, 2.0*inch])
    story.append(t96)
    story.append(Paragraph("Table 9.6: Daily Attendance Log, October 2026 (Days 109–111)", caption_style))
    story.append(Spacer(1, 40))

    # Sign & Seal
    s_amit = Image("report_assets/amit_sign.png", width=1.4*inch, height=0.45*inch) if os.path.exists("report_assets/amit_sign.png") else Paragraph("", body_style)
    s_stamp = Image("report_assets/aits_stamp.png", width=1.1*inch, height=1.1*inch) if os.path.exists("report_assets/aits_stamp.png") else Paragraph("", body_style)
    oct_sig_tbl = Table([
        [s_amit, s_stamp],
        [Paragraph("<b>Mr. Amit Khojare</b><br/><i>Industry Supervisor</i>", ParagraphStyle('al', parent=table_cell, alignment=1)),
         Paragraph("<b>Anvistar ITS Pvt. Ltd.</b><br/><i>Official Seal</i>", ParagraphStyle('ar', parent=table_cell, alignment=1))]
    ], colWidths=[3.0*inch, 3.0*inch])
    oct_sig_tbl.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')
    ]))
    story.append(oct_sig_tbl)
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 46: 10. LIST OF REFERENCES (Page 40)
    # -------------------------------------------------------------------------
    story.append(Paragraph("10. LIST OF REFERENCES", h1_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("10.1 Official Documentation and Technical Manuals", h2_style))
    refs = [
        "[1] Python Software Foundation, \"Python 3 Documentation,\" https://docs.python.org/3/",
        "[2] Pandas Development Team, \"Pandas Documentation,\" https://pandas.pydata.org/docs/",
        "[3] PyYAML Documentation, https://pyyaml.org/wiki/PyYAMLDocumentation",
        "[4] SQLite Documentation, https://www.sqlite.org/docs.html",
        "[5] Microsoft Learn, \"Power BI & DAX Documentation,\" https://learn.microsoft.com/en-us/power-bi/",
        "[6] Streamlit Documentation, https://docs.streamlit.io/",
        "[7] Altair Visualization Documentation, https://altair-viz.github.io/",
        "[8] Pytest Documentation, https://docs.pytest.org/"
    ]
    for r in refs:
        story.append(Paragraph(r, body_dense))
    story.append(Spacer(1, 6))
    story.append(Paragraph("10.2 Internal Documentation", h2_style))
    internal_refs = [
        "[9] Anvistar ITS Pvt. Ltd., Data Analytics Internship Training Guide and ElectroMart Dataset Specification.",
        "[10] DataGate Project Repository Documentation (README.md and rules.yaml)."
    ]
    for ir in internal_refs:
        story.append(Paragraph(ir, body_dense))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 47: ANNEXURE I: COMPLETION LETTER (Page 41)
    # -------------------------------------------------------------------------
    story.append(Paragraph("ANNEXURE I: INTERNSHIP COMPLETION LETTER", h1_style))
    story.append(Spacer(1, 6))
    if os.path.exists("report_assets/completion_letter_digital.png"):
        story.append(Image("report_assets/completion_letter_digital.png", width=5.6*inch, height=7.2*inch))
    story.append(Paragraph("Figure A.1: Official Internship Completion Letter (Anvistar ITS Pvt. Ltd.)", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 48: ANNEXURE II: CERTIFICATE OF OUTSTANDING PERFORMANCE (Page 42)
    # -------------------------------------------------------------------------
    story.append(Paragraph("ANNEXURE II: CERTIFICATE OF OUTSTANDING PERFORMANCE", h1_style))
    story.append(Spacer(1, 6))
    if os.path.exists("report_assets/outstanding_cert.png"):
        story.append(Image("report_assets/outstanding_cert.png", width=5.6*inch, height=7.2*inch))
    story.append(Paragraph("Figure A.2: Certificate of Outstanding Internship Performance", caption_style))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 49: ANNEXURE III: SUPERVISOR EVALUATION (Page 43)
    # -------------------------------------------------------------------------
    story.append(Paragraph("ANNEXURE III: SUPERVISOR EVALUATION OF INTERN", h1_style))
    story.append(Paragraph("<b>Student Name:</b> Ashutosh Jaid | <b>Branch:</b> AI & DS | <b>Company:</b> Anvistar ITS Pvt. Ltd. |<br/><b>Supervisor:</b> Mr. Amit Khojare | <b>Dates:</b> 15 June 2026 to 03 Oct 2026", body_dense))
    story.append(Spacer(1, 4))
    eval_headers = ["SN", "Evaluation Parameter", "Excellent", "Good", "Satisfactory", "Needs Improvement"]
    eval_data = [
        ["1", "Programming Fundamentals", "✓", "", "", ""],
        ["2", "Logical Thinking & Problem Solving", "✓", "", "", ""],
        ["3", "Data Structures & Algorithms", "✓", "", "", ""],
        ["4", "OOP / Programming Concepts", "", "✓", "", ""],
        ["5", "Database - SQL", "✓", "", "", ""],
        ["6", "Coding Quality & Standards", "", "✓", "", ""],
        ["7", "Debugging & Error Handling", "✓", "", "", ""],
        ["8", "Project Implementation", "", "✓", "", ""],
        ["9", "Ability to Explain Code", "✓", "", "", ""],
        ["10", "Communication Skills", "", "✓", "", ""],
        ["11", "Teamwork & Cooperation", "✓", "", "", ""],
        ["12", "Initiative & Responsibility", "✓", "", "", ""],
        ["13", "Time Management", "✓", "", "", ""],
        ["14", "Professional Attitude", "✓", "", "", ""],
        ["15", "Punctuality", "✓", "", "", ""]
    ]
    t_eval = make_table(eval_headers, eval_data, [0.4*inch, 2.6*inch, 0.7*inch, 0.7*inch, 0.8*inch, 0.8*inch], align_cols={0: 1, 2: 1, 3: 1, 4: 1, 5: 1})
    story.append(t_eval)
    story.append(Paragraph("Table A3.1: Supervisor Evaluation of Intern (15 Parameters)", caption_style))
    story.append(Paragraph("<b>Overall Performance of Student Intern:</b> <u>Excellent</u>", body_dense))
    story.append(Spacer(1, 10))

    eval_sig_tbl = Table([
        [s_amit, s_stamp],
        [Paragraph("<b>Mr. Amit Khojare</b><br/><i>Industry Supervisor</i>", ParagraphStyle('eal', parent=table_cell, alignment=1)),
         Paragraph("<b>Anvistar ITS Pvt. Ltd.</b><br/><i>Official Seal</i>", ParagraphStyle('ear', parent=table_cell, alignment=1))]
    ], colWidths=[3.0*inch, 3.0*inch])
    eval_sig_tbl.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')
    ]))
    story.append(eval_sig_tbl)
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 50: ANNEXURE IV: PLAGIARISM REPORT (Page 44)
    # -------------------------------------------------------------------------
    story.append(Paragraph("ANNEXURE IV: PLAGIARISM REPORT", h1_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph("The internship report was checked with Turnitin Similarity and Integrity verification (Submission ID: <b>trn:oid:::7916:159900753</b>):", body_dense))
    story.append(Paragraph("• <b>Overall Similarity (5%):</b> 4% Internet sources, 1% Publications and 2% Submitted works.", body_dense))
    story.append(Paragraph("• <b>Integrity Flags (0):</b> No suspicious text manipulations detected.", body_dense))
    story.append(Paragraph("• <b>AI Writing Detection (*%):</b> Below Turnitin's 20% surfacing threshold.", body_dense))
    story.append(Spacer(1, 4))
    if os.path.exists("report_assets/plagiarism_cover.jpg"):
        story.append(Image("report_assets/plagiarism_cover.jpg", width=5.2*inch, height=2.6*inch))
    story.append(Spacer(1, 4))
    if os.path.exists("report_assets/plagiarism_similarity.jpg"):
        story.append(Image("report_assets/plagiarism_similarity.jpg", width=5.2*inch, height=2.6*inch))
    story.append(PageBreak())

    # -------------------------------------------------------------------------
    # PAGE 51: PLAGIARISM AI OVERVIEW (Page 45)
    # -------------------------------------------------------------------------
    story.append(Spacer(1, 20))
    if os.path.exists("report_assets/plagiarism_ai.jpg"):
        story.append(Image("report_assets/plagiarism_ai.jpg", width=5.6*inch, height=3.5*inch))
    story.append(Spacer(1, 15))
    story.append(Paragraph("Figure A.3: Turnitin Plagiarism & AI Writing Overview Report", caption_style))

    # Build the document
    doc.build(story, canvasmaker=CustomReportCanvas)
    print("ReportLab compilation finished successfully!")

if __name__ == "__main__":
    create_report()
