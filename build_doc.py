import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

doc = Document()
for section in doc.sections:
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)

GREEN = RGBColor(0x14, 0x55, 0x1B)
DARK = RGBColor(0x1A, 0x1A, 0x1A)

logo = "ehcms_mainfrontend-/images/coat_of_arms.png"
if os.path.exists(logo):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(logo, width=Inches(0.95))

def add_centered(text, size=11, bold=True, color=DARK, space_after=2):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(size)
    r.bold = bold
    r.font.color.rgb = color

def add_h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.bold = True
    r.font.color.rgb = GREEN

def add_h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.bold = True
    r.font.color.rgb = DARK

def add_body(text, bold_prefix=""):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = "Calibri"
        rb.font.size = Pt(10.5)
        rb.bold = True
        rb.font.color.rgb = DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = DARK

def add_bullet(lead, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if lead:
        r1 = p.add_run(lead)
        r1.font.name = "Calibri"
        r1.font.size = Pt(10.5)
        r1.bold = True
        r1.font.color.rgb = DARK
    r2 = p.add_run(text)
    r2.font.name = "Calibri"
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = DARK

def add_table(headers, rows, widths):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for c_idx, h in enumerate(headers):
        cell = tbl.rows[0].cells[c_idx]
        cell.width = Inches(widths[c_idx])
        sh = OxmlElement("w:shd")
        sh.set(qn("w:fill"), "14551B")
        cell._tc.get_or_add_tcPr().append(sh)
        r = cell.paragraphs[0].add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = tbl.rows[r_idx + 1].cells[c_idx]
            cell.width = Inches(widths[c_idx])
            if r_idx % 2 == 1:
                sh = OxmlElement("w:shd")
                sh.set(qn("w:fill"), "F4F7F4")
                cell._tc.get_or_add_tcPr().append(sh)
            r = cell.paragraphs[0].add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(9.8)
            if c_idx == 0:
                r.bold = True
            r.font.color.rgb = DARK
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

add_centered("REPUBLIC OF KENYA", 11, True, DARK, 1)
add_centered("MINISTRY OF FOREIGN AND DIASPORA AFFAIRS", 12, True, GREEN, 1)
add_centered("STATE DEPARTMENT FOR FOREIGN AFFAIRS", 10.5, True, DARK, 1)
add_centered("DIRECTOR GENERAL / POLITICAL AND DIPLOMATIC AFFAIRS", 10, True, DARK, 8)
add_centered("CONCEPT NOTE: DEVELOPMENT AND DEPLOYMENT OF THE E-HONORARY CONSUL MANAGEMENT SYSTEM (e-HCMS)", 13, True, GREEN, 10)

add_h1("1. Background")
add_body("The State Department for Foreign Affairs has directed every directorate to identify services that can be digitised, in line with the Government's digital transformation agenda and the drive for efficient, transparent, and citizen-centred public service delivery.")
add_body("The Office of the Director General of Political & Diplomatic Affairs (DGPDA) coordinates the appointment, supervision, and performance of Kenya's Honorary Consuls, who represent Kenya in cities without a resident Kenyan mission. Honorary Consuls operate under the supervision of the relevant Head of Mission and report to Headquarters through the Mission. The management of this network is currently largely paper-based, depending on physical correspondence, hard-copy quarterly reports, and manual contract tracking.")

add_h1("2. Problem Statement")
add_body("The current manual process presents the following operational challenges:")
add_bullet("Delays in reporting: ", "Quarterly reports are submitted late due to physical dispatch and manual routing.")
add_bullet("Weak contract monitoring: ", "Appointment and expiry dates are tracked manually, creating risk of lapsed appointments and operational gaps before renewal is processed.")
add_bullet("Fragmented performance information: ", "Work logs, Head of Mission evaluations, and Headquarters records are held separately, limiting consolidated review of the Honorary Consul network.")
add_bullet("Limited visibility: ", "Headquarters lacks a real-time, global view of the activities, cities of operation, and contract status of each Honorary Consul.")
add_bullet("Records management risk: ", "Hard-copy records are difficult to retrieve, audit, and secure.")

add_h1("3. Justification")
add_body("Digitising this service will:")
add_bullet("", "Respond directly to the State Department's directive on service digitisation.")
add_bullet("", "Strengthen oversight and accountability of Honorary Consuls through timely, verifiable reporting.")
add_bullet("", "Support evidence-based decisions on appointments, renewals, and recommendations.")
add_bullet("", "Reduce administrative cost and turnaround time.")
add_bullet("", "Improve records integrity, audit trail, and information security.")
add_bullet("", "Contribute to the Directorate's performance contract targets on service delivery and digital transformation.")

add_h1("4. Objectives")
add_body("To develop and deploy a secure, end-to-end digital system for the management of Honorary Consuls.", "Overall Objective: ")
add_body("Specific Objectives:")
add_bullet("", "To enable Honorary Consuls to maintain digital profiles, log work continuously, and submit quarterly reports online.")
add_bullet("", "To enable Heads of Mission to review work logs and reports and generate performance histories and feedback.")
add_bullet("", "To enable Headquarters to track global progress, review Head of Mission recommendations, and process contract renewals without operational gaps.")
add_bullet("", "To automate expiry alerts ahead of contract end dates.")
add_bullet("", "To establish a secure, auditable repository of Honorary Consul records.")

add_h1("5. System Description & Role Architecture")
add_body("The e-HCMS is a web-based platform connecting five distinct, role-based operational portals through a single automated governance workflow with strict separation of duties:")

add_h2("5.1 Honorary Consul Portal")
add_bullet("Secure login and profile update: ", "Appointment dates, contract end date countdown, supervising diplomatic mission, and cities/districts of operation.")
add_bullet("Continuous work logging: ", "Ongoing and completed trade, diaspora, and diplomatic tasks with detailed activity notes.")
add_bullet("Digital quarterly report submission: ", "Replaces physical shipping with instant digital submission to the supervising Head of Mission.")

add_h2("5.2 Head of Mission / Ambassador Portal")
add_bullet("Review of work logs and quarterly reports: ", "Tracks the Honorary Consul's activities and endorses submitted quarterly reports.")
add_bullet("Generation of performance histories and feedback: ", "Structured evaluations and formal contract renewal recommendations transmitted to Headquarters.")

add_h2("5.3 Headquarters (MFDA) Governance & Registry Portals")
add_bullet("HQ Desk Officer (Registry & Onboarding): ", "Registers Kenyan diplomatic missions worldwide, assigns Heads of Mission, links Honorary Consuls to supervising missions and jurisdictions, and issues initial appointment contracts (v1).")
add_bullet("HQ Director (Renewals, Alerts & Executive Governance): ", "Reviews Head of Mission recommendations, executes non-destructive contract renewal approvals (v1 to v2), triggers tiered 90/60/30-day automated expiration notifications (via in-app alerts and email), inspects the immutable audit trail, and generates one-click CSV data exports and printable PDF governance briefings.")
add_bullet("System Administrator (Access & User Lifecycle Governance): ", "Provisions staff and Honorary Consul user accounts, dispatches automated welcome credentials, manages role assignments, and enforces account activation/deactivation policies.")

add_h1("6. Expected Outputs and Outcomes")
add_table(
    ["Output", "Expected Outcome"],
    [
        ["Functional e-HCMS with role-based portals", "Single secure digital channel for managing Honorary Consuls and missions"],
        ["Online quarterly reporting", "Elimination of physical shipping; faster submission and Head of Mission review"],
        ["Automated 90/60/30-day expiry alerts", "Proactive renewal initiation with no unplanned lapses in appointments"],
        ["Performance histories & evaluations", "Consistent, evidence-based evaluation and contract renewal decisions"],

