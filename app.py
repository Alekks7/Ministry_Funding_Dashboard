# This will hold what the user sees
# -----------------------------------------------



import streamlit as st     # load streamlit as "st"
from models import Priority, Regulation, FundingCriterion, Project

st.set_page_config(
    page_title="Fördermittelübersicht | MASGZ",
    layout="wide"
)

def format_euro(value):
    formatted_value = f"{value:,.2f}"
    formatted_value = formatted_value.replace(",", "X")
    formatted_value = formatted_value.replace(".", ",")
    formatted_value = formatted_value.replace("X", ".")
    return formatted_value + " €"

# CREATE PRIORITIES 
#-----------------------------------------

priority_1 = Priority("Priority 1", 0.60)
priority_2 = Priority("Priority 2", 0.55)
priority_3 = Priority("Priority 3", 0.60)
 
priorities = [priority_1, priority_2, priority_3]

# CREATE REGULATIONS
#-----------------------------------------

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

# CREATE FUNDING CRITERIA
#-----------------------------------------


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

# CREATE SAMPLE PROJECTS
#-----------------------------------------


priority_1.regulations[0].funding_criteria[0].projects = [
    Project("Company Project A", 100000),
    Project("Company Project B", 50000)
]
 
priority_1.regulations[0].funding_criteria[1].projects = [
    Project("Youth Centre", 30000),
    Project("Sports Programme", 20000)
]


#-----------------------------------------
# USER INTERFACE (UI)
#-----------------------------------------
 
st.markdown('<div style="background-color:#C8102E;color:white;padding:20px;"><b>LAND BRANDENBURG</b><br>Ministerium für Arbeit, Soziales, Gesundheit und gesellschaftlichen Zusammenhalt</div>', unsafe_allow_html=True)
 
st.header("Funding Overview")
st.caption("Internal Prototype for Overview and Management von Funding")
st.divider()
 



 
selected_priority = st.selectbox(
    "Priority",
    priorities,
    index=None,
    placeholder="Select a Priority...",
    format_func=lambda priority: priority.name
)
 
 
if selected_priority is not None:
 
    st.write(
        "EU restriction:",
        f"{selected_priority.eu_limit:.0%}"
    )
 
    selected_regulation = st.selectbox(
        "Regulation",
        selected_priority.regulations,
        index=None,
        placeholder="Select a Regulation...",
        format_func=lambda regulation: regulation.name
    )
 
 
    if selected_regulation is not None:
 
        selected_criterion = st.selectbox(
            "Funding Criterion",
            selected_regulation.funding_criteria,
            index=None,
            placeholder="Select a Funding Criterion...",
            format_func=lambda criterion: criterion.name
        )
 
 
        if selected_criterion is not None:
 
            st.write(
                "Funding rate:",
                f"{selected_criterion.funding_rate:.0%}"
            )
 
            if selected_criterion.projects:
 
                selected_project = st.selectbox(
                    "Project",
                    selected_criterion.projects,
                    index=None,
                    placeholder="Select a Project...",
                    format_func=lambda project: project.name
                )
 
                if selected_project is not None:
                    st.write(
                        "Project cost:",
                        format_euro(selected_project.project_cost)
                    )
 
            else:
                st.info(
                    "No projects have been added to this Funding Criterion yet."
                )
 
 
            criterion_total = sum(
                project.project_cost
                for project in selected_criterion.projects
            )
 
            regulation_total = 0
 
            for criterion in selected_regulation.funding_criteria:
                for project in criterion.projects:
                    regulation_total += project.project_cost
 
 
            st.write(
                "Funding Criterion total:",
                format_euro(criterion_total)
            )
 
            st.write(
                "Regulation total:",
                format_euro(regulation_total)
            )
 