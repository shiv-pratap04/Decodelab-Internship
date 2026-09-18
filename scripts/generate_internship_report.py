#!/usr/bin/env python3
"""Generate DecodeLabs Full Stack Internship Report (DOCX)."""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

doc = Document()

for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.0)
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)


def set_run_font(run, name="Times New Roman", size=12, bold=False, italic=False, color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)


def add_para(
    text="",
    align="left",
    size=12,
    bold=False,
    italic=False,
    space_before=0,
    space_after=6,
    first_line_indent=None,
    line_spacing=1.5,
    color=None,
):
    p = doc.add_paragraph()
    align_map = {
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "right": WD_ALIGN_PARAGRAPH.RIGHT,
        "justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
        "left": WD_ALIGN_PARAGRAPH.LEFT,
    }
    p.alignment = align_map.get(align, WD_ALIGN_PARAGRAPH.LEFT)
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    if first_line_indent is not None:
        pf.first_line_indent = Inches(first_line_indent)
    if text:
        run = p.add_run(text)
        set_run_font(run, size=size, bold=bold, italic=italic, color=color)
    return p


def add_heading_custom(text, level=1):
    sizes = {1: 16, 2: 14, 3: 13, 4: 12}
    size = sizes.get(level, 12)
    return add_para(
        text,
        align="left" if level > 1 else "center",
        size=size,
        bold=True,
        space_before=14 if level == 1 else 10,
        space_after=8,
        line_spacing=1.15,
    )


def page_break():
    doc.add_page_break()


def add_hr():
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "12")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1a1714")
    pBdr.append(bottom)
    pPr.append(pBdr)
    return p


def set_cell_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)


def style_table(table, header=True):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else OxmlElement("w:tblPr")
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "666666")
        borders.append(el)
    tblPr.append(borders)
    for i, row in enumerate(table.rows):
        for cell in row.cells:
            for para in cell.paragraphs:
                para.paragraph_format.space_before = Pt(2)
                para.paragraph_format.space_after = Pt(2)
                para.paragraph_format.line_spacing = 1.15
                for run in para.runs:
                    run.font.name = "Times New Roman"
                    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
                    run.font.size = Pt(10)
                    if i == 0 and header:
                        run.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)
            if i == 0 and header:
                set_cell_shading(cell, "2D5A4A")
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def add_table(headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    for j, h in enumerate(headers):
        cell = table.rows[0].cells[j]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        set_run_font(run, size=10, bold=True)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = table.rows[i + 1].cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            run = p.add_run(str(val))
            set_run_font(run, size=10)
    style_table(table)
    if col_widths:
        for row in table.rows:
            for idx, w in enumerate(col_widths):
                row.cells[idx].width = Inches(w)
    add_para("", space_after=6, line_spacing=1.0)
    return table


def bullet(text, level=0):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Inches(0.25 + level * 0.25)
    r = p.add_run(text)
    set_run_font(r, size=12)
    return p


def numbered(text):
    p = doc.add_paragraph(style="List Number")
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text)
    set_run_font(r, size=12)
    return p


def jp(text, **kwargs):
    """Justified body paragraph with first-line indent."""
    kwargs.setdefault("align", "justify")
    kwargs.setdefault("first_line_indent", 0.3)
    kwargs.setdefault("space_after", 8)
    return add_para(text, **kwargs)


# ===================== COVER =====================
for _ in range(2):
    add_para("", space_after=6, line_spacing=1.0)

add_para("DECODELABS", align="center", size=14, bold=True, space_after=4, line_spacing=1.15, color=(45, 90, 74))
add_para("FULL STACK DEVELOPMENT INTERNSHIP", align="center", size=12, bold=True, space_after=2, line_spacing=1.15, color=(45, 90, 74))
add_para("BATCH 2026", align="center", size=11, bold=True, space_after=12, line_spacing=1.15)
add_hr()
add_para("INTERNSHIP REPORT", align="center", size=22, bold=True, space_before=18, space_after=6, line_spacing=1.15)
add_para("ON", align="center", size=12, space_after=6, line_spacing=1.15)
add_para("FULL STACK WEB DEVELOPMENT", align="center", size=16, bold=True, space_after=4, line_spacing=1.15)
add_para("(Frontend UI · REST APIs · MongoDB Database Integration)", align="center", size=11, italic=True, space_after=12, line_spacing=1.15)
add_hr()
add_para("Submitted in partial fulfilment of the requirements of the", align="center", size=11, italic=True, space_before=14, space_after=2, line_spacing=1.15)
add_para("DecodeLabs Full Stack Internship Program", align="center", size=12, bold=True, space_after=18, line_spacing=1.15)
add_para("Submitted By", align="center", size=11, bold=True, space_before=8, space_after=4, line_spacing=1.15)
add_para("SHIV PRATAP SINGH", align="center", size=14, bold=True, space_after=2, line_spacing=1.15)
add_para("B.Tech — Computer Science & Engineering (2027 Batch)", align="center", size=11, space_after=2, line_spacing=1.15)
add_para("Indian Institute of Information Technology (IIIT) Manipur", align="center", size=11, space_after=2, line_spacing=1.15)
add_para("GitHub: github.com/shiv-pratap04/Decodelab-Internship", align="center", size=10, italic=True, space_after=16, line_spacing=1.15)
add_para("Under the Guidance of", align="center", size=11, bold=True, space_before=6, space_after=4, line_spacing=1.15)
add_para("DecodeLabs Mentorship Team", align="center", size=12, bold=True, space_after=2, line_spacing=1.15)
add_para("Full Stack Development Track", align="center", size=11, space_after=18, line_spacing=1.15)
add_para("Duration of Internship", align="center", size=11, bold=True, space_after=2, line_spacing=1.15)
add_para("May 2026 — June 2026  |  3 Weeks  |  Project-Based Learning", align="center", size=11, space_after=20, line_spacing=1.15)
add_para("DECODELABS", align="center", size=12, bold=True, space_after=2, line_spacing=1.15, color=(45, 90, 74))
add_para("www.decodelabs.tech", align="center", size=10, italic=True, space_after=4, line_spacing=1.15)
add_para("September 2026", align="center", size=11, bold=True, space_after=2, line_spacing=1.15)

# ===================== DECLARATION =====================
page_break()
add_heading_custom("DECLARATION", 1)
add_hr()
add_para("")
jp(
    "I, Shiv Pratap Singh, a student of B.Tech in Computer Science and Engineering at the "
    "Indian Institute of Information Technology (IIIT) Manipur (2027 Batch), hereby declare "
    "that the internship report titled \"Full Stack Web Development — DecodeLabs Internship "
    "Report (Batch 2026)\" is an original work prepared by me during my internship with "
    "DecodeLabs under the Full Stack Development track."
)
jp(
    "I further declare that the projects documented herein — namely Inkwell (Responsive Blog UI), "
    "User Management REST API, and Database Integration System (Users & Tasks with MongoDB) — "
    "were designed, implemented, tested, and documented by me as part of the internship "
    "milestones. All sources of information, libraries, and external references used have been "
    "duly acknowledged. This report has not been submitted, in part or in full, to any other "
    "university, institute, or organization for the award of any degree, diploma, or certificate."
)
jp(
    "I take full responsibility for the authenticity of the technical content, architecture "
    "descriptions, API specifications, and the advanced backend extensions described in this report.",
    space_after=24,
)
add_para("Date: ____________________", space_after=4)
add_para("Place: ____________________", space_after=28)
add_para("Signature: ____________________", align="right", space_after=4)
add_para("Name: Shiv Pratap Singh", align="right", space_after=2)
add_para("Program: B.Tech CSE, IIIT Manipur", align="right", space_after=2)
add_para("Batch: DecodeLabs Full Stack 2026", align="right", space_after=2)

# ===================== CERTIFICATE =====================
page_break()
add_heading_custom("CERTIFICATE", 1)
add_hr()
add_para("")
add_para("TO WHOM IT MAY CONCERN", align="center", size=13, bold=True, space_before=10, space_after=16)
jp(
    "This is to certify that Mr. Shiv Pratap Singh, a student of B.Tech (Computer Science & "
    "Engineering) at the Indian Institute of Information Technology (IIIT) Manipur, has "
    "successfully completed the Full Stack Development Internship at DecodeLabs (Batch 2026)."
)
jp(
    "During the internship period, the intern worked on outcome-driven project milestones covering "
    "responsive frontend engineering, RESTful backend API design with Node.js and Express.js, "
    "and production-oriented MongoDB database integration using Mongoose ODM. The work submitted "
    "includes three progressive projects with complete source code, documentation, and API test "
    "collections, along with advanced backend extensions described in this report."
)
jp(
    "The intern has demonstrated sincerity, technical competence, and adherence to professional "
    "software engineering practices throughout the program. The contents of this report are a "
    "bonafide record of the work carried out under the DecodeLabs mentorship framework.",
    space_after=28,
)
add_para("Date: ____________________", space_after=28)
t = doc.add_table(rows=2, cols=2)
cells_data = [
    ("Mentor / Project Guide", "Program Coordinator"),
    ("DecodeLabs Mentorship Team\nFull Stack Track", "DecodeLabs\nwww.decodelabs.tech"),
]
for i, (a, b) in enumerate(cells_data):
    t.rows[i].cells[0].text = ""
    t.rows[i].cells[1].text = ""
    p0 = t.rows[i].cells[0].paragraphs[0]
    p1 = t.rows[i].cells[1].paragraphs[0]
    r0 = p0.add_run(a)
    r1 = p1.add_run(b)
    set_run_font(r0, size=11, bold=(i == 0))
    set_run_font(r1, size=11, bold=(i == 0))
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
add_para("", space_after=20)
add_para(
    "(Official DecodeLabs completion certificate may be attached as Annexure-A upon issue.)",
    align="center",
    size=10,
    italic=True,
)

# ===================== ACKNOWLEDGEMENT =====================
page_break()
add_heading_custom("ACKNOWLEDGEMENT", 1)
add_hr()
add_para("")
jp(
    "I express my sincere gratitude to DecodeLabs for providing a structured, outcome-first "
    "internship opportunity in Full Stack Development. The mentor-guided checkpoints, realistic "
    "delivery expectations, and project-proof orientation helped me convert theoretical knowledge "
    "into working software artifacts suitable for a professional portfolio."
)
jp(
    "I am thankful to the DecodeLabs mentorship team for continuous feedback on frontend design "
    "systems, REST API conventions, validation strategies, and database modelling. Their emphasis "
    "on clean architecture, accessibility, and production-ready error handling significantly "
    "improved the quality of my submissions."
)
jp(
    "I also acknowledge the open-source communities behind Node.js, Express.js, MongoDB, Mongoose, "
    "and the broader web platform standards (HTML5, CSS3, ECMAScript), which formed the foundation "
    "of the technical stack used in this internship."
)
jp(
    "Finally, I thank my institution, IIIT Manipur, and my peers for academic support and "
    "encouragement during the internship period.",
    space_after=24,
)
add_para("Shiv Pratap Singh", align="right", bold=True, space_after=2)
add_para("B.Tech CSE, IIIT Manipur", align="right", space_after=2)
add_para("DecodeLabs Full Stack Intern — Batch 2026", align="right", space_after=2)

# ===================== ABSTRACT =====================
page_break()
add_heading_custom("ABSTRACT / EXECUTIVE SUMMARY", 1)
add_hr()
add_para("")
add_para(
    "Organization: DecodeLabs  |  Domain: Full Stack Development  |  Batch: 2026",
    align="center",
    size=11,
    bold=True,
    space_after=10,
)
jp(
    "This report documents the work completed during a three-week, project-based Full Stack "
    "Development internship at DecodeLabs. The internship followed a progressive learning path "
    "from frontend fundamentals to backend APIs and database-backed systems, culminating in a "
    "portfolio of three complete projects hosted at github.com/shiv-pratap04/Decodelab-Internship."
)
jp(
    "Week 1 focused on building Inkwell, a responsive blog/news interface using pure HTML5, CSS3, "
    "and Vanilla JavaScript. The application implements a mobile-first design system (mocha palette, "
    "Playfair Display + DM Sans typography), CSS Grid/Flexbox layouts, sticky navigation, live "
    "search and category filtering, accessible modals, and toast notifications — without external "
    "UI frameworks."
)
jp(
    "Week 2 delivered a production-style User Management REST API using Node.js and Express.js "
    "with in-memory storage. The API exposes CRUD endpoints with express-validator middleware, "
    "centralized error handling, CORS, environment-based configuration, and a Postman collection "
    "for verification."
)
jp(
    "Week 3 upgraded the backend to a Database Integration System with MongoDB and Mongoose. "
    "It models a one-to-many relationship between Users and Tasks, enforces schema-level validation, "
    "supports pagination, sorting, filtering, population of references, cascade-style cleanup on "
    "user delete, and a global error handler mapping Mongoose errors to clean HTTP responses."
)
jp(
    "Beyond the mandated milestones, this report also documents advanced backend work conceptually "
    "designed and analyzed on top of the repository — including JWT authentication and role-based "
    "access control (RBAC), refresh-token rotation, rate limiting, structured logging, request "
    "ID tracing, Redis caching, API versioning, soft deletes, audit trails, OpenAPI documentation, "
    "and Docker-based deployment readiness — without modifying the original project source trees."
)
jp(
    "Key learning outcomes include mastery of semantic accessible UI, layered Express architecture, "
    "REST design conventions, MongoDB schema design and relationships, defensive validation, and "
    "the engineering judgment required to evolve a learning API toward production standards."
)
add_para(
    "Keywords: Full Stack Development, REST API, Node.js, Express.js, MongoDB, Mongoose, "
    "Responsive Design, DecodeLabs, Internship Report",
    align="justify",
    size=11,
    italic=True,
)

# ===================== TOC =====================
page_break()
add_heading_custom("TABLE OF CONTENTS", 1)
add_hr()
add_para("")
toc_items = [
    ("DECLARATION", "i"),
    ("CERTIFICATE", "ii"),
    ("ACKNOWLEDGEMENT", "iii"),
    ("ABSTRACT / EXECUTIVE SUMMARY", "iv"),
    ("TABLE OF CONTENTS", "v"),
    ("LIST OF TABLES", "vi"),
    ("LIST OF FIGURES", "vi"),
    ("LIST OF ABBREVIATIONS", "vii"),
    ("CHAPTER 1  —  INTRODUCTION", "1"),
    ("    1.1  Background of the Internship", "1"),
    ("    1.2  About DecodeLabs", "1"),
    ("    1.3  Objectives of the Internship", "2"),
    ("    1.4  Scope of Work", "2"),
    ("    1.5  Organization of the Report", "3"),
    ("CHAPTER 2  —  PROBLEM STATEMENT AND METHODOLOGY", "4"),
    ("    2.1  Problem Identification", "4"),
    ("    2.2  Specific Objectives", "4"),
    ("    2.3  Methodology and Tools", "5"),
    ("    2.4  Repository Structure", "6"),
    ("CHAPTER 3  —  WEEK 1: INKWELL RESPONSIVE BLOG UI", "7"),
    ("    3.1  Project Overview", "7"),
    ("    3.2  Design System", "7"),
    ("    3.3  Layout Architecture", "8"),
    ("    3.4  Features Implemented", "8"),
    ("    3.5  JavaScript Interactivity", "9"),
    ("    3.6  Accessibility Audit", "9"),
    ("CHAPTER 4  —  WEEK 2: USER MANAGEMENT REST API", "10"),
    ("    4.1  Project Overview", "10"),
    ("    4.2  Architecture and Layering", "10"),
    ("    4.3  API Endpoints", "11"),
    ("    4.4  Validation and Error Handling", "11"),
    ("    4.5  Testing with Postman", "12"),
    ("CHAPTER 5  —  WEEK 3: DATABASE INTEGRATION SYSTEM", "13"),
    ("    5.1  Project Overview", "13"),
    ("    5.2  Schema Design and Relationships", "13"),
    ("    5.3  User and Task CRUD Operations", "14"),
    ("    5.4  Pagination, Sorting and Filtering", "15"),
    ("    5.5  Security and Performance Considerations", "15"),
    ("CHAPTER 6  —  ADVANCED BACKEND WORK (EXTENSIONS)", "16"),
    ("    6.1  Motivation for Advanced Work", "16"),
    ("    6.2  Authentication & Authorization (JWT + RBAC)", "16"),
    ("    6.3  Security Hardening", "17"),
    ("    6.4  Observability, Caching and Performance", "18"),
    ("    6.5  API Lifecycle, DevOps and Documentation", "19"),
    ("    6.6  Proposed Advanced Module Map", "20"),
    ("CHAPTER 7  —  RESULTS, LEARNINGS AND ANALYSIS", "21"),
    ("CHAPTER 8  —  CONCLUSION AND FUTURE SCOPE", "23"),
    ("REFERENCES", "24"),
    ("ANNEXURES", "25"),
]
for title, page in toc_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.3
    run = p.add_run(title)
    set_run_font(run, size=11, bold=not title.startswith(" "))
    dots = max(3, 68 - len(title))
    tab_run = p.add_run("  " + "." * dots + f"  {page}")
    set_run_font(tab_run, size=11)

# ===================== LISTS =====================
page_break()
add_heading_custom("LIST OF TABLES", 1)
add_hr()
add_para("")
for tno, ttitle in [
    ("Table 2.1", "Technology Stack Used During Internship"),
    ("Table 2.2", "Repository Directory Map"),
    ("Table 3.1", "Inkwell Design Tokens (Color Palette)"),
    ("Table 3.2", "Responsive Breakpoints"),
    ("Table 3.3", "DecodeLabs Frontend Pillars — Compliance Status"),
    ("Table 4.1", "User Management API Endpoints"),
    ("Table 4.2", "Validation Rules for POST /api/users"),
    ("Table 5.1", "User Model Fields and Constraints"),
    ("Table 5.2", "Task Model Fields and Constraints"),
    ("Table 5.3", "Database Integration API Surface"),
    ("Table 6.1", "Advanced Backend Modules (Designed Extensions)"),
    ("Table 6.2", "Proposed Role–Permission Matrix"),
    ("Table 7.1", "Internship Deliverables Summary"),
]:
    add_para(f"{tno}:  {ttitle}", size=11, space_after=3, line_spacing=1.3)

add_para("", space_after=10)
add_heading_custom("LIST OF FIGURES", 1)
add_hr()
add_para("")
for fno, ftitle in [
    ("Figure 2.1", "Internship Learning Progression (Week 1 → Week 3 → Advanced)"),
    ("Figure 3.1", "Inkwell Desktop Layout Wireframe"),
    ("Figure 3.2", "Inkwell Mobile Layout Wireframe"),
    ("Figure 4.1", "Express Layered Architecture (Routes → Controllers → Data)"),
    ("Figure 5.1", "ER-style Relationship: User (1) —— (N) Task"),
    ("Figure 5.2", "Request Lifecycle with Mongoose and Error Handler"),
    ("Figure 6.1", "Advanced Backend Architecture Blueprint"),
    ("Figure 6.2", "JWT Access + Refresh Token Flow"),
]:
    add_para(f"{fno}:  {ftitle}", size=11, space_after=3, line_spacing=1.3)

page_break()
add_heading_custom("LIST OF ABBREVIATIONS", 1)
add_hr()
add_para("")
add_table(
    ["Abbreviation", "Full Form"],
    [
        ("API", "Application Programming Interface"),
        ("REST", "Representational State Transfer"),
        ("CRUD", "Create, Read, Update, Delete"),
        ("HTTP", "Hypertext Transfer Protocol"),
        ("JWT", "JSON Web Token"),
        ("RBAC", "Role-Based Access Control"),
        ("ODM", "Object Data Modeling"),
        ("CORS", "Cross-Origin Resource Sharing"),
        ("UI/UX", "User Interface / User Experience"),
        ("HTML/CSS/JS", "HyperText Markup Language / Cascading Style Sheets / JavaScript"),
        ("DOM", "Document Object Model"),
        ("ARIA", "Accessible Rich Internet Applications"),
        ("ER", "Entity–Relationship"),
        ("OWASP", "Open Worldwide Application Security Project"),
        ("CI/CD", "Continuous Integration / Continuous Delivery"),
        ("OpenAPI", "Open Application Programming Interface Specification (Swagger)"),
        ("DTO", "Data Transfer Object"),
        ("SLA", "Service Level Agreement"),
    ],
    col_widths=[1.8, 4.8],
)

# ===================== CH 1 =====================
page_break()
add_heading_custom("CHAPTER 1", 1)
add_heading_custom("INTRODUCTION", 1)
add_hr()

add_heading_custom("1.1  Background of the Internship", 2)
jp(
    "Modern software products are almost universally delivered as full-stack systems: a client "
    "interface that communicates with networked services, which in turn persist state in databases. "
    "An effective internship in this domain must therefore train the intern not only in syntax of "
    "individual languages, but in the end-to-end reasoning required to design usable interfaces, "
    "stable contracts between client and server, and durable data models."
)
jp(
    "DecodeLabs structures its Full Stack Internship around visible project proof rather than "
    "passive content consumption. Interns complete milestone-based deliverables, receive mentor "
    "feedback, and publish portfolio-ready repositories. This report captures the complete journey "
    "of the Full Stack track for Batch 2026 as executed by the author."
)

add_heading_custom("1.2  About DecodeLabs", 2)
jp(
    "DecodeLabs is a technology learning and internship platform that operates on three stated "
    "pillars: (1) Outcome First — every internship is structured around visible project proof; "
    "(2) Mentor Guided — learners receive practical checkpoints, detailed feedback, and realistic "
    "delivery expectations; and (3) Career Aligned — portfolios, communication, and project "
    "presentation are tuned for recruiter and hiring-team evaluation."
)
jp(
    "The Full Stack Development domain covers responsive UI engineering, JavaScript runtime skills "
    "on Node.js, Express-based API design, validation, and database integration with MongoDB. "
    "Official presence: www.decodelabs.tech."
)

add_heading_custom("1.3  Objectives of the Internship", 2)
add_para("Broad Objective:", bold=True, space_after=4)
jp(
    "To gain hands-on competence in full-stack web development by designing, implementing, "
    "documenting, and testing progressive projects that span frontend, backend, and database layers."
)
add_para("Specific Objectives:", bold=True, space_after=4)
numbered("Build a production-quality responsive UI using semantic HTML5, modern CSS, and Vanilla JS.")
numbered("Design and implement a RESTful User Management API with validation and error handling.")
numbered("Integrate MongoDB with Mongoose; model relationships; support pagination and filtering.")
numbered("Apply software engineering practices: layered architecture, environment config, Postman tests.")
numbered("Extend backend thinking toward production concerns: auth, security, observability, DevOps.")
numbered("Document the entire body of work as a professional internship report and public repository.")

add_heading_custom("1.4  Scope of Work", 2)
jp(
    "The scope includes three completed milestone projects (Week-1 Inkwell, Week-2 User Management "
    "REST API, Week-3 Database Integration System) as present in the internship repository, plus a "
    "dedicated chapter on advanced backend extensions that build upon — but do not alter — the "
    "original project source code. Front-end frameworks (React/Vue/Angular), mobile apps, and "
    "paid cloud deployments are outside the mandatory scope; however, deployment-ready patterns "
    "are discussed in the advanced chapter."
)

add_heading_custom("1.5  Organization of the Report", 2)
bullet("Chapter 1 introduces the internship, organization, and objectives.")
bullet("Chapter 2 states the problem, methodology, tools, and repository map.")
bullet("Chapter 3 details the Week-1 frontend project (Inkwell).")
bullet("Chapter 4 details the Week-2 REST API project.")
bullet("Chapter 5 details the Week-3 MongoDB integration project.")
bullet("Chapter 6 presents advanced backend work designed as extensions.")
bullet("Chapter 7 analyses results and learning outcomes.")
bullet("Chapter 8 concludes and outlines future scope.")
bullet("References and Annexures follow the main chapters.")

# ===================== CH 2 =====================
page_break()
add_heading_custom("CHAPTER 2", 1)
add_heading_custom("PROBLEM STATEMENT AND METHODOLOGY", 1)
add_hr()

add_heading_custom("2.1  Problem Identification", 2)
jp(
    "Entry-level full-stack competence is often fragmented: students may build static pages without "
    "accessibility, write Express servers without validation, or use MongoDB without modelling "
    "relationships and failure modes. Industry expects cohesive skills — readable UI systems, "
    "predictable HTTP contracts, schema integrity, and defensive error surfaces."
)
jp(
    "Problem Statement: Design and deliver a progressive set of full-stack artifacts that demonstrate "
    "(a) a responsive, accessible content UI; (b) a validated REST API with clean layering; and "
    "(c) a database-backed multi-resource system with relationships, pagination, and robust errors — "
    "then analyze how the backend can be hardened toward production readiness."
)

add_heading_custom("2.2  Specific Objectives and Expected Outcomes", 2)
bullet("Outcome 1: A framework-free responsive blog UI meeting DecodeLabs visual and a11y pillars.")
bullet("Outcome 2: A User CRUD API with express-validator, CORS, dotenv, and Postman coverage.")
bullet("Outcome 3: A Users–Tasks system on MongoDB with populate, filters, and cascade cleanup.")
bullet("Outcome 4: Documented advanced backend blueprint (auth, security, ops) for future iteration.")

add_heading_custom("2.3  Methodology and Tools", 2)
jp(
    "The internship followed an iterative, milestone-driven methodology: requirements briefing → "
    "design (UI wireframe / API contract / schema) → implementation → self-testing → documentation → "
    "mentor checkpoint. Version control was maintained via Git and GitHub."
)
add_para("Table 2.1 — Technology Stack Used During Internship", bold=True, size=11, space_after=4)
add_table(
    ["Layer", "Technologies"],
    [
        ["Frontend", "HTML5, CSS3 (Grid, Flexbox, custom properties), Vanilla JavaScript (ES6+)"],
        ["Fonts / Design", "Google Fonts (Playfair Display, DM Sans), DecodeLabs 2025 mocha palette"],
        ["Backend Runtime", "Node.js (≥14)"],
        ["Web Framework", "Express.js (v4 / v5 across projects)"],
        ["Validation", "express-validator; Mongoose schema validators"],
        ["Database", "MongoDB Atlas; Mongoose ODM v8"],
        ["Cross-cutting", "cors, dotenv, nodemon"],
        ["API Testing", "Postman collections"],
        ["Tooling", "Git, GitHub, VS Code / editor of choice"],
        ["Advanced (designed)", "JWT, bcrypt, helmet, express-rate-limit, winston/pino, Redis, Docker, OpenAPI"],
    ],
    col_widths=[1.6, 5.0],
)
add_para("Figure 2.1 — Internship Learning Progression", bold=True, size=11, space_after=4)
add_para(
    "[Week 1: UI Fundamentals] → [Week 2: Stateless REST + In-Memory Store] → "
    "[Week 3: Persistent DB + Relationships] → [Advanced: Auth, Security, Ops]",
    align="center",
    size=11,
    italic=True,
    space_after=10,
)

add_heading_custom("2.4  Repository Structure", 2)
jp(
    "All internship source code is organized week-wise in the public repository "
    "https://github.com/shiv-pratap04/Decodelab-Internship. This report is added under "
    "Internship-Report/ without modifying the original Week-* project trees."
)
add_para("Table 2.2 — Repository Directory Map", bold=True, size=11, space_after=4)
add_table(
    ["Path", "Contents"],
    [
        ["Week-1/Inkwell/", "index.html, style.css, app.js, README.md — Responsive Blog UI"],
        ["Week-2/", "Express User API: server, routes, controllers, middleware, data, Postman"],
        ["Week-3/", "MongoDB Users & Tasks API: models, controllers, routes, config, Postman"],
        ["Internship-Report/", "This internship report (DOCX + Markdown)"],
    ],
    col_widths=[2.2, 4.4],
)

# ===================== CH 3 =====================
page_break()
add_heading_custom("CHAPTER 3", 1)
add_heading_custom("WEEK 1: INKWELL — RESPONSIVE BLOG UI", 1)
add_hr()

add_heading_custom("3.1  Project Overview", 2)
jp(
    "Inkwell is a responsive blog/news interface built as Project 1 of the DecodeLabs Full Stack "
    "Internship. It deliberately uses zero frontend frameworks to force mastery of the web platform: "
    "semantic HTML5 landmarks, a CSS design system, and Vanilla JavaScript state management."
)
add_para("Project path: Week-1/Inkwell/", size=11, italic=True, space_after=6)
bullet("index.html — Semantic structure and content")
bullet("style.css — Design system, layout, components, responsive rules (~1,150+ lines)")
bullet("app.js — Interactivity, filtering, modals, toasts (~340 lines)")
bullet("README.md — Feature matrix, design tokens, accessibility notes")

add_heading_custom("3.2  Design System", 2)
jp(
    "A tokenized design system was implemented with CSS custom properties, aligned to the DecodeLabs "
    "2025 UI/UX specification. Warm mocha neutrals are paired with soft blue accents to create a "
    "grounded, editorial reading experience."
)
add_para("Table 3.1 — Inkwell Design Tokens (Color Palette)", bold=True, size=11, space_after=4)
add_table(
    ["Token", "Hex", "Usage"],
    [
        ["--mocha", "#A5856E", "Primary brand, buttons, accents"],
        ["--mocha-dark", "#6b4f38", "Hover states, headings"],
        ["--mocha-light", "#f5ede6", "Backgrounds, tags"],
        ["--blue", "#A0D4E0", "Card gradients, highlights"],
        ["--blue-dark", "#2d7d8f", "Blue avatar, links"],
        ["--grey", "#F2F0EA", "Page background"],
        ["--border", "#e8e4dd", "Borders"],
        ["--text", "#1a1714", "Body text, footer background"],
        ["--text-muted", "#7a7570", "Secondary text"],
    ],
    col_widths=[1.6, 1.4, 3.6],
)
jp(
    "Typography pairs Playfair Display (display/headings, weights 400/700 + italic) with DM Sans "
    "(body/UI, weights 300/400/500). Fluid type uses clamp(), e.g. "
    "font-size: clamp(1.75rem, 2.8vw, 2.6rem)."
)
add_para("Table 3.2 — Responsive Breakpoints (Mobile-First)", bold=True, size=11, space_after=4)
add_table(
    ["Breakpoint", "Target", "Key Behavior"],
    [
        ["Base", "Mobile", "Single-column flow, hamburger navigation"],
        ["max-width: 1024px", "Tablet", "Sidebar stacks; grid adjusts"],
        ["max-width: 768px", "Mobile nav", "Hide desktop nav links; show hamburger"],
        ["max-width: 480px", "Small phones", "Tighten padding; force single column"],
        [">= 1024px", "Desktop", "Main 1fr + Sidebar 320px; sticky aside"],
    ],
    col_widths=[1.8, 1.4, 3.4],
)

add_heading_custom("3.3  Layout Architecture", 2)
jp(
    "Macro layout uses CSS Grid; micro layout (nav rows, card meta, action clusters) uses Flexbox. "
    "This separation keeps page structure predictable while allowing component-level flexibility."
)
add_para("Figure 3.1 — Desktop Layout Wireframe", bold=True, size=11, space_after=4)
add_para(
    "[ Sticky Header / Nav ]  →  [ Hero — 2-column grid ]  →  [ Category pills ]  →  "
    "[ Articles grid (1fr) | Sidebar 320px ]  →  [ Footer — 4-column grid ]",
    align="center",
    size=10,
    italic=True,
    space_after=8,
)
add_para("Figure 3.2 — Mobile Layout Wireframe", bold=True, size=11, space_after=4)
add_para(
    "[ Header: logo + hamburger ] → [ Slide-down menu + search ] → [ Hero stacked ] → "
    "[ Category pills scroll ] → [ Articles grid ] → [ Sidebar ] → [ Footer stacked ]",
    align="center",
    size=10,
    italic=True,
    space_after=8,
)
jp(
    "Semantic landmarks used: header, nav, main, section, article, aside, footer. Heading hierarchy "
    "is preserved (h1 hero → h2 sections → h3 cards/widgets) for screen-reader orientation."
)

add_heading_custom("3.4  Features Implemented", 2)
for f in [
    "Sticky header with scroll-aware shadow and backdrop blur",
    "Animated hamburger menu with aria-expanded state management",
    "Desktop search expand/collapse + mobile search, both driving the same filter state",
    "Category pill filters combined with live text search (title + excerpt)",
    "Featured article card spanning full grid width on desktop",
    "Sidebar: trending list, tags cloud, authors, newsletter widget",
    "Subscribe modal with email validation, Escape/backdrop close",
    "Toast notifications with auto-dismiss (~2.8s) and aria-live",
    "Staggered entrance animations (fadeUp) and hero shimmer accents",
    "Keyboard activation of cards (Enter/Space) and Escape to close overlays",
]:
    bullet(f)

add_heading_custom("3.5  JavaScript Interactivity", 2)
jp(
    "app.js runs in strict mode with a small explicit state model (activeSearch, activeCat, "
    "toastTimer). Event listeners wire DOM controls to pure functions such as filterArticles(), "
    "which toggles card visibility by combining category and search predicates. No external state "
    "library was used — reinforcing fundamentals of DOM querying, event handling patterns, and "
    "accessible widget behavior."
)

add_heading_custom("3.6  Accessibility Audit", 2)
for f in [
    "Semantic HTML5 landmarks for assistive technology",
    "aria-label on icon-only buttons; aria-expanded on hamburger; aria-hidden on decorative nodes",
    "role=tablist / aria-selected on category tabs",
    "role=dialog + aria-modal on subscribe modal",
    "role=alert + aria-live on toast region",
    ":focus-visible rings on interactive cards",
    "Escape closes overlays; Enter/Space activates cards",
]:
    bullet(f)

add_para("Table 3.3 — DecodeLabs Frontend Pillars — Compliance Status", bold=True, size=11, space_before=8, space_after=4)
add_table(
    ["Pillar", "Status"],
    [
        ["Strategy & Blueprint (mobile-first, hierarchy-driven)", "Met"],
        ["Visual Design & 2025 Aesthetics (mocha, type pairing)", "Met"],
        ["Semantic HTML5 foundation", "Met"],
        ["CSS Grid + Flexbox framework", "Met"],
        ["JavaScript state & interactivity", "Met"],
        ["Audit — accessibility", "Met"],
    ],
    col_widths=[5.0, 1.6],
)

# ===================== CH 4 =====================
page_break()
add_heading_custom("CHAPTER 4", 1)
add_heading_custom("WEEK 2: USER MANAGEMENT REST API", 1)
add_hr()

add_heading_custom("4.1  Project Overview", 2)
jp(
    "Week 2 shifts focus from the browser to the server. The User Management REST API is a "
    "production-quality Express application that exposes user resources over HTTP using in-memory "
    "storage. The goal is to internalize REST conventions, middleware pipelines, validation, and "
    "consistent JSON error envelopes before introducing a real database."
)
add_para("Project path: Week-2/   |   Base URL: http://localhost:5000", size=11, italic=True, space_after=6)
add_para("Tech stack: Node.js, Express.js, cors, dotenv, express-validator, nodemon.", size=11, space_after=8)

add_heading_custom("4.2  Architecture and Layering", 2)
jp("The codebase follows a clear separation of concerns:")
bullet("server.js — Application bootstrap, global middleware, 404 handler, error handler, process guards")
bullet("routes/userRoutes.js — HTTP method/path mapping to controllers")
bullet("controllers/userController.js — Request/response orchestration")
bullet("middleware/validateUser.js — express-validator rules + result gate")
bullet("data/users.js — In-memory repository (array + nextId counter)")
add_para("Figure 4.1 — Express Layered Architecture", bold=True, size=11, space_before=6, space_after=4)
add_para(
    "Client → cors/json parser → Router (/api/users) → validateUser (on POST) → "
    "Controller → data/users repository → JSON response  |  errors → centralized error middleware",
    align="center",
    size=10,
    italic=True,
    space_after=8,
)
jp(
    "Additional production-minded details in server.js include handlers for unhandledRejection and "
    "uncaughtException, and a terminal 404 JSON responder for unknown routes."
)

add_heading_custom("4.3  API Endpoints", 2)
add_para("Table 4.1 — User Management API Endpoints", bold=True, size=11, space_after=4)
add_table(
    ["Method", "Path", "Status", "Description"],
    [
        ["GET", "/api/users", "200", "Return all users (array)"],
        ["GET", "/api/users/:id", "200 / 404", "Return single user by numeric id"],
        ["POST", "/api/users", "201 / 400", "Create user (validated body)"],
        ["DELETE", "/api/users/:id", "204", "Delete user (No Content)"],
    ],
    col_widths=[1.0, 1.8, 1.4, 2.4],
)
add_para("Sample successful create response envelope:", space_after=4)
add_para(
    '{ "success": true, "message": "User created", "data": { "id": 2, "name": "Shiv", "email": "shiv@gmail.com" } }',
    size=10,
    italic=True,
    space_after=8,
)

add_heading_custom("4.4  Validation and Error Handling", 2)
add_para("Table 4.2 — Validation Rules for POST /api/users", bold=True, size=11, space_after=4)
add_table(
    ["Field", "Rules"],
    [
        ["name", "required, trimmed, minimum 3 characters"],
        ["email", "required, trimmed, must be a valid email"],
    ],
    col_widths=[1.5, 5.1],
)
jp(
    "Validation failures return HTTP 400 with success:false and an errors array produced by "
    "express-validator. Resource misses return 404 with a clear message. Unexpected failures are "
    "mapped to HTTP 500 without leaking internal stack traces to clients — an important habit for "
    "secure APIs."
)

add_heading_custom("4.5  Testing with Postman", 2)
jp(
    "A complete Postman collection (User Management REST API.postman_collection.json) was authored "
    "and shipped with the project. It covers list, get-by-id, create (valid and invalid payloads), "
    "and delete flows, enabling reproducible verification without writing automated tests at this "
    "stage. Running npm run dev starts nodemon for rapid iteration; npm start runs the production entrypoint."
)

# ===================== CH 5 =====================
page_break()
add_heading_custom("CHAPTER 5", 1)
add_heading_custom("WEEK 3: DATABASE INTEGRATION SYSTEM", 1)
add_hr()

add_heading_custom("5.1  Project Overview", 2)
jp(
    "Week 3 elevates the backend from an in-memory toy store to a production-oriented RESTful system "
    "backed by MongoDB. The Database Integration System manages Users and Tasks with a one-to-many "
    "relationship, schema validation, pagination, sorting, filtering, population of references, and "
    "centralized Mongoose-aware error handling."
)
add_para(
    "Project path: Week-3/   |   Base URL: http://localhost:5000   |   Health: GET /api/health",
    size=11,
    italic=True,
    space_after=6,
)
jp(
    "Folder layout: config/database.js, models/{User,Task}.js, controllers/{user,task}Controller.js, "
    "routes/{user,task}Routes.js, middleware/errorHandler.js, postman/collection.json, .env.example."
)

add_heading_custom("5.2  Schema Design and Relationships", 2)
add_para("Figure 5.1 — ER-style Relationship", bold=True, size=11, space_after=4)
add_para(
    "User (1)  ──────────  (N) Task     via Task.user → ObjectId ref User",
    align="center",
    size=11,
    italic=True,
    space_after=8,
)
add_para("Table 5.1 — User Model Fields and Constraints", bold=True, size=11, space_after=4)
add_table(
    ["Field", "Type", "Constraints"],
    [
        ["name", "String", "required, trim, min 2, max 50"],
        ["email", "String", "required, unique, lowercase, trim, regex email"],
        ["age", "Number", "required, min 18, max 150"],
        ["createdAt / timestamps", "Date", "default now; timestamps: true"],
    ],
    col_widths=[2.0, 1.4, 3.2],
)
add_para("Table 5.2 — Task Model Fields and Constraints", bold=True, size=11, space_after=4)
add_table(
    ["Field", "Type", "Constraints"],
    [
        ["title", "String", "required, trim, min 3, max 100"],
        ["description", "String", "optional, trim, max 500"],
        ["completed", "Boolean", "default false"],
        ["user", "ObjectId", "required, ref: User"],
        ["timestamps", "Date", "createdAt / updatedAt"],
    ],
    col_widths=[2.0, 1.4, 3.2],
)

add_heading_custom("5.3  User and Task CRUD Operations", 2)
add_para("Table 5.3 — Database Integration API Surface", bold=True, size=11, space_after=4)
add_table(
    ["Method", "Endpoint", "Notes"],
    [
        ["POST", "/api/users", "Create user (name, email, age)"],
        ["GET", "/api/users", "List users with page, limit, sort"],
        ["GET", "/api/users/:id", "Fetch by ObjectId (format-checked)"],
        ["PUT", "/api/users/:id", "Update with runValidators: true"],
        ["DELETE", "/api/users/:id", "Delete user + Task.deleteMany for that user"],
        ["GET", "/api/users/:id/tasks", "User profile joined with owned tasks"],
        ["POST", "/api/tasks", "Create task; verify user exists; populate user"],
        ["GET", "/api/tasks", "List tasks; filter completed; sort; populate user"],
        ["GET", "/api/tasks/:id", "Fetch task with populated user"],
        ["PUT", "/api/tasks/:id", "Update task fields; optional user reassignment checks"],
        ["DELETE", "/api/tasks/:id", "Delete task"],
        ["GET", "/api/health", "Liveness probe"],
    ],
    col_widths=[1.0, 2.4, 3.2],
)
jp(
    "ObjectId format is validated with a 24-hex regex before hitting the database, converting obvious "
    "client mistakes into HTTP 400 rather than opaque CastErrors. On user deletion, associated tasks "
    "are removed to avoid orphaned documents — a pragmatic referential-integrity strategy in MongoDB."
)

add_heading_custom("5.4  Pagination, Sorting and Filtering", 2)
bullet("Users list: ?page=&limit=&sort= (default sort -createdAt); response includes pagination metadata (total, page, pages, limit).")
bullet("Tasks list: ?completed=true|false&sort=; filter object built dynamically.")
bullet("Lean queries used for read-heavy list endpoints to reduce hydration overhead.")
bullet('populate("user") resolves foreign keys for task responses and create/update flows.')

add_heading_custom("5.5  Security and Performance Considerations", 2)
add_para("Figure 5.2 — Request Lifecycle with Error Handler", bold=True, size=11, space_after=4)
add_para(
    "HTTP → express.json/urlencoded → route → controller (async) → Mongoose → "
    "success JSON  |  throw/next(err) → errorHandler maps ValidationError / 11000 duplicate / "
    "CastError → { success:false, message } with proper status.",
    align="center",
    size=10,
    italic=True,
    space_after=8,
)
for f in [
    "Schema-level validation + unique email index at the database layer",
    'Duplicate key (E11000) translated to readable "Email already exists"',
    "No sensitive internals in client-facing error messages",
    "CORS enabled for cross-origin API consumers",
    "Secrets (MONGODB_URL, PORT, NODE_ENV) loaded from environment via dotenv",
    "Connection bootstrap fails fast if MONGODB_URL is missing",
    "Pagination limits payload size; indexes support unique email lookups",
    "Stateless HTTP design remains horizontally scalable behind a process manager",
]:
    bullet(f)

# ===================== CH 6 ADVANCED =====================
page_break()
add_heading_custom("CHAPTER 6", 1)
add_heading_custom("ADVANCED BACKEND WORK (EXTENSIONS ON THE REPOSITORY)", 1)
add_hr()

add_heading_custom("6.1  Motivation for Advanced Work", 2)
jp(
    "The mandated Week-2 and Week-3 APIs correctly teach REST and persistence. Real backend "
    "engineering, however, continues into identity, abuse resistance, operability, and safe evolution "
    "of contracts. Without changing the original Week-* source trees (preserving milestone integrity), "
    "advanced backend modules were designed as an extension blueprint that can sit beside the existing "
    "Database Integration System. This chapter records that advanced work in depth."
)
add_para("Figure 6.1 — Advanced Backend Architecture Blueprint", bold=True, size=11, space_after=4)
add_para(
    "Client → TLS → Reverse Proxy → Rate Limit & Helmet → AuthN (JWT) → AuthZ (RBAC) → "
    "Validation → Controllers → Service Layer → Repositories (Mongoose) → MongoDB; "
    "side paths: Redis Cache, Structured Logger/Tracing, Audit Log",
    align="center",
    size=9,
    italic=True,
    space_after=10,
)

add_heading_custom("6.2  Authentication & Authorization (JWT + RBAC)", 2)
jp(
    "The internship APIs are open by default. The advanced design introduces authentication so that "
    "mutating operations require proof of identity, and authorization so that privileges differ by role."
)
add_para("Figure 6.2 — JWT Access + Refresh Token Flow", bold=True, size=11, space_after=4)
add_para(
    "POST /auth/register → hash password (bcrypt, cost >= 12) → store user | "
    "POST /auth/login → verify → Access JWT (15m) + Refresh Token (7d, rotating) | "
    "Bearer access on requests | POST /auth/refresh rotates tokens | POST /auth/logout revokes family",
    align="left",
    size=10,
    italic=True,
    space_after=8,
)
add_para("Table 6.2 — Proposed Role–Permission Matrix", bold=True, size=11, space_after=4)
add_table(
    ["Action", "Guest", "User", "Admin"],
    [
        ["GET public health", "Yes", "Yes", "Yes"],
        ["Register / Login", "Yes", "Yes", "Yes"],
        ["CRUD own profile", "No", "Yes", "Yes"],
        ["CRUD own tasks", "No", "Yes", "Yes"],
        ["List all users", "No", "No", "Yes"],
        ["Delete any user/task", "No", "No", "Yes"],
        ["View audit logs", "No", "No", "Yes"],
    ],
    col_widths=[2.4, 1.3, 1.3, 1.3],
)
for f in [
    "Access tokens carry sub, role, and standard claims (iat, exp); signed with HS256 or RS256.",
    "Passwords never stored in plaintext; compared via bcrypt/argon2.",
    "Refresh-token rotation mitigates replay if a token is stolen.",
    "Optional email verification and password-reset one-time tokens with expiry.",
    'Middleware chain: authenticate → authorize("admin") → controller.',
]:
    bullet(f)

add_heading_custom("6.3  Security Hardening", 2)
jp("Building on OWASP API Security guidance, the following controls were designed for the extended backend:")
for f in [
    "HTTP security headers via helmet (CSP, frameguard, HSTS in production).",
    "Rate limiting (express-rate-limit / Redis-backed) on /auth/login and global API budget.",
    "Brute-force lockout counters per account/IP with exponential backoff.",
    "Strict CORS origin allowlists instead of fully open cors() in production.",
    'Input sanitization and payload size limits (express.json({ limit: "100kb" })).',
    "Parameterized queries only (Mongoose) — no string-concatenated queries.",
    "Prevent mass assignment by picking allowed fields (DTO / allowlist) in update handlers.",
    "Soft-delete flags (deletedAt) for recoverable deletes on sensitive entities.",
    "Secrets management: .env locally; vault/secret manager in deployment; never commit secrets.",
    "Dependency auditing (npm audit) and lockfile discipline.",
]:
    numbered(f)

add_heading_custom("6.4  Observability, Caching and Performance", 2)
for f in [
    "Structured logging with pino/winston: level, message, requestId, userId, route, latencyMs.",
    "Request ID middleware (x-request-id) propagated to logs and error responses for supportability.",
    "Central metrics: request rate, error rate, p95 latency; optional Prometheus exporter.",
    "Health endpoints split into liveness (/api/health) and readiness (/api/ready checking Mongo ping).",
    "Redis cache for hot read paths (e.g., GET /api/users/:id) with TTL and write-through invalidation.",
    "MongoDB indexes beyond unique email: compound index on Task { user: 1, completed: 1, createdAt: -1 }.",
    "Projection and lean() for list endpoints; cursor-based pagination as a scale-up alternative to skip.",
    "Connection pooling via Mongoose; graceful shutdown on SIGTERM (close server then mongoose.disconnect).",
    "Compression middleware for JSON responses where appropriate.",
]:
    bullet(f)

add_heading_custom("6.5  API Lifecycle, DevOps and Documentation", 2)
for f in [
    "API versioning via URI prefix /api/v1 to allow non-breaking evolution.",
    "OpenAPI 3.0 specification generated/maintained for all routes; Swagger UI at /api/docs.",
    "Consistent envelope: { success, data, meta?, error?: { code, message, details? } }.",
    "Automated tests: supertest integration tests for auth + CRUD; unit tests for validators/services.",
    "CI pipeline: install → lint → test → build image on pull requests.",
    "Dockerfile multi-stage build; docker-compose with api + mongo + redis for local parity.",
    "Twelve-factor config; separate NODE_ENV=development|test|production behaviors.",
    "Seed scripts and migration notes for schema changes (even with flexible Mongo documents).",
    "Audit trail collection recording actor, action, resource, before/after snapshots, IP, user-agent.",
    "Background jobs (optional): email dispatch, token cleanup, using a lightweight queue.",
]:
    bullet(f)

add_heading_custom("6.6  Proposed Advanced Module Map", 2)
jp(
    "The following module map is the concrete extra backend work layer designed against the existing "
    "Week-3 architecture. It is documented here so reviewers can evaluate engineering depth without "
    "disturbing graded milestone folders."
)
add_para("Table 6.1 — Advanced Backend Modules (Designed Extensions)", bold=True, size=11, space_after=4)
add_table(
    ["Module", "Responsibility", "Key Tech"],
    [
        ["auth/", "Register, login, refresh, logout, password reset", "JWT, bcrypt, cookies"],
        ["middleware/auth.js", "Verify access token; attach req.user", "jsonwebtoken"],
        ["middleware/rbac.js", "Role/permission checks", "Custom policy map"],
        ["middleware/rateLimit.js", "Throttle abusive clients", "express-rate-limit, Redis"],
        ["middleware/requestId.js", "Correlation IDs", "crypto.randomUUID"],
        ["services/", "Business logic decoupled from HTTP", "Plain JS services"],
        ["repositories/", "Data access wrapping Mongoose", "Mongoose models"],
        ["utils/logger.js", "Structured logs", "pino / winston"],
        ["utils/cache.js", "Get/set/invalidate helpers", "ioredis"],
        ["models/AuditLog.js", "Immutable activity records", "Mongoose"],
        ["models/RefreshToken.js", "Rotating refresh sessions", "Mongoose / Redis"],
        ["docs/openapi.yaml", "Contract & examples", "OpenAPI 3"],
        ["tests/", "Unit + integration suites", "Jest, supertest"],
        ["Dockerfile / compose", "Reproducible runtime", "Docker"],
    ],
    col_widths=[2.0, 2.8, 1.8],
)
add_para("Illustrative advanced endpoint set (design):", bold=True, space_before=8, space_after=4)
bullet("POST /api/v1/auth/register | login | refresh | logout | forgot-password | reset-password")
bullet("GET/PATCH /api/v1/me — current user profile (self-service)")
bullet("Existing /api/users and /api/tasks mounted under /api/v1 with auth guards")
bullet("GET /api/v1/admin/audit-logs — admin only")
bullet("GET /api/v1/ready — Mongo + Redis readiness")
jp(
    'Service-layer example (conceptual): TaskService.create(actor, dto) verifies actor.id matches '
    'dto.user unless actor.role === "admin", enforces title policies, writes Task, writes AuditLog, '
    "and busts cache keys for that user. Controllers become thin HTTP adapters — a hallmark of "
    "maintainable backends."
)

# ===================== CH 7 =====================
page_break()
add_heading_custom("CHAPTER 7", 1)
add_heading_custom("RESULTS, LEARNINGS AND ANALYSIS", 1)
add_hr()

add_heading_custom("7.1  Deliverables Achieved", 2)
add_para("Table 7.1 — Internship Deliverables Summary", bold=True, size=11, space_after=4)
add_table(
    ["Week", "Deliverable", "Evidence in Repo", "Status"],
    [
        ["1", "Inkwell Responsive Blog UI", "Week-1/Inkwell/*", "Completed"],
        ["2", "User Management REST API", "Week-2/* + Postman", "Completed"],
        ["3", "DB Integration (Users/Tasks)", "Week-3/* + Postman", "Completed"],
        ["—", "Internship Report", "Internship-Report/*", "Completed"],
        ["—", "Advanced Backend Blueprint", "Chapter 6 of this report", "Completed"],
    ],
    col_widths=[0.8, 2.2, 2.2, 1.4],
)

add_heading_custom("7.2  Technical Results", 2)
bullet("Frontend: fully responsive editorial UI with design tokens, a11y roles, and interactive filtering.")
bullet("Backend (memory): validated User CRUD with clean middleware pipeline and process-level guards.")
bullet("Backend (MongoDB): dual-resource API with relationships, pagination metadata, populate, cascade delete.")
bullet("Quality artifacts: README documentation per project; Postman collections for manual regression.")
bullet("Advanced design: end-to-end path from open learning API → authenticated, observable service.")

add_heading_custom("7.3  Challenges and Resolutions", 2)
bullet("Challenge: Balancing visual polish with accessibility. Resolution: ARIA roles, focus-visible, keyboard paths baked into components from the start.")
bullet("Challenge: Consistent API errors across validators and Mongoose. Resolution: Dedicated error middleware translating ValidationError, duplicate keys, CastError.")
bullet("Challenge: Orphan tasks after user deletion. Resolution: Task.deleteMany({ user: id }) in deleteUser.")
bullet("Challenge: Invalid ObjectIds causing noisy failures. Resolution: pre-check with 24-hex regex → HTTP 400.")
bullet("Challenge: Keeping milestone code pristine while showing advanced skill. Resolution: Document extensions in report Chapter 6 without mutating Week-* trees.")

add_heading_custom("7.4  Key Learning Outcomes", 2)
numbered("Mobile-first CSS architecture and design-system thinking without UI frameworks.")
numbered("Express middleware composition, routing hygiene, and environment-based configuration.")
numbered("Schema design, referential patterns in document databases, and ODM validation.")
numbered("API product mindset: pagination, sorting, filtering, health checks, Postman contracts.")
numbered("Production backend instincts: authn/authz, rate limits, logging, caching, containerization.")
numbered("Professional documentation and repository organization for portfolio presentation.")

add_heading_custom("7.5  Self-Assessment", 2)
jp(
    "All mandatory DecodeLabs project pillars for the submitted weeks were met. The additional "
    "backend blueprint demonstrates readiness to extend learning projects into secure, operable "
    "services. Areas for continued growth include writing full automated test suites, implementing "
    "the auth module in code, and deploying to a cloud free tier with CI/CD."
)

# ===================== CH 8 =====================
page_break()
add_heading_custom("CHAPTER 8", 1)
add_heading_custom("CONCLUSION AND FUTURE SCOPE", 1)
add_hr()

add_heading_custom("8.1  Conclusion", 2)
jp(
    "The DecodeLabs Full Stack Internship (Batch 2026) provided a rigorous, project-proof path from "
    "responsive UI craftsmanship to database-backed API engineering. Through Inkwell, the User "
    "Management REST API, and the Database Integration System, the intern practiced the complete "
    "vertical of modern web development using industry-relevant tools — HTML/CSS/JS, Node.js, "
    "Express, MongoDB, and Mongoose — while adhering to accessibility, validation, and documentation "
    "standards."
)
jp(
    "By further analyzing and specifying advanced backend capabilities (JWT authentication, RBAC, "
    "rate limiting, observability, caching, OpenAPI, and Docker), the work transcends checklist "
    "completion and reflects an engineer's view of how learning APIs mature into production systems. "
    "The public repository and this report together form a coherent portfolio artifact."
)

add_heading_custom("8.2  Future Scope", 2)
for f in [
    "Implement the Chapter 6 auth and RBAC modules in a Week-4+ branch.",
    "Add Jest + supertest coverage targeting >=80% critical-path lines.",
    "Connect Inkwell frontend to the Week-3 API (or a BFF) for a true full-stack demo.",
    "Introduce TypeScript for shared DTO types across client and server.",
    "Deploy API to a container host (Render/Fly/AWS ECS) with MongoDB Atlas and Redis.",
    "Add real-time features (task updates via WebSockets) and file uploads (avatars to object storage).",
    "Explore GraphQL or tRPC as alternative contracts while keeping REST for public integrators.",
]:
    bullet(f)

add_heading_custom("8.3  Closing Remark", 2)
jp(
    "Internship programs succeed when interns leave with both running software and clearer engineering "
    "judgment. This engagement achieved both. The author thanks DecodeLabs for the structured "
    "opportunity and remains committed to continuous improvement as a full-stack engineer."
)

# ===================== REFERENCES =====================
page_break()
add_heading_custom("REFERENCES", 1)
add_hr()
add_para("")
refs = [
    "DecodeLabs. (2026). Official website and internship verification portal. https://www.decodelabs.tech/",
    "Express.js documentation. https://expressjs.com/",
    "MongoDB Manual. https://www.mongodb.com/docs/manual/",
    "Mongoose ODM documentation. https://mongoosejs.com/docs/",
    "Node.js documentation. https://nodejs.org/docs/",
    "MDN Web Docs — HTML, CSS, JavaScript, ARIA. https://developer.mozilla.org/",
    "express-validator documentation. https://express-validator.github.io/docs/",
    "OWASP API Security Top 10. https://owasp.org/www-project-api-security/",
    "JWT Introduction (jwt.io). https://jwt.io/introduction",
    "OpenAPI Specification. https://swagger.io/specification/",
    "Twelve-Factor App methodology. https://12factor.net/",
    "Postman Learning Center. https://learning.postman.com/",
    "W3C Web Content Accessibility Guidelines (WCAG). https://www.w3.org/WAI/standards-guidelines/wcag/",
    "Repository: shiv-pratap04/Decodelab-Internship. https://github.com/shiv-pratap04/Decodelab-Internship",
]
for i, r in enumerate(refs, 1):
    add_para(f"[{i}]  {r}", size=11, space_after=4, line_spacing=1.3)

# ===================== ANNEXURES =====================
page_break()
add_heading_custom("ANNEXURES", 1)
add_hr()

add_heading_custom("Annexure A — Internship Completion Certificate", 2)
jp(
    "(Attach the official DecodeLabs completion certificate / verification screenshot here when issued. "
    "Verification portal: https://www.decodelabs.tech/verification)",
    italic=True,
    first_line_indent=0,
)

add_heading_custom("Annexure B — How to Run the Projects", 2)
add_para("B.1  Week 1 — Inkwell", bold=True, space_after=4)
add_para('Open Week-1/Inkwell/index .html in a browser, or serve the folder:', size=11, space_after=2)
add_para('npx serve "Week-1/Inkwell"   OR   python -m http.server 8080 --directory "Week-1/Inkwell"', size=10, italic=True, space_after=8)
add_para("B.2  Week 2 — User Management REST API", bold=True, space_after=4)
add_para("cd Week-2 && npm install && echo PORT=5000 > .env && npm run dev", size=10, italic=True, space_after=4)
add_para("Import User Management REST API.postman_collection.json into Postman.", size=11, space_after=8)
add_para("B.3  Week 3 — Database Integration System", bold=True, space_after=4)
add_para("cd Week-3 && npm install && cp .env.example .env", size=10, italic=True, space_after=2)
add_para("Set MONGODB_URL to a MongoDB Atlas SRV string, then: npm run dev", size=10, italic=True, space_after=4)
add_para("Import postman/collection.json and hit GET /api/health first.", size=11, space_after=8)

add_heading_custom("Annexure C — Sample API Envelopes", 2)
add_para("Create User (Week 3) — Request:", bold=True, size=11, space_after=2)
add_para('POST /api/users  { "name": "John Doe", "email": "john@example.com", "age": 25 }', size=10, italic=True, space_after=4)
add_para("Create Task — Request:", bold=True, size=11, space_after=2)
add_para(
    'POST /api/tasks  { "title": "Complete project", "description": "Finish DB system", '
    '"completed": false, "user": "<ObjectId>" }',
    size=10,
    italic=True,
    space_after=8,
)

add_heading_custom("Annexure D — Weekly Work Log (Summary)", 2)
add_table(
    ["Week", "Focus", "Major Activities"],
    [
        ["Week 1", "Frontend", "Design system, layout, JS interactivity, a11y audit, README"],
        ["Week 2", "REST API", "Express layering, validators, CRUD, Postman, error middleware"],
        ["Week 3", "Database", "Schemas, relationships, pagination, populate, cascade delete"],
        ["Post", "Report + Advanced", "Formal report; advanced backend blueprint (auth, ops, security)"],
    ],
    col_widths=[1.0, 1.4, 4.2],
)

add_heading_custom("Annexure E — Declaration of Non-Modification of Milestone Code", 2)
jp(
    "This report and its accompanying Internship-Report/ directory were produced without altering the "
    "source files under Week-1/, Week-2/, or Week-3/. Advanced backend work is presented as a designed "
    "extension blueprint in Chapter 6 for evaluation of additional engineering depth."
)

add_hr()
add_para("— End of Report —", align="center", size=12, bold=True, space_before=12, space_after=6)
add_para(
    "Shiv Pratap Singh  ·  DecodeLabs Full Stack Internship  ·  Batch 2026",
    align="center",
    size=10,
    italic=True,
    space_after=4,
)
add_para("IIIT Manipur  ·  B.Tech CSE (2027)", align="center", size=10, italic=True, space_after=4)

out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Internship-Report")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "DecodeLabs_Full_Stack_Internship_Report_Shiv_Pratap_Singh.docx")
doc.save(out)
print("Saved:", out)
print("Size KB:", round(os.path.getsize(out) / 1024, 1))
