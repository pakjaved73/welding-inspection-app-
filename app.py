
import streamlit as st
from datetime import date
import pandas as pd

st.set_page_config(
    page_title="Welding Inspection App",
    page_icon="🔧",
    layout="wide"
)

st.title("🔧 Welding Inspection Management System")
st.write("Professional Welding QC Inspection Application")

menu = st.sidebar.selectbox(
    "Select Inspection Module",
    [
        "Dashboard",
        "Visual Weld Inspection",
        "Weld Defects",
        "Fit-Up Inspection",
        "WPS / PQR Records",
        "NDT Inspection",
        "Inspection Report"
    ]
)

if menu == "Dashboard":
    st.header("Inspection Dashboard")
    c1, c2, c3 = st.columns(3)
    c1.metric("Inspection System", "Active")
    c2.metric("Inspection Type", "Welding QC")
    c3.metric("Standard", "ASME / AWS")
    st.success("Welcome to Welding Inspection System")

elif menu == "Visual Weld Inspection":
    st.header("Visual Weld Inspection")
    with st.form("visual"):
        project = st.text_input("Project Name")
        joint = st.text_input("Joint Number")
        welder = st.text_input("Welder ID")
        process = st.selectbox("Welding Process",
                               ["SMAW", "GTAW", "GMAW", "FCAW", "SAW"])
        inspection_date = st.date_input("Inspection Date")
        result = st.selectbox("Inspection Result",
                              ["Accepted", "Rejected", "Repair Required"])
        remarks = st.text_area("Inspection Remarks")
        submit = st.form_submit_button("Save Inspection")
        if submit:
            st.success("Inspection details saved!")
            st.write({
                "Project": project,
                "Joint": joint,
                "Welder": welder,
                "Process": process,
                "Date": str(inspection_date),
                "Result": result,
                "Remarks": remarks
            })

elif menu == "Weld Defects":
    st.header("Weld Defects Identification")
    defects = [
        "Porosity",
        "Crack",
        "Undercut",
        "Lack of Fusion",
        "Incomplete Penetration",
        "Slag Inclusion",
        "Overlap",
        "Excessive Reinforcement",
        "Crater Crack"
    ]
    defect = st.selectbox("Select Weld Defect", defects)
    location = st.text_input("Defect Location")
    action = st.selectbox("Recommended Action",
                          ["Repair", "Reject", "Further Examination"])
    st.write("Selected Defect:", defect)
    st.write("Location:", location)
    st.write("Action:", action)

elif menu == "Fit-Up Inspection":
    st.header("Fit-Up Inspection Checklist")
    joint = st.text_input("Joint Number")
    root_gap = st.text_input("Root Gap (mm)")
    alignment = st.selectbox("Alignment", ["Acceptable", "Not Acceptable"])
    bevel = st.selectbox("Bevel Angle", ["Acceptable", "Not Acceptable"])
    cleanliness = st.selectbox("Surface Cleanliness",
                               ["Acceptable", "Not Acceptable"])
    if st.button("Check Fit-Up"):
        st.write("Joint Number:", joint)
        st.write("Root Gap:", root_gap, "mm")
        st.write("Alignment:", alignment)
        st.write("Bevel:", bevel)
        st.write("Cleanliness:", cleanliness)

elif menu == "WPS / PQR Records":
    st.header("WPS / PQR Information")
    wps = st.text_input("WPS Number")
    pqr = st.text_input("PQR Number")
    process = st.selectbox("Process", ["SMAW", "GTAW", "GMAW", "FCAW"])
    material = st.text_input("Base Material")
    thickness = st.text_input("Material Thickness (mm)")
    electrode = st.text_input("Filler Metal Classification")
    if st.button("Save WPS Information"):
        st.success("WPS / PQR information entered")
        st.write("WPS:", wps)
        st.write("PQR:", pqr)
        st.write("Process:", process)
        st.write("Material:", material)
        st.write("Thickness:", thickness)
        st.write("Electrode:", electrode)

elif menu == "NDT Inspection":
    st.header("NDT Inspection Records")
    joint = st.text_input("Joint Number")
    method = st.selectbox("NDT Method",
                          ["RT", "UT", "MT", "PT", "VT"])
    report = st.text_input("NDT Report Number")
    result = st.selectbox("NDT Result", ["Accepted", "Rejected", "Pending"])
    if st.button("Save NDT Record"):
        st.success("NDT Record Entered")
        st.write("Joint:", joint)
        st.write("Method:", method)
        st.write("Report:", report)
        st.write("Result:", result)

elif menu == "Inspection Report":
    st.header("Welding Inspection Report")
    company = st.text_input("Company Name")
    project = st.text_input("Project Name")
    inspector = st.text_input("Inspector Name")
    joint = st.text_input("Joint Number")
    process = st.text_input("Welding Process")
    result = st.selectbox("Final Inspection Result",
                          ["Accepted", "Rejected", "Repair Required"])
    remarks = st.text_area("Final Remarks")

    if st.button("Generate Inspection Report"):
        report_text = f"""
WELDING INSPECTION REPORT

Company: {company}
Project: {project}
Inspector: {inspector}
Joint Number: {joint}
Welding Process: {process}
Inspection Date: {date.today()}
Final Result: {result}

Remarks:
{remarks}

Inspector Signature: ______________
"""
        st.success("Report Generated!")
        st.download_button(
            "Download Inspection Report",
            report_text,
            file_name="Welding_Inspection_Report.txt",
            mime="text/plain"
        )

st.sidebar.markdown("---")
st.sidebar.caption("Welding QC Inspection System")
