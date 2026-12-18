# Product Requirements Document (PRD)
**Project Name:** Welding Inspection App  
**Repository:** pakjaved73/welding-inspection-app-  
**Status:** Draft  

---

## 1. Overview & Goal
The **Welding Inspection App** is designed to digitize and streamline the welding quality control (QA/QC) inspection process. Instead of relying on paper forms and manual spreadsheets, inspectors can record weld details, log defects, attach photos, and generate inspection reports directly from the app.

## 2. Target Users
* **Welding Inspectors:** Record daily inspections, capture weld photos, and mark pass/fail status.
* **QA/QC Supervisors & Managers:** Review inspection logs, track defect trends, and approve/export final reports.
* **Site Engineers / Clients:** View completed inspection summaries and compliance status.

## 3. Core Features (MVP)
* **User Authentication:** Simple login for inspectors and supervisors with role-based access.
* **Project & Joint Management:** Create/select projects, drawings, and individual Weld IDs.
* **Inspection Entry Form:**
  * Weld ID / Joint Number
  * Welder ID / Name
  * Welding Process (e.g., SMAW, GTAW, GMAW)
  * Material & Thickness
  * Visual / NDT Inspection Result (Pass / Fail / Repair Required)
  * Remarks & Defect Type (e.g., Porosity, Crack, Undercut, Slag Inclusion)
* **Photo Attachments:** Upload or capture images of welds and defects directly from mobile.
* **Search & Filter:** Filter records by date, project, welder ID, or inspection status.
* **Report Export:** Generate and download PDF or CSV summaries of inspections.

## 4. Basic User Flow
1. User logs into the app.
2. Selects an active project or creates a new one.
3. Clicks **"New Inspection"** and fills in weld and welder details.
4. Marks inspection status (**Pass / Fail**) and attaches photo(s) if needed.
5. Saves the record to the inspection log.
6. Exports or shares the final report with the supervisor/client.

## 5. Technical & Non-Functional Requirements
* **Platform:** Responsive Web App (mobile-friendly for on-site use).
* **Usability:** Clean, fast interface suitable for field inspectors on phones/tablets.
* **Data Safety:** Reliable storage with timestamps and inspector identification for every entry.
* **Future Enhancements (v2):** Offline mode support, barcode/QR code scanning for weld joints, and automated email alerts for failed welds.
