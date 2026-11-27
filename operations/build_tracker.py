"""Builds operations/MHN-Tracker.xlsx — the single working tracker for MHN.

Upload the .xlsx to Google Drive and open it with Google Sheets.
Re-run with:  python3 operations/build_tracker.py
"""
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

OUT = Path(__file__).with_name("MHN-Tracker.xlsx")
NAVY = "0A192F"
HEAD_FONT = Font(bold=True, color="FFFFFF")
HEAD_FILL = PatternFill("solid", fgColor=NAVY)
WRAP = Alignment(wrap_text=True, vertical="top")
D = date

wb = Workbook()


def sheet(title, headers, widths, rows=(), first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = title
    ws.append(headers)
    for c in ws[1]:
        c.font, c.fill, c.alignment = HEAD_FONT, HEAD_FILL, WRAP
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for r in rows:
        ws.append(list(r))
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    return ws


def dropdown(ws, col, options, last=500):
    dv = DataValidation(type="list", formula1='"' + ",".join(options) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"{col}2:{col}{last}")


def date_cols(ws, cols, last=500):
    for col in cols:
        for r in range(2, last + 1):
            ws[f"{col}{r}"].number_format = "dd mmm yyyy"


# ---------------------------------------------------------------- Tasks
# ID, Task, Area, Owner, Due, Depends on, Priority, Status, Done when, Gate
TASKS = [
    # Phase 1 — legal clearance (Gate 1, target 5 Dec, latest 11 Dec 2026)
    ("K1", "Reply to every waiting client with the status message; log each in Leads with consent", "Clients", "CEO", D(2026, 11, 28), "—", "P0", "Every waiting client answered and logged", "G1"),
    ("L1", "Get fixed-fee quotes from 3 lawyers: opinion + terms review in ONE engagement, meeting this week", "Legal", "CEO", D(2026, 11, 28), "—", "P0", "3 written quotes received", "G1"),
    ("L2", "Send MOTAC enquiry on visa-only services (TOURLIST portal)", "Legal", "CEO", D(2026, 11, 28), "—", "P0", "Enquiry sent; reference kept", "G1"),
    ("L3", "Send EMGS enquiry on education-agent rules", "Legal", "CEO", D(2026, 11, 28), "—", "P1", "Enquiry sent", "G1"),
    ("P1", "Approve the 20-institution target list (Partners tab)", "Education", "Claude drafts, CEO approves", D(2026, 11, 29), "—", "P0", "List approved", "G1"),
    ("F2", "Write up the 5 past visa cases and the Atlys terms", "Visa & Travel", "CEO", D(2026, 11, 30), "—", "P0", "5 case records filed (Cases tab)", "G1"),
    ("P2", "Send agent-terms requests: wave 1 (8) by 30 Nov, wave 2 (12) by 7 Dec", "Partnerships", "CEO", D(2026, 12, 7), "P1", "P0", "20 requests sent", "G1"),
    ("L4", "Assemble the consultation pack, incl. draft terms and privacy notice (legal/02, 05, 06)", "Legal", "CEO", D(2026, 12, 1), "F2", "P0", "Pack complete", "G1"),
    ("O1", "Import this tracker into Google Sheets", "Operations", "CEO", D(2026, 12, 1), "—", "P1", "Sheet in use", "G1"),
    ("C0", "Prepare incorporation: SSM name search (3 names), resident-director options, 2 company-secretary quotes (legal/07)", "Legal", "CEO", D(2026, 12, 2), "—", "P0", "Names, director option and quotes ready", "G2"),
    ("I1", "Track B: price an international company (UK Ltd first; UAE free zone; home country) with an accountant (legal/08)", "Legal", "CEO", D(2026, 12, 3), "—", "P0", "Jurisdiction recommendation with costs", "G2"),
    ("L5", "Hold the legal consultation; ask for the oral answer to Q1–3 in the meeting", "Legal", "CEO + lawyer", D(2026, 12, 3), "L1, L4", "P0", "Meeting held", "G1"),
    ("F1", "Confirm founder details: official name spelling, city, social accounts, founder story", "Strategy", "CEO", D(2026, 12, 4), "—", "P1", "Knowledge base section 15 updated", "G1"),
    ("B1", "Send the master logo file (vector)", "Brand", "CEO", D(2026, 12, 4), "—", "P1", "Vector file in the project", "G1"),
    ("L6", "Receive the written legal opinion — GATE 1 (latest 11 Dec)", "Legal", "Lawyer", D(2026, 12, 5), "L5", "P0", "Opinion answers questions 1–3", "G1"),
    ("O2", "Approve message templates in English and Arabic", "Operations", "Claude drafts, CEO approves", D(2026, 12, 5), "—", "P1", "Templates approved", "G1"),
    ("O4", "Document-handling rules: 2-step verification, restricted folders", "Operations", "CEO", D(2026, 12, 5), "O1", "P1", "Checklist done", "G1"),
    ("M1", "Claim social media handles (no posting yet)", "Brand", "CEO", D(2026, 12, 5), "—", "P2", "Handles secured", "G1"),
    ("L7", "Update the knowledge base and legal register from the opinion; re-plan the same day if needed", "Legal", "Claude drafts, CEO approves", D(2026, 12, 7), "L6", "P0", "Register rows relabelled", "G1"),
    ("K2", "Send waiting clients the honest update from the opinion (expected registration date)", "Clients", "CEO", D(2026, 12, 7), "L6", "P0", "Every waiting client updated", "G1"),
    ("R1", "Rebuild the price sheet with cost breakdowns (Price builder tab)", "Revenue", "Claude drafts, CEO approves", D(2026, 12, 8), "F2", "P1", "Margin known per destination", "G3"),
    ("M2", "Decide brand palette from the logo file", "Brand", "CEO", D(2026, 12, 11), "B1", "P2", "Tokens fixed", "G5"),
    # Phase 2 — registered (Gate 2, target 8 Jan 2027)
    ("T1", "Choose Track A (Malaysian Sdn Bhd) or Track B (international company) from the opinion", "Strategy", "CEO", D(2026, 12, 7), "L6, I1", "P0", "Track recorded in the knowledge base", "G2"),
    ("C1", "Incorporate on the chosen track: SSM MyCoID (A) or Companies House or other register (B)", "Legal", "CEO", D(2026, 12, 14), "T1, C0", "P0", "Registration number issued on an official register", "G2"),
    ("I2", "Track B only: registered office, director identity verification, SSM foreign-company registration if advised", "Legal", "CEO", D(2026, 12, 21), "C1", "P0", "All Track B formalities done", "G2"),
    ("C2", "Appoint company secretary", "Legal", "CEO", D(2026, 12, 14), "C1", "P0", "Secretary appointed", "G2"),
    ("W1", "Register domain and business email in the company's name", "Website", "CEO", D(2026, 12, 16), "C1", "P0", "Domain and email live", "G3"),
    ("P3", "Log institution replies and compare terms (Partners tab)", "Revenue", "CEO", D(2026, 12, 18), "P2", "P0", "Partner rows filled", "G4"),
    ("P7", "Apply to the 2–3 institutions that accept new agents fastest (MEDIU portal, UNITEN, UOW)", "Partnerships", "CEO", D(2026, 12, 21), "C1, P3", "P0", "Applications submitted with company documents", "G4"),
    ("C3", "Open the business account in the company's name (bank or eligible fintech) — GATE 2", "Operations", "CEO", D(2027, 1, 8), "C1", "P0", "Account open in the company's name", "G2"),
    ("O5", "Client terms and privacy notice approved by the lawyer", "Operations", "Lawyer", D(2027, 1, 8), "L4", "P0", "Approved versions filed", "G3"),
    # Phase 3 — open for clients (Gate 3, 12 Jan 2027)
    ("W4", "Publish the soft-launch site: home, about, study, contact, privacy, terms, verify-us (with registration number)", "Website", "CEO", D(2027, 1, 11), "W1, O5, C3", "P0", "Pages live on the domain; forms tested", "G3"),
    ("K3", "OPEN FOR CLIENTS — GATE 3: send waiting clients the registration number, verify link and terms; start consultations", "Clients", "CEO", D(2027, 1, 12), "W4", "P0", "Every waiting client has the verify link", "G3"),
    ("C4", "Tax registration as advised (LHDN for Track A; the home register and LHDN if advised for Track B)", "Legal", "CEO", D(2027, 1, 15), "C1", "P1", "Tax number issued", "G3"),
    ("R2", "Rerun the financial model with real commission terms", "Revenue", "Claude", D(2027, 1, 22), "P3", "P1", "Knowledge base section 13 updated", "G4"),
    ("P4", "Sign the first recruitment agreement — GATE 4", "Partnerships", "CEO", D(2027, 1, 29), "P7", "P0", "Signed, with rate, payment trigger and clawback", "G4"),
    ("P5", "Line up licensed advisers for Canada and New Zealand referrals", "Partnerships", "CEO", D(2027, 1, 31), "—", "P2", "2 advisers on file", "G4"),
    ("W0", "Keep the full draft website in step with the knowledge base", "Website", "Claude drafts, CEO approves", D(2027, 2, 6), "—", "P1", "Draft matches the knowledge base", "G5"),
    ("V1", "Day-90 review: keep, change or drop each offer", "Strategy", "CEO + Claude", D(2027, 2, 6), "—", "P0", "Review note in the knowledge base", "G5"),
    ("W2", "Finalise full website copy in English and Arabic", "Website", "Claude drafts, CEO approves", D(2027, 2, 8), "P4", "P1", "Copy approved", "G5"),
    ("M3", "Prepare first 12 Arabic posts (content/arabic-posts.md)", "Brand", "Claude drafts, CEO approves", D(2027, 2, 12), "W2", "P1", "12 posts scheduled", "G5"),
    ("W3", "Publish the full website — GATE 5, public launch", "Website", "CEO", D(2027, 2, 15), "W2", "P0", "Full site live, forms tested", "G5"),
    ("M4", "Start outreach to English colleges and language centres", "Brand", "CEO", D(2027, 2, 26), "P4", "P1", "2 sessions booked", "G5"),
    ("S0", "Submit April 2027 intake applications for ready students", "Education", "CEO", D(2027, 3, 1), "P4", "P0", "Applications tab shows submissions", "R"),
    ("V2", "Launch review: leads, applications, costs", "Strategy", "CEO + Claude", D(2027, 3, 15), "W3", "P1", "Review note filed", "R"),
    # Phase 6 — first revenue and the September 2027 intake
    ("R3", "First commission or service fee paid into the business account", "Revenue", "CEO", D(2027, 4, 30), "P4, C3", "P0", "Invoice paid; Money tab updated", "R"),
    ("P6", "Sign agreements 2 and 3", "Partnerships", "CEO", D(2027, 5, 31), "P4", "P1", "3 agreements on file", "R"),
    ("S1", "Submit applications for the September 2027 intake", "Education", "CEO", D(2027, 7, 31), "P4", "P0", "Applications tab shows ≥5 submitted", "R"),
    ("S2", "Arrival check-ins and referral requests for Sep 2027 students", "Education", "CEO", D(2027, 9, 30), "S1", "P1", "Every enrolled student contacted", "R"),
    ("V3", "Year-one review; rerun model; decide on year-two lines", "Strategy", "CEO + Claude", D(2027, 10, 15), "S1", "P1", "Review note filed", "R"),
]
STATUS = ["Not started", "In progress", "Blocked", "Done", "Dropped"]
ws = sheet(
    "Tasks",
    ["ID", "Task", "Area", "Owner", "Due", "Depends on", "Priority", "Status", "Done when", "Gate", "Notes"],
    [6, 58, 14, 22, 13, 12, 9, 13, 36, 7, 30],
    [(t[0], t[1], t[2], t[3], t[4], t[5], t[6], "Not started", t[7], t[8], "") for t in TASKS],
    first=True,
)
dropdown(ws, "H", STATUS)
dropdown(ws, "G", ["P0", "P1", "P2"])
date_cols(ws, ["E"], len(TASKS) + 1)
n = len(TASKS) + 1
ws.conditional_formatting.add(
    f"A2:K{n}",
    FormulaRule(formula=[f'AND($E2<TODAY(),$H2<>"Done",$H2<>"Dropped")'], fill=PatternFill("solid", fgColor="FDE2E1")),
)
ws.conditional_formatting.add(
    f"A2:K{n}", FormulaRule(formula=['$H2="Done"'], fill=PatternFill("solid", fgColor="E3F4E8"))
)

# ---------------------------------------------------------------- Gates
GATES = [
    ("G1", "Legal opinion", D(2026, 12, 5), "Written opinion (latest 11 Dec): may the founder work, which structure, does visa-only help need a MOTAC licence", "Everything that earns money"),
    ("G2", "Registered", D(2027, 1, 8), "Company registered on an official register (SSM, or abroad for Track B) and a business account open in its name", "Taking any client money"),
    ("G3", "Open for clients", D(2027, 1, 12), "Lawyer-approved terms; verify-us page live on own domain with the registration number and register; waiting clients sent the link", "Consultations under contract, paid visa cases"),
    ("G4", "First agreement", D(2027, 1, 29), "One recruitment agreement signed with rate, payment trigger and clawback", "Recruiting students for commission"),
    ("G5", "Public launch", D(2027, 2, 15), "Full website live in English and Arabic; outreach booked", "—"),
]
ws = sheet(
    "Gates",
    ["Gate", "Name", "Date", "Passed when", "Blocks", "Open P0 tasks", "Status"],
    [6, 24, 13, 60, 28, 13, 13],
    [g + (f'=COUNTIFS(Tasks!J:J,"{g[0]}",Tasks!G:G,"P0",Tasks!H:H,"<>Done")', "Not passed") for g in GATES],
)
dropdown(ws, "G", ["Not passed", "Passed", "Slipped"], 6)
date_cols(ws, ["C"], 6)

# ---------------------------------------------------------------- Leads
SEGMENTS = ["0 Waiting client (pre-launch)", "1 Arabic student", "2 Group via institution", "3 Arab family in Malaysia (visa)", "4 Malaysian tourist", "Other"]
STAGES = ["1 Enquiry", "2 Qualified", "3 Consultation", "4 Agreement", "5 Documents", "6 Application", "7 Decision", "8 Pre-departure", "9 Closed - won", "Closed - lost", "Not qualified"]
SOURCES = ["WhatsApp", "Website form", "Referral", "Instagram", "TikTok", "Facebook", "College visit", "Email", "Other"]
ws = sheet(
    "Leads",
    ["Lead ID", "Date", "Source", "Name", "Nationality", "Country of residence", "Segment", "Highest qualification + grades",
     "English level", "Budget per year (RM)", "Who pays", "Target intake", "Stage", "Next action", "Next action date",
     "Consent given (Y/N)", "Notes"],
    [9, 12, 13, 20, 13, 15, 22, 24, 12, 12, 12, 12, 16, 26, 13, 10, 30],
)
dropdown(ws, "C", SOURCES)
dropdown(ws, "G", SEGMENTS)
dropdown(ws, "M", STAGES)
dropdown(ws, "P", ["Y", "N"])
date_cols(ws, ["B", "O"])
ws.conditional_formatting.add(
    "A2:Q500",
    FormulaRule(formula=['AND($A2<>"",$O2<TODAY(),LEFT($M2,6)<>"Closed",$M2<>"Not qualified")'], fill=PatternFill("solid", fgColor="FDE2E1")),
)

# ---------------------------------------------------------------- Applications
ws = sheet(
    "Applications",
    ["Lead ID", "Institution", "Programme", "MQA ref + date checked", "Intake", "Documents complete", "Submitted", "Offer",
     "Offer accepted", "Fees paid", "EMGS stage", "Enrolled", "Commission (RM)", "Commission due", "Commission received",
     "Disclosed to student in writing (Y/N)", "Notes"],
    [9, 24, 28, 20, 11, 11, 12, 11, 11, 11, 14, 11, 12, 13, 13, 14, 26],
)
for col in ["F", "H", "I", "J", "L", "P"]:
    dropdown(ws, col, ["Y", "N"])
dropdown(ws, "K", ["Not started", "Submitted", "Approval letter", "Visa issued", "Arrived", "Pass endorsed"])
date_cols(ws, ["G", "N", "O"])

# ---------------------------------------------------------------- Partners
P = [
    # wave, name, city, appointment route, commission published, contact, MENA signal, tuition note, link
    (1, "MEDIU — Al-Madinah International University", "Kuala Lumpur", "Public agent portal; person or company; one-year agreement; agents may not collect fees", "RM2,000 UG (1,500 + 500 sem 2); RM1,000 diploma; RM1,500 PG (undated)", "finance@mediu.edu.my; WhatsApp +60 18-226 6286", "Strong: Arabic-language university", "Not published; on-campus only gets a student pass", "https://online.mediu.edu.my/agentportal/Home/Rules"),
    (1, "UOW Malaysia", "Shah Alam; Penang", "Open Agent Hub and form; needs company registration, profile, marketing proposal, tax number, bank details", "\"Competitive\", no rates", "+603 5565 0538", "Not found", "Ask", "https://www.uow.edu.my/agent-hub/"),
    (1, "UNITEN", "Kajang; Pahang", "Open: welcomes new partners; registration via International Marketing in ~1 week", "No", "ssiti@uniten.edu.my; jihadi@uniten.edu.my; +603-8921 2020", "Not found", "CS ~RM78,000 total + 6% SST (Jan 2024)", "https://www.uniten.edu.my/training-services/student-recruitment-partner"),
    (1, "UniKL", "Kuala Lumpur", "Appoints agencies in batches", "No", "+603-2175 4000", "758 international students, 28 countries", "Not published", "https://www.unikl.edu.my/?p=68608"),
    (1, "Lincoln University College", "Petaling Jaya", "Representative enquiry form; publishes unauthorised-rep list", "No", "imd@lincoln.edu.my; +603-7806 3478", "Weak", "BBA ~RM28,400 total (third-party)", "https://www.lincoln.edu.my/?p=880"),
    (1, "SEGi University", "Kota Damansara", "Continuously seeking international agents", "No", "Via website", "Not found", "Business/IT ~RM63,300 total (third-party)", "https://colleges.segi.edu.my/kualalumpur/international-students/"),
    (1, "HELP University", "Kuala Lumpur", "No public agent page", "No", "imd@help.edu.my; +603 2716 2000", "Admissions list Oman, Sudan, Libya documents", "Not found", "https://university.help.edu.my/?p=1990"),
    (1, "APU", "Kuala Lumpur", "Works with Recruitment Partners Overseas; no public form", "No", "info@apu.edu.my; +603-8996 1000", "Document rule for Oman", "~RM32,000/yr computing & business (2024)", "https://www.apu.edu.my/study-apu/international-students/international-students-application-procedures"),
    (2, "MMU", "Cyberjaya", "Country Representatives page", "No", "isr@mmu.edu.my; +6013-437 6680", "", "IT ~RM85,000; business RM74,000 (Oct 2026) + 6% SST", "https://www.mmu.edu.my/mmu-international-office/"),
    (2, "University of Cyberjaya", "Cyberjaya", "International recruitment department", "No", "isr@cyberjaya.edu.my; ccp@cyberjaya.edu.my", "Medical & health focus", "", "https://www.cyberjaya.edu.my/?p=39"),
    (2, "UCSI University", "Kuala Lumpur; Kuching", "Agent-management team; no public form", "No", "+6082-596 965 (Kuching)", "Large agent network", "", "https://www.ucsiuniversity.edu.my/admission-procedure/international/kuching"),
    (2, "INTI International University", "Nilai", "No public agent page", "No", "Website form", "", "Business ~RM85,500 + 6% SST", "https://newinti.edu.my/programme/bachelor-of-business-hons-in-business-administration/"),
    (2, "Management and Science University", "Shah Alam", "No public agent page", "No", "+603 5521 6868", "International student society", "", "https://www.msu.edu.my/international-student-support/msu-international-office"),
    (2, "City University Malaysia", "Not confirmed", "No public agent page", "No", "Via international marketing officer", "", "BIT (Hons) 3 yrs, MQA R2/481/6/0611; fee not found", "https://educationmalaysia.gov.my/city-university-malaysia/bachelor-of-information-technology-(hons)"),
    (2, "UNITAR International University", "Petaling Jaya", "No public agent page", "No", "intlstudents@unitar.my; +603 7627 7200", "Document rule for Sudan", "", "https://unitar.my/university/international-student/"),
    (2, "Nilai University", "Nilai", "No public agent page", "No", "marketing@nilai.edu.my; +606 850 2308", "", "Business/IT RM60,000 total (2023)", "https://www.nilai.edu.my"),
    (2, "MAHSA University", "Bandar Saujana Putra", "No public agent page", "No", "Via website", "Reported Gulf intake", "Health sciences", "https://www.mahsa.edu.my/international.php"),
    (2, "KLUST (formerly IUKL)", "Kajang", "No public agent page", "No", "Not found", "", "Recently renamed: check documents", "https://educationmalaysia.gov.my"),
    (2, "Sunway University", "Bandar Sunway", "Independent agent representatives; no public form", "No", "+6 03 7491 8622", "", "Intl Business ~USD 9,700/yr; premium", "https://sunwayuniversity.edu.my/international/about-us"),
    (2, "UNIRAZAK", "Kuala Lumpur", "No public agent page", "No", "iour@unirazak.edu.my; +603 2730 7173", "", "RM3,000 processing + RM2,600 intl fee (May 2026)", "https://www.unirazak.edu.my/?p=2364"),
    ("Held", "Limkokwing University", "Cyberjaya", "Held back: MQA withdrew some accreditation 2020–22", "", "", "", "", ""),
    ("Held", "Taylor's University", "Subang Jaya", "Held back: premium, large agent list — revisit with a record", "", "", "", "", ""),
    ("Held", "UNISEL", "", "Held back: site unreachable, contradictory info", "", "", "", "", ""),
    ("Held", "Binary University", "", "Held back: too little published", "", "", "", "", ""),
]
REQ = ["Not sent", "Sent", "Replied", "No reply - chased", "Declined"]
AGR = ["None", "Applied", "Under review", "Signed", "Rejected", "Expired"]
ws = sheet(
    "Partners",
    ["Wave", "Institution", "City", "How agents are appointed", "Commission published", "Contact", "MENA signal", "Tuition note",
     "Source link", "MQA/EMGS check + date", "Request status", "Sent on", "Reply on", "New agents accepted?",
     "Commission rate + basis", "Payment trigger + timing", "Clawback / refund rule", "Marketing rules", "2027 intakes",
     "Agreement status", "Agreement file link", "Renewal date", "Next step"],
    [7, 30, 16, 36, 26, 30, 22, 26, 30, 18, 14, 12, 12, 12, 22, 22, 22, 20, 16, 14, 20, 12, 26],
    [p + ("", "Not sent" if p[0] != "Held" else "", "", "", "", "", "", "", "", "", "None" if p[0] != "Held" else "", "", "", "") for p in P],
)
dropdown(ws, "K", REQ)
dropdown(ws, "N", ["Yes", "No", "Unclear"])
dropdown(ws, "T", AGR)
ws.append([])
for extra in [("Sponsor", "Sponsor agency / aggregator #1 (to identify)"), ("Sponsor", "Sponsor agency / aggregator #2 (to identify)"),
              ("Sponsor", "Sponsor agency / aggregator #3 (to identify)"), ("Referral", "Licensed Canadian adviser (verify on CICC register)"),
              ("Referral", "Licensed NZ adviser (verify on IAA register)")]:
    ws.append(list(extra))
date_cols(ws, ["L", "M", "V"])

# ---------------------------------------------------------------- Cases (past + future visa cases)
ws = sheet(
    "Cases",
    ["Case ID", "Date", "Destination", "Visa type", "What MHN did", "Client paid MHN (RM)", "Government fee (RM)",
     "Atlys / platform (RM)", "Other third party (RM)", "MHN net (RM)", "Outcome", "Evidence link", "Client agreed to be a reference?", "Notes"],
    [9, 12, 13, 14, 34, 12, 12, 12, 12, 12, 12, 24, 12, 26],
    [("H-1", "", "Indonesia", "", "", "", "", "", "", "=F2-G2-H2-I2", "Reported completed", "", "", "Past case via Atlys — fill from records, remove personal data"),
     ("H-2", "", "Indonesia", "", "", "", "", "", "", "=F3-G3-H3-I3", "Reported completed", "", "", "Past case via Atlys"),
     ("H-3", "", "Indonesia", "", "", "", "", "", "", "=F4-G4-H4-I4", "Reported completed", "", "", "Past case via Atlys"),
     ("H-4", "", "Indonesia", "", "", "", "", "", "", "=F5-G5-H5-I5", "Reported completed", "", "", "Past case via Atlys"),
     ("H-5", "", "Thailand", "", "", "", "", "", "", "=F6-G6-H6-I6", "Reported completed", "", "", "Past case via Atlys")],
)
dropdown(ws, "K", ["Approved", "Refused", "Withdrawn", "Pending", "Reported completed"])
dropdown(ws, "M", ["Yes (written)", "No", "Not asked"])
date_cols(ws, ["B"])
for r in range(7, 200):
    ws[f"J{r}"] = f'=IF(F{r}="","",F{r}-G{r}-H{r}-I{r})'

# ---------------------------------------------------------------- Price builder
DEST = [("New Zealand", 5330, "Student visas only; otherwise refer"), ("United Kingdom", 4438, "Not restricted from Malaysia"),
        ("Canada", 3980, "NOT OFFERABLE — refer to CICC licensee"), ("Australia", 3350, "Not restricted offshore; recheck 6-monthly"),
        ("Turkey", 1500, "Check what price included"), ("Azerbaijan", 1003, "ASAN Visa"), ("Indonesia", 900, "Official portal"),
        ("Thailand", 736, "Official portal, client's name"), ("Hong Kong SAR", 688, "Honest applications only"),
        ("Cambodia", 348, "Show government fee separately"), ("Bahrain", 300, "eVisa"), ("Maldives", 80, "Visa free on arrival — planning fee only"),
        ("Schengen", "", "Visa centre; authorisation letter"), ("Ireland", "", "Never call MHN a solicitor")]
ws = sheet(
    "Price builder",
    ["Destination", "Historical price (RM)", "Government fee (RM)", "Source + date checked", "Visa centre / biometrics / courier (RM)",
     "Platform fee (RM)", "Translation / certification (RM)", "Third-party total (RM)", "MHN fee implied by old price (RM)",
     "New MHN fee (RM)", "New total quote (RM)", "Founder hours", "MHN fee per hour (RM)", "Destination-side position", "Offer status"],
    [16, 12, 12, 22, 14, 12, 14, 13, 14, 12, 13, 10, 12, 34, 16],
)
for i, (d, price, note) in enumerate(DEST, start=2):
    ws.append([d, price, "", "", "", "", "", f"=SUM(C{i},E{i},F{i},G{i})", f'=IF(B{i}="","",B{i}-H{i})', "",
               f'=IF(J{i}="","",H{i}+J{i})', "", f'=IF(OR(J{i}="",L{i}=""),"",J{i}/L{i})', note,
               "Not offerable" if d == "Canada" else "Pending legal (G1)"])
dropdown(ws, "O", ["Pending legal (G1)", "Cleared", "Not offerable", "Referral only"], 40)

# ---------------------------------------------------------------- Money
ws = sheet(
    "Money",
    ["Date", "In / Out", "Counterparty", "Description", "Category", "Amount (RM)", "Invoice / receipt no.", "Linked case or lead", "Running balance (RM)"],
    [12, 9, 22, 34, 18, 12, 16, 16, 14],
)
dropdown(ws, "B", ["In", "Out"])
dropdown(ws, "E", ["Legal", "Incorporation", "Company secretary", "Accounting", "Phone & data", "Transport", "Domain & email",
                   "Promotion", "Commission received", "Service fee received", "Other"])
date_cols(ws, ["A"])
for r in range(2, 500):
    ws[f"I{r}"] = f'=IF(F{r}="","",SUMPRODUCT((B$2:B{r}="In")*F$2:F{r})-SUMPRODUCT((B$2:B{r}="Out")*F$2:F{r}))'

# ---------------------------------------------------------------- Dashboard
ws = wb.create_sheet("Dashboard", 1)
ws.column_dimensions["A"].width = 38
ws.column_dimensions["B"].width = 14
ws.column_dimensions["C"].width = 22
rows = [
    ("MHN weekly dashboard", "", ""),
    ("Updated", "=TODAY()", ""),
    ("", "", ""),
    ("Tasks", "Count", ""),
    ("Overdue (not Done/Dropped, past due)", '=COUNTIFS(Tasks!E:E,"<"&TODAY(),Tasks!H:H,"<>Done",Tasks!H:H,"<>Dropped",Tasks!A:A,"<>ID")', ""),
    ("Due in the next 7 days", '=COUNTIFS(Tasks!E:E,">="&TODAY(),Tasks!E:E,"<="&TODAY()+7,Tasks!H:H,"<>Done")', ""),
    ("Blocked", '=COUNTIF(Tasks!H:H,"Blocked")', ""),
    ("Done", '=COUNTIF(Tasks!H:H,"Done")', ""),
    ("", "", ""),
    ("Funnel", "Actual", "Target to 6 Feb 2027"),
    ("Enquiries", '=COUNTA(Leads!A:A)-1', 80),
    ("Qualified", '=COUNTA(Leads!A:A)-1-COUNTIF(Leads!M:M,"1 Enquiry")-COUNTIF(Leads!M:M,"Not qualified")', 40),
    ("Consultations held", '=COUNTIF(Leads!M:M,"3*")+COUNTIF(Leads!M:M,"4*")+COUNTIF(Leads!M:M,"5*")+COUNTIF(Leads!M:M,"6*")+COUNTIF(Leads!M:M,"7*")+COUNTIF(Leads!M:M,"8*")+COUNTIF(Leads!M:M,"9*")', "15–20"),
    ("Applications submitted", '=COUNTA(Applications!G:G)-1', "3–5"),
    ("Enrolled", '=COUNTIF(Applications!L:L,"Y")', "after Feb 2027"),
    ("Leads with an overdue next action", '=COUNTIFS(Leads!O:O,"<"&TODAY(),Leads!A:A,"<>")', 0),
    ("", "", ""),
    ("Partners", "Count", ""),
    ("Requests sent", '=COUNTIF(Partners!K:K,"Sent")+COUNTIF(Partners!K:K,"Replied")+COUNTIF(Partners!K:K,"No reply - chased")+COUNTIF(Partners!K:K,"Declined")', 20),
    ("Replies received", '=COUNTIF(Partners!K:K,"Replied")', "≥8"),
    ("Agreements signed", '=COUNTIF(Partners!T:T,"Signed")', "1 by 29 Jan; 3 by 31 May"),
    ("", "", ""),
    ("Money (RM)", "Total", ""),
    ("Money in", '=SUMIF(Money!B:B,"In",Money!F:F)', ""),
    ("Money out", '=SUMIF(Money!B:B,"Out",Money!F:F)', "Runway budget ~10,000"),
    ("Balance", "=B24-B25", ""),
    ("Commission receivable (not yet received)", '=SUMIFS(Applications!M:M,Applications!L:L,"Y",Applications!O:O,"")', ""),
]
for r in rows:
    ws.append(list(r))
ws["A1"].font = Font(bold=True, size=14, color=NAVY)
for r in (4, 10, 18, 23):
    for c in ws[r]:
        c.font, c.fill = HEAD_FONT, HEAD_FILL
ws["B2"].number_format = "dd mmm yyyy"

# ---------------------------------------------------------------- Read me
ws = wb.create_sheet("Read me")
ws.column_dimensions["A"].width = 110
for line in [
    "MHN tracker — how to use",
    "1. Upload this file to Google Drive, then open it with Google Sheets (File > Save as Google Sheets).",
    "2. Every Monday: update Status in Tasks, then check Dashboard. Red rows are overdue.",
    "3. Every lead gets a row in Leads the day it arrives, with a Next action and date. No lead without one.",
    "4. Partners is pre-filled with the 20 approved-for-outreach institutions (wave 1 and 2) and 4 held back.",
    "5. Cases H-1 to H-5 are the five past Atlys cases: fill them from your records, with no client personal data.",
    "6. Price builder: enter real third-party costs; the MHN fee implied by each old price is calculated.",
    "7. Money: no client money until Gate 2 (company + bank account) and Gate 4 (approved terms).",
    "8. Never store passport or bank-statement images in this sheet. Link to the client's restricted Drive folder instead.",
]:
    ws.append([line])
ws["A1"].font = Font(bold=True, size=13, color=NAVY)

wb.save(OUT)
print("wrote", OUT)
