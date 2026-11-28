# This file currently contains:
# 1. Sample data used for testing
# 2. The Streamlit user interface
# 3. The basic calculations shown in the interface
#
# Later we can move the data and more complex calculations
# into their own files.
 
 
import streamlit as st
 
# Import the classes that define our funding hierarchy
from models import Priority, Regulation, FundingCriterion, Project
 
 
# --------------------------------------------------
# PAGE SETUP
# --------------------------------------------------
 
# Basic configuration for the browser page
st.set_page_config(
    page_title="Funding Overview | MASGZ",
    layout="wide"
)
 
 
# This function changes a normal number like 100000
# into the German-style format 100.000,00 €
#
# The actual number stays unchanged.
# This only changes how it looks when displayed.
def format_euro(value):
    formatted_value = f"{value:,.2f}"
    formatted_value = formatted_value.replace(",", "X")
    formatted_value = formatted_value.replace(".", ",")
    formatted_value = formatted_value.replace("X", ".")
    return formatted_value + " €"
 
 
# --------------------------------------------------
# CREATE SAMPLE PRIORITIES
# These values are temporary and are only used
# to test the application.
# --------------------------------------------------
 
priority_1 = Priority("Priority 1", 0.60)
priority_2 = Priority("Priority 2", 0.55)
priority_3 = Priority("Priority 3", 0.60)
 
# Put all Priorities into one list so that we can
# use them in the Priority dropdown
priorities = [priority_1, priority_2, priority_3]
 
 
# --------------------------------------------------
# CREATE SAMPLE REGULATIONS
# Each Regulation belongs to one Priority.
# --------------------------------------------------
 
priority_1.regulations = [
    Regulation("Regulation 1A"),
    Regulation("Regulation 1B")
]
 
priority_2.regulations = [
    Regulation("Regulation 2A"),
    Regulation("Regulation 2B"),
    Regulation("Regulation 2C")
]
 
priority_3.regulations = [
    Regulation("Regulation 3A"),
    Regulation("Regulation 3B")
]
 
 
# --------------------------------------------------
# CREATE SAMPLE FUNDING CRITERIA
# Funding rates set by the Ministry belong
# to this level of the hierarchy.
# --------------------------------------------------
 
priority_1.regulations[0].funding_criteria = [
    FundingCriterion("Private Companies", 0.50),
    FundingCriterion("Non-Profit Organisations", 0.80)
]
 
priority_1.regulations[1].funding_criteria = [
    FundingCriterion("Municipalities", 0.90),
    FundingCriterion("Educational Institutions", 0.75)
]
 
 
priority_2.regulations[0].funding_criteria = [
    FundingCriterion("Private Companies", 0.40),
    FundingCriterion("Non-Profit Organisations", 0.85)
]
 
priority_2.regulations[1].funding_criteria = [
    FundingCriterion("Municipalities", 0.70)
]
 
priority_2.regulations[2].funding_criteria = [
    FundingCriterion("Research Institutions", 0.90),
    FundingCriterion("Educational Institutions", 0.75)
]
 
 
priority_3.regulations[0].funding_criteria = [
    FundingCriterion("Private Companies", 0.50),
    FundingCriterion("Public Organisations", 0.80)
]
 
priority_3.regulations[1].funding_criteria = [
    FundingCriterion("Non-Profit Organisations", 0.95)
]
 
 
# --------------------------------------------------
# CREATE SAMPLE PROJECTS
#
# For now only some Funding Criteria contain Projects.
# This also lets us test how the application handles
# Funding Criteria that do not have Projects yet.
# --------------------------------------------------
 
priority_1.regulations[0].funding_criteria[0].projects = [
    Project("Company Project A", 100000),
    Project("Company Project B", 50000)
]
 
priority_1.regulations[0].funding_criteria[1].projects = [
    Project("Youth Centre", 30000),
    Project("Sports Programme", 20000)
]
 
 
# --------------------------------------------------
# USER INTERFACE
# --------------------------------------------------
 
# Temporary MASGZ / Brandenburg-inspired header
st.markdown(
    '<div style="background-color:#C8102E;color:white;padding:20px;">'
    '<b>STATE OF BRANDENBURG</b><br>'
    'Ministry of Labour, Social Affairs, Health and Social Cohesion'
    '</div>',
    unsafe_allow_html=True
)
 
st.header("Funding Overview")
 
st.caption(
    "Prototype for monitoring and managing funding"
)
 
st.divider()
 
 
# --------------------------------------------------
# PRIORITY
# --------------------------------------------------
 
# No Priority is automatically selected.
# The next level only appears after the user selects one.
selected_priority = st.selectbox(
    "Priority",
    priorities,
    index=None,
    placeholder="Select a Priority...",
    format_func=lambda priority: priority.name
)
 
 
if selected_priority is not None:
 
    # Calculate the total cost of every Project
    # belonging to the selected Priority.
    #
    # We have to go through:
    # Priority -> Regulations -> Funding Criteria -> Projects
    priority_total = 0
 
    for regulation in selected_priority.regulations:
        for criterion in regulation.funding_criteria:
            for project in criterion.projects:
                priority_total += project.project_cost
 
 
    # Information that belongs to the Priority level
    st.write(
        "EU restriction:",
        f"{selected_priority.eu_limit:.0%}"
    )
 
    st.write(
        "Total cost of all Projects in this Priority:",
        format_euro(priority_total)
    )
 
 
    # --------------------------------------------------
    # REGULATION
    # Only appears once a Priority has been selected
    # --------------------------------------------------
 
    selected_regulation = st.selectbox(
        "Regulation",
        selected_priority.regulations,
        index=None,
        placeholder="Select a Regulation...",
        format_func=lambda regulation: regulation.name
    )
 
 
    if selected_regulation is not None:
 
        # Calculate the cost of all Projects that belong
        # to the selected Regulation.
        #
        # We go through:
        # Regulation -> Funding Criteria -> Projects
        regulation_total = 0
 
        for criterion in selected_regulation.funding_criteria:
            for project in criterion.projects:
                regulation_total += project.project_cost
 
 
        # This value belongs to the Regulation,
        # so it is displayed directly underneath it.
        st.write(
            "Total cost of all Projects in this Regulation:",
            format_euro(regulation_total)
        )
 
 
        # --------------------------------------------------
        # FUNDING CRITERION
        # Only appears once a Regulation has been selected
        # --------------------------------------------------
 
        selected_criterion = st.selectbox(
            "Funding Criterion",
            selected_regulation.funding_criteria,
            index=None,
            placeholder="Select a Funding Criterion...",
            format_func=lambda criterion: criterion.name
        )
 
 
        if selected_criterion is not None:
 
            # Add together all Project costs that belong
            # directly to the selected Funding Criterion.
            criterion_total = sum(
                project.project_cost
                for project in selected_criterion.projects
            )
 
 
            # Information belonging to the Funding
            # Criterion is displayed directly underneath it.
            st.write(
                "Funding rate:",
                f"{selected_criterion.funding_rate:.0%}"
            )
 
            st.write(
                "Total cost of all Projects in this Funding Criterion:",
                format_euro(criterion_total)
            )
 
 
            # --------------------------------------------------
            # PROJECT
            # Only appears when this Funding Criterion
            # actually contains Projects.
            # --------------------------------------------------
 
            if selected_criterion.projects:
 
                selected_project = st.selectbox(
                    "Project",
                    selected_criterion.projects,
                    index=None,
                    placeholder="Select a Project...",
                    format_func=lambda project: project.name
                )
 
 
                # Only show a Project cost once the user
                # has actually selected a Project.
                if selected_project is not None:
 
                    st.write(
                        "Project cost:",
                        format_euro(selected_project.project_cost)
                    )
 
 
            # If there are no Projects, show information
            # instead of trying to create an empty dropdown.
            else:
 
                st.info(
                    "No projects have been added to this Funding Criterion yet."
                )