# -*- coding: utf-8 -*-
"""
Generate comprehensive humanized Internship_Report_Ashutosh_Jaid.docx
Includes all chapters, detailed tables, high-resolution figures, signatures,
and full 16-week diary.
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

import master_humanized_text as txt

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_styled_table(doc, headers, data, col_widths=None):
    table = doc.add_table(rows=len(data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Header Row
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1B365D")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=150, right=150)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)

    # Data Rows
    for r_idx, row_data in enumerate(data):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F7F9FC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, cell_value in enumerate(row_data):
            row_cells[c_idx].text = str(cell_value)
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=120, right=120)
            p = row_cells[c_idx].paragraphs[0]
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(9.5)
                r.font.color.rgb = RGBColor(30, 30, 30)

    # Column widths
    if col_widths:
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)

    doc.add_paragraph() # Spacing
    return table

def add_heading_1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = RGBColor(27, 54, 93)
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(35, 35, 35)
    return p

def add_body_p(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.25
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(11)
        rb.font.bold = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(25, 25, 25)
    return p

def add_centered_image(doc, img_path, width_in_inches, caption=None):
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run()
        run.add_picture(img_path, width=Inches(width_in_inches))
        if caption:
            cp = doc.add_paragraph()
            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cp.paragraph_format.space_before = Pt(2)
            cp.paragraph_format.space_after = Pt(8)
            cr = cp.add_run(caption)
            cr.font.name = "Times New Roman"
            cr.font.size = Pt(9.5)
            cr.font.italic = True
            cr.font.color.rgb = RGBColor(80, 80, 80)

def generate_docx():
    doc = Document()

    # Page Margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.1)
        section.right_margin = Inches(1.0)

    # -------------------------------------------------------------------------
    # COVER PAGE
    # -------------------------------------------------------------------------
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(20)
    p_title.paragraph_format.space_after = Pt(10)
    r = p_title.add_run("INTERNSHIP REPORT\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)
    r.font.bold = True

    r2 = p_title.add_run("On\n")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(13)
    r2.font.italic = True

    r3 = p_title.add_run("DataGate Quality Engine & ElectroMart Analytics:\nData Quality Automation and Business Intelligence\n")
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(15)
    r3.font.bold = True
    r3.font.color.rgb = RGBColor(27, 54, 93)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(15)
    p_sub.paragraph_format.space_after = Pt(15)
    r4 = p_sub.add_run("Submitted by\n")
    r4.font.italic = True
    r5 = p_sub.add_run("Ashutosh Tukaram Jaid\n")
    r5.font.bold = True
    r5.font.size = Pt(13)
    r6 = p_sub.add_run("B.Tech Artificial Intelligence & Data Science\nRoll No. EN23107050\n\n")
    r7 = p_sub.add_run("In partial fulfillment of the requirements for the degree of\n")
    r7.font.italic = True
    r8 = p_sub.add_run("Bachelor of Technology in ARTIFICIAL INTELLIGENCE & DATA SCIENCE\n\n")
    r8.font.bold = True
    r9 = p_sub.add_run("Under the guidance of\n")
    r9.font.italic = True
    r10 = p_sub.add_run("Mrs. Rajashree Ghule (Faculty Guide)\nMr. Amit Khojare (Industry Guide, Technical Director, Anvistar ITS Pvt. Ltd.)\n")
    r10.font.bold = True

    add_centered_image(doc, "report_assets/vpkbiet_logo.png", 1.2)

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(10)
    p_inst.paragraph_format.space_after = Pt(10)
    ri = p_inst.add_run("DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE\nVIDYA PRATISHTHAN'S\nKAMALNAYAN BAJAJ INSTITUTE OF ENGINEERING\nAND TECHNOLOGY, BARAMATI\n2026 - 2027")
    ri.font.bold = True
    ri.font.size = Pt(11)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CERTIFICATE
    # -------------------------------------------------------------------------
    add_heading_1(doc, "CERTIFICATE")
    for para in txt.CERTIFICATE_TEXT.split("\n\n"):
        add_body_p(doc, para)

    # Signatures
    sig_table = doc.add_table(rows=1, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = sig_table.rows[0].cells
    c1.width = Inches(3.2)
    c2.width = Inches(3.2)
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists("report_assets/amit_sign.png"):
        p1.add_run().add_picture("report_assets/amit_sign.png", height=Inches(0.6))
    p1.add_run("\nMr. Amit Khojare\nIndustry Guide (Technical Director)")

    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.add_run("\n\nMrs. Rajashree Ghule\nFaculty Guide")

    # Examiners
    p_ex = doc.add_paragraph()
    p_ex.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ex.paragraph_format.space_before = Pt(15)
    p_ex.add_run("External Examiner\n").font.bold = True

    coord_table = doc.add_table(rows=1, cols=3)
    coord_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cc1, cc2, cc3 = coord_table.rows[0].cells
    cc1.paragraphs[0].add_run("Dr. Yogita Sinkar\nInternship Coordinator").font.size = Pt(9.5)
    cc2.paragraphs[0].add_run("Dr. C. S. Kulkarni\nHead of Department").font.size = Pt(9.5)
    cc3.paragraphs[0].add_run("Dr. S. B. Lande\nPrincipal").font.size = Pt(9.5)

    p_stamp = doc.add_paragraph()
    p_stamp.paragraph_format.space_before = Pt(10)
    p_stamp.add_run("Date: \t\t\t\t\t")
    if os.path.exists("report_assets/aits_stamp.png"):
        p_stamp.add_run().add_picture("report_assets/aits_stamp.png", height=Inches(0.7))

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # ACKNOWLEDGEMENT
    # -------------------------------------------------------------------------
    add_heading_1(doc, "ACKNOWLEDGEMENT")
    for para in txt.ACKNOWLEDGEMENT_PARAS:
        add_body_p(doc, para)

    p_sig_ack = doc.add_paragraph()
    p_sig_ack.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig_ack.paragraph_format.space_before = Pt(20)
    r_ack = p_sig_ack.add_run("Ashutosh Tukaram Jaid\nRoll No. EN23107050\nB. Tech. Artificial Intelligence and Data Science")
    r_ack.font.bold = True

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # ABSTRACT
    # -------------------------------------------------------------------------
    add_heading_1(doc, "ABSTRACT")
    for para in txt.ABSTRACT_PARAS:
        add_body_p(doc, para)

    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_before = Pt(10)
    r_kwh = p_kw.add_run("Keywords: ")
    r_kwh.font.bold = True
    p_kw.add_run("Data Analytics, Data Quality, DataGate, YAML Contracts, Auto-Repair, SQLite, Python, Pandas, Streamlit, Power BI, DAX, Star Schema, ElectroMart Analytics.")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # OFFER LETTER & PLACE DETAILS
    # -------------------------------------------------------------------------
    add_heading_1(doc, "INTERNSHIP OFFER LETTER")
    add_centered_image(doc, "report_assets/offer_letter.png", 5.2, "Figure 0.1: Internship Offer Letter issued by Anvistar ITS Pvt. Ltd. (Ref: INT-280126300)")

    doc.add_page_break()

    add_heading_1(doc, "INTERNSHIP PLACE DETAILS")
    add_centered_image(doc, "report_assets/anvistar_logo.png", 3.2)
    add_heading_2(doc, "Company Profile")
    add_body_p(doc, "Company Name: Anvistar ITS Private Limited")
    add_body_p(doc, "Corporate Identification Number (CIN): U80902PN2021PTC205291")
    add_body_p(doc, "Quality Certification: ISO 9001:2015 Certified Organisation")
    add_body_p(doc, "Registered Office Address: 2nd Floor, Gurukrupa Building, Manaji Nagar, Narhe, Pune, Maharashtra – 411041")
    add_body_p(doc, "Directors: Mr. Amit Khojare (Technical Director), Mrs. Yogita Tehare (Director)")
    add_body_p(doc, "Official Email: careers@anvistar.in | Website: www.anvistar.in")
    add_body_p(doc, "Contact Numbers: +91 9860 393022, +91 9975 612580, 7378 317226")
    add_body_p(doc, "Industry Domain: Data Analytics, Business Intelligence, Software Development")
    add_body_p(doc, txt.INTRO_1_3)

    add_heading_2(doc, "Scope and Object of Study")
    add_body_p(doc, "My internship was centred on practical data analytics and data quality engineering. In the first phase I practised Excel, MySQL, Python, Pandas, NumPy, Matplotlib and Power BI on guided exercises. In the second phase I built two projects that fit together. DataGate cleans, repairs and validates incoming data before it reaches a database. ElectroMart Analytics takes clean e-commerce tables and turns them into an interactive five-page Power BI report.")

    add_heading_2(doc, "Internship Details")
    add_body_p(doc, "Student Name: Ashutosh Tukaram Jaid | Roll No: EN23107050")
    add_body_p(doc, "Programme: B. Tech. Artificial Intelligence and Data Science | VPKBIET, Baramati")
    add_body_p(doc, "Role: Data Analyst Intern | Registered ID: INT-280126300")
    add_body_p(doc, "Duration: 15th June 2026 to 03rd October 2026 (16 weeks, about 4 months)")
    add_body_p(doc, "Supervisors: Mr. Amit Khojare (Industry Guide) & Mrs. Rajashree Ghule (Faculty Guide)")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 1: INTRODUCTION
    # -------------------------------------------------------------------------
    add_heading_1(doc, "1. INTRODUCTION")
    add_heading_2(doc, "1.1 Introduction to the Industry Domain")
    for p in txt.INTRO_1_1.split("\n\n"):
        add_body_p(doc, p)

    add_heading_2(doc, "1.2 Overview of the Internship Programme")
    for p in txt.INTRO_1_2.split("\n\n"):
        add_body_p(doc, p)

    add_heading_2(doc, "1.3 Brief Introduction to the Organisation")
    add_body_p(doc, txt.INTRO_1_3)

    add_heading_2(doc, "1.4 Overview of Technologies Used")
    for cat, desc in txt.TECH_STACK_BULLETS:
        add_body_p(doc, desc, bold_prefix=f"{cat}: ")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 2: OBJECTIVES AND PROBLEM STATEMENT
    # -------------------------------------------------------------------------
    add_heading_1(doc, "2. INTERNSHIP OBJECTIVES AND PROBLEM STATEMENT")
    add_heading_2(doc, "2.1 Titles of the Internship Projects")
    for title in txt.OBJECTIVES_2_1:
        add_body_p(doc, f"• {title}")

    add_heading_2(doc, "2.2 Background of the Problem")
    for p in txt.OBJECTIVES_2_2.split("\n\n"):
        add_body_p(doc, p)

    add_heading_2(doc, "2.3 Problem Statement")
    for title, desc in txt.OBJECTIVES_2_3:
        add_body_p(doc, desc, bold_prefix=f"{title}: ")

    add_heading_2(doc, "2.4 Aim and Objectives")
    for obj in txt.OBJECTIVES_2_4:
        add_body_p(doc, f"• {obj}")

    add_heading_2(doc, "2.5 Expected Outcomes and Deliverables")
    add_body_p(doc, txt.OBJECTIVES_2_5)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 3: MOTIVATION, SCOPE, AND RATIONALE
    # -------------------------------------------------------------------------
    add_heading_1(doc, "3. MOTIVATION, SCOPE, AND RATIONALE")
    add_heading_2(doc, "3.1 Motivation for Selecting the Internship Domain")
    add_body_p(doc, txt.MOTIVATION_3_1)

    add_heading_2(doc, "3.2 Need for the Study")
    add_body_p(doc, txt.NEED_3_2)

    add_heading_2(doc, "3.3 Scope of the Projects")
    for p in txt.SCOPE_3_3.split("\n\n"):
        add_body_p(doc, p)

    add_heading_2(doc, "3.4 Significance of the Projects to the Organisation")
    add_body_p(doc, txt.SIGNIFICANCE_3_4)

    add_heading_2(doc, "3.5 Limitations and Constraints")
    for lim in txt.LIMITATIONS_3_5:
        add_body_p(doc, f"• {lim}")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 4: METHODOLOGICAL DETAILS
    # -------------------------------------------------------------------------
    add_heading_1(doc, "4. METHODOLOGICAL DETAILS")
    add_heading_2(doc, "4.1 Overview of the Adopted Methodology")
    add_body_p(doc, txt.METHOD_4_1)

    add_heading_2(doc, "4.2 Requirement Gathering and Analysis")
    add_body_p(doc, txt.METHOD_4_2)

    add_heading_2(doc, "4.3 System Design and Planning")
    add_body_p(doc, txt.METHOD_4_3)

    add_heading_2(doc, "4.4 Tools, Technologies, and Programming Languages Used")
    for tool, desc in txt.METHOD_4_4:
        add_body_p(doc, desc, bold_prefix=f"{tool}: ")

    add_heading_2(doc, "4.5 Development and Implementation Approach")
    add_body_p(doc, txt.METHOD_4_5)

    add_heading_2(doc, "4.6 Testing and Validation Methods")
    add_body_p(doc, txt.METHOD_4_6)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 5: WEEK-WISE INTERNSHIP SUMMARY
    # -------------------------------------------------------------------------
    add_heading_1(doc, "5. WEEK-WISE INTERNSHIP SUMMARY (16 WEEKS)")
    add_body_p(doc, "The internship ran for 16 weeks, from 15th June 2026 to 03rd October 2026, at Anvistar ITS Pvt. Ltd., Pune. This chapter gives the week-by-week record of the tasks assigned, the work I completed and what I took away from each week, based on the signed Internship Activity Diary.")

    for w_info in txt.WEEKS_DATA:
        add_heading_2(doc, w_info["week"])
        add_body_p(doc, w_info["dates"], bold_prefix="Date: ")
        add_body_p(doc, w_info["task"], bold_prefix="Task Assigned: ")
        add_body_p(doc, w_info["work"], bold_prefix="Work Done: ")
        add_body_p(doc, w_info["outcome"], bold_prefix="Learning and Outcome: ")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 6: PROJECT DETAILS
    # -------------------------------------------------------------------------
    add_heading_1(doc, "6. PROJECT DETAILS")

    # Project 1: DataGate
    add_heading_2(doc, "6.1 Project 1: DataGate, Automated Data Contract and Auto-Repair Engine")
    for p in txt.DATAGATE_OVERVIEW_TEXT.split("\n\n"):
        add_body_p(doc, p)

    add_styled_table(doc, txt.DATAGATE_MODULES_TABLE[0], txt.DATAGATE_MODULES_TABLE[1:], col_widths=[0.6, 2.0, 4.0])

    add_heading_2(doc, "6.1.2 Functional and Non-Functional Requirements")
    add_body_p(doc, txt.DATAGATE_REQ_TEXT)
    add_styled_table(doc, txt.DATAGATE_REQ_TABLE[0], txt.DATAGATE_REQ_TABLE[1:], col_widths=[0.6, 1.8, 4.2])

    add_heading_2(doc, "6.1.3 System Architecture and Design")
    add_body_p(doc, txt.DATAGATE_ARCH_TEXT)
    add_centered_image(doc, "report_assets/fig_datagate_arch.png", 5.2, "Figure 6.1: Layered System Architecture of DataGate")

    add_body_p(doc, txt.DATAGATE_PIPELINE_TEXT)
    add_centered_image(doc, "report_assets/fig_datagate_pipeline.png", 5.2, "Figure 6.2: DataGate 11-Stage Data Quality and Auto-Repair Pipeline")

    add_heading_2(doc, "Auto-Repair Rules and Traceability")
    add_body_p(doc, txt.DATAGATE_REPAIR_RULES_TEXT)
    add_styled_table(doc, txt.DATAGATE_REPAIR_TABLE[0], txt.DATAGATE_REPAIR_TABLE[1:], col_widths=[1.5, 1.5, 1.2, 2.4])

    add_heading_2(doc, "6.1.4 Database Design and Sample Record Traceability")
    for p in txt.DATAGATE_DB_DESIGN_TEXT.split("\n\n"):
        add_body_p(doc, p)
    add_styled_table(doc, txt.DATAGATE_BENCHMARK_TABLE[0], txt.DATAGATE_BENCHMARK_TABLE[1:], col_widths=[1.0, 2.2, 1.2, 2.2])

    add_heading_2(doc, "6.1.5 Screenshots and Output Demonstrations")
    add_body_p(doc, txt.DATAGATE_RESULTS_TEXT)
    add_centered_image(doc, "report_assets/fig_datagate_results.png", 5.0, "Figure 6.3: DataGate Quality Lift and Record Classification Results")
    add_styled_table(doc, txt.DATAGATE_RESULTS_TABLE[0], txt.DATAGATE_RESULTS_TABLE[1:], col_widths=[3.5, 3.1])

    add_heading_2(doc, "6.1.6 Testing and Validation")
    add_body_p(doc, txt.DATAGATE_TESTING_TEXT)
    add_styled_table(doc, txt.DATAGATE_TESTS_TABLE[0], txt.DATAGATE_TESTS_TABLE[1:], col_widths=[2.2, 0.8, 3.6])

    add_heading_2(doc, "6.1.7 Individual Contribution to the Project")
    add_body_p(doc, txt.DATAGATE_CONTRIBUTION_TEXT)

    doc.add_page_break()

    # Project 2: ElectroMart Analytics
    add_heading_2(doc, "6.2 Project 2: ElectroMart Analytics, Electronics E-Commerce BI Dashboard")
    add_body_p(doc, txt.ELECTROMART_OVERVIEW_TEXT)
    add_styled_table(doc, txt.ELECTROMART_PAGES_TABLE[0], txt.ELECTROMART_PAGES_TABLE[1:], col_widths=[1.8, 1.8, 3.0])

    add_heading_2(doc, "6.2.2 Source Datasets, Data Flow and Star Schema")
    add_body_p(doc, txt.ELECTROMART_SCHEMA_TEXT)
    add_styled_table(doc, txt.ELECTROMART_SCHEMA_TABLE[0], txt.ELECTROMART_SCHEMA_TABLE[1:], col_widths=[1.8, 1.4, 3.4])
    add_centered_image(doc, "report_assets/pbi_dataflow.png", 4.8, "Figure 6.4: Data Flow of the ElectroMart Analytics System")
    add_centered_image(doc, "report_assets/pbi_star_schema.png", 4.8, "Figure 6.5: ElectroMart Power BI Data Model (Star Schema)")

    add_heading_2(doc, "6.2.3 Key Performance Indicators and DAX Logic")
    add_body_p(doc, txt.ELECTROMART_DAX_TEXT)
    add_styled_table(doc, txt.ELECTROMART_DAX_TABLE[0], txt.ELECTROMART_DAX_TABLE[1:], col_widths=[2.2, 4.4])

    add_heading_2(doc, "6.2.4 Screenshots and Output Demonstrations")
    add_body_p(doc, txt.ELECTROMART_DEMO_TEXTS["sales"])
    add_centered_image(doc, "report_assets/pbi_sales_hd.png", 5.2, "Figure 6.6: ElectroMart Sales & Product Performance Dashboard")

    add_body_p(doc, txt.ELECTROMART_DEMO_TEXTS["customer"])
    add_centered_image(doc, "report_assets/pbi_customer_hd.png", 5.2, "Figure 6.7: ElectroMart Customer & Review Analysis Dashboard")

    add_body_p(doc, txt.ELECTROMART_DEMO_TEXTS["inventory"])
    add_centered_image(doc, "report_assets/pbi_inventory_hd.png", 5.2, "Figure 6.8: ElectroMart Inventory & Supplier Analysis Dashboard")

    add_body_p(doc, txt.ELECTROMART_DEMO_TEXTS["payment"])
    add_centered_image(doc, "report_assets/pbi_payment_hd.png", 5.2, "Figure 6.9: ElectroMart Payment & Delivery Performance Dashboard")

    add_heading_2(doc, "6.2.5 Testing and Validation")
    add_body_p(doc, txt.ELECTROMART_VALIDATION_TEXT)
    add_styled_table(doc, txt.ELECTROMART_VALIDATION_TABLE[0], txt.ELECTROMART_VALIDATION_TABLE[1:], col_widths=[2.2, 2.0, 2.0, 1.0])

    add_heading_2(doc, "6.2.6 Individual Contribution to the Project")
    add_body_p(doc, txt.ELECTROMART_CONTRIBUTION_TEXT)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 7: SKILLS AND LEARNING OUTCOMES
    # -------------------------------------------------------------------------
    add_heading_1(doc, "7. SKILLS AND LEARNING OUTCOMES")
    add_heading_2(doc, "7.1 Technical Skills Acquired")
    for cat, desc in txt.SKILLS_7_1:
        add_body_p(doc, desc, bold_prefix=f"{cat}: ")

    add_heading_2(doc, "7.2 Domain Knowledge Gained")
    add_body_p(doc, txt.SKILLS_7_2)

    add_heading_2(doc, "7.3 Development Environment")
    add_body_p(doc, txt.SKILLS_7_3)

    add_heading_2(doc, "7.4 Working Environment and Professional Experience")
    add_body_p(doc, txt.SKILLS_7_4)

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 8: RESULTS, ANALYSIS, INFERENCES AND CONCLUSION
    # -------------------------------------------------------------------------
    add_heading_1(doc, "8. RESULTS, ANALYSIS, INFERENCES AND CONCLUSION")
    add_heading_2(doc, "8.1 Results Achieved During the Internship")
    add_body_p(doc, txt.RESULTS_8_1)

    add_heading_2(doc, "8.2 Learning Outcomes and Technical Skills Acquired")
    add_body_p(doc, txt.RESULTS_8_2)

    add_heading_2(doc, "8.3 Challenges, Limitations, and Lessons Learned")
    add_body_p(doc, txt.RESULTS_8_3)

    add_heading_2(doc, "8.4 Conclusion")
    add_body_p(doc, txt.RESULTS_8_4)

    add_heading_2(doc, "8.5 Suggestions and Recommendations for Future Enhancement")
    for sug in txt.RESULTS_8_5:
        add_body_p(doc, f"• {sug}")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 9: ATTENDANCE RECORD
    # -------------------------------------------------------------------------
    add_heading_1(doc, "9. ATTENDANCE RECORD")
    add_body_p(doc, txt.ATTENDANCE_INTRO_TEXT)

    month_headers = ["Month", "Working Days", "Present (P)", "Absent (A)", "Holiday", "Weekends"]
    month_data = [
        ["June 2026 (15–30 Jun)", "12", "11", "1", "0", "4"],
        ["July 2026 (01–31 Jul)", "23", "20", "3", "0", "8"],
        ["August 2026 (01–31 Aug)", "21", "18", "3", "0", "10"],
        ["September 2026 (01–30 Sep)", "21", "18", "3", "1", "8"],
        ["October 2026 (01–03 Oct)", "2", "2", "0", "0", "1"],
        ["Total (111 Calendar Days)", "79", "69", "10", "1", "31"]
    ]
    add_styled_table(doc, month_headers, month_data, col_widths=[2.4, 0.9, 0.9, 0.9, 0.9, 0.9])

    add_centered_image(doc, "report_assets/details_p5.png", 5.2, "Figure 9.1: Signed Internship Attendance Sheet (15 June 2026 -- 03 October 2026)")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # CHAPTER 10: LIST OF REFERENCES
    # -------------------------------------------------------------------------
    add_heading_1(doc, "10. LIST OF REFERENCES")
    add_heading_2(doc, "10.1 Official Documentation and Technical Manuals")
    refs = [
        "[1] Python Software Foundation, 'Python 3 Documentation,' https://docs.python.org/3/",
        "[2] Pandas Development Team, 'Pandas Documentation,' https://pandas.pydata.org/docs/",
        "[3] PyYAML Documentation, https://pyyaml.org/wiki/PyYAMLDocumentation",
        "[4] SQLite Documentation, https://www.sqlite.org/docs.html",
        "[5] Microsoft Learn, 'Power BI & DAX Documentation,' https://learn.microsoft.com/en-us/power-bi/",
        "[6] Streamlit Documentation, https://docs.streamlit.io/",
        "[7] Altair Visualization Documentation, https://altair-viz.github.io/",
        "[8] Pytest Documentation, https://docs.pytest.org/"
    ]
    for r in refs:
        add_body_p(doc, r)

    add_heading_2(doc, "10.2 Internal Documentation")
    add_body_p(doc, "[9] Anvistar ITS Pvt. Ltd., Data Analytics Internship Training Guide and ElectroMart Dataset Specification.")
    add_body_p(doc, "[10] DataGate Project Repository Documentation (README.md and rules.yaml).")

    doc.add_page_break()

    # -------------------------------------------------------------------------
    # ANNEXURES
    # -------------------------------------------------------------------------
    add_heading_1(doc, "ANNEXURES")

    add_heading_2(doc, "Annexure I: Official Internship Completion Letter")
    add_centered_image(doc, "report_assets/completion_letter_digital.png", 5.0, "Figure A.1: Official Internship Completion Letter (Anvistar ITS Pvt. Ltd.)")

    doc.add_page_break()

    add_heading_2(doc, "Annexure II: Certificate of Outstanding Performance")
    add_centered_image(doc, "report_assets/outstanding_cert.png", 5.0, "Figure A.2: Certificate of Outstanding Internship Performance")

    doc.add_page_break()

    add_heading_2(doc, "Annexure III: Supervisor Evaluation of Intern")
    add_centered_image(doc, "report_assets/details_p6.png", 5.0, "Figure A.3: Signed Supervisor Evaluation of Intern (Overall: Excellent)")

    doc.add_page_break()

    add_heading_2(doc, "Annexure IV: Plagiarism Report")
    for p in txt.PLAGIARISM_SUMMARY_TEXT.split("\n"):
        add_body_p(doc, p)

    add_centered_image(doc, "report_assets/plagiarism_cover.jpg", 4.5)
    add_centered_image(doc, "report_assets/plagiarism_similarity.jpg", 4.5)
    add_centered_image(doc, "report_assets/plagiarism_ai.jpg", 4.5, "Figure A.4: Turnitin Plagiarism & AI Writing Overview Report")

    # Save
    doc.save("Internship_Report_Ashutosh_Jaid.docx")
    print("Successfully created fully humanized Internship_Report_Ashutosh_Jaid.docx!")

if __name__ == "__main__":
    generate_docx()
