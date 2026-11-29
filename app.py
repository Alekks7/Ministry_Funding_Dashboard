# This file currently contains:
#   1. Sample data used for testing
#   2. The Streamlit user interface
#   3. The basic calculations shown in the interface
# Later we can move the data and more complex calculations into their own files.

# streamlit is a library that creates web interfaces
import streamlit as st

# Import the classes that define our funding hierarchy (classes defined in file "models.py")
# We import the classes and create the actual objects in this file
from models import Priority, Regulation, FundingCriterion, Project


# --------------------------------------------------
# PAGE SETUP
# --------------------------------------------------

# Basic configuration for the browser page including the text displayed in the browser tab and layout type
st.set_page_config(
    page_title="Funding Overview | MASGZ",
    layout="wide"
)


# This function changes a normal number like 100000 into the German-style format 100.000,00 € for better readability (accepts int, returns a str)
def format_euro(value):
    formatted_value = f"{value:,.2f}" # two digits after the decimal separator
    formatted_value = formatted_value.replace(",", "X")
    formatted_value = formatted_value.replace(".", ",")
    formatted_value = formatted_value.replace("X", ".")
    return formatted_value + " €"


# --------------------------------------------------
# CREATE SAMPLE PRIORITIES
# These values are temporary and are only used to test the application.
# Each priority receives 1) a name and 2) an EU funding limit stored as a decimal
# --------------------------------------------------

# i.e First priority is called "Priority 1" and has the EU fund limit of 60%
priority_1 = Priority("Priority 1", 0.60) 
priority_2 = Priority("Priority 2", 0.55)
priority_3 = Priority("Priority 3", 0.60)

# Puts all Priorities into one list so that we can use them in the Priority dropdown
priorities = [priority_1, priority_2, priority_3]



# --------------------------------------------------
# CREATE SAMPLE REGULATIONS
# Each Regulation belongs to one Priority.
# We store each regulation inside its parent Priority in order to ensure we have the proper hierarchy
# It also allows the dropdown to only show the Regulations belonging to the the selected Priority
# --------------------------------------------------

# Assigns two regulations to priority 1
priority_1.regulations = [
    Regulation("Regulation 1A"),
    Regulation("Regulation 1B")
]

# Assigns three regulations to priority 2
priority_2.regulations = [
    Regulation("Regulation 2A"),
    Regulation("Regulation 2B"),
    Regulation("Regulation 2C")
]

# Assigns two regulations to priority 3
priority_3.regulations = [
    Regulation("Regulation 3A"),
    Regulation("Regulation 3B")
]





 

# --------------------------------------------------
# CREATE SAMPLE FUNDING CRITERIA
# Funding rates set by the Ministry belong to this level of the hierarchy.
# Each FundingCriterion receives: 
#   1) A name describing the type of applicant or organisation.
#   2) A funding rate stored as a decimal.
# --------------------------------------------------


# Funding Criteria belonging to Regulation 1A
priority_1.regulations[0].funding_criteria = [
    FundingCriterion("Private Companies", 0.50),
    FundingCriterion("Non-Profit Organisations", 0.80)
]


# Funding Criteria belonging to Regulation 1B
priority_1.regulations[1].funding_criteria = [
    FundingCriterion("Municipalities", 0.90),
    FundingCriterion("Educational Institutions", 0.75)
]

# Funding Criteria belonging to Regulation 2A
priority_2.regulations[0].funding_criteria = [
    FundingCriterion("Private Companies", 0.40),
    FundingCriterion("Non-Profit Organisations", 0.85)
]

# Funding Criteria belonging to Regulation 2B
priority_2.regulations[1].funding_criteria = [
    FundingCriterion("Municipalities", 0.70)
]

# Funding Criteria belonging to Regulation 2C
priority_2.regulations[2].funding_criteria = [
    FundingCriterion("Research Institutions", 0.90),
    FundingCriterion("Educational Institutions", 0.75)
]

# Funding Criteria belonging to Regulation 3A
priority_3.regulations[0].funding_criteria = [
    FundingCriterion("Private Companies", 0.50),
    FundingCriterion("Public Organisations", 0.80)
]

# Funding Criteria belonging to Regulation 3B
priority_3.regulations[1].funding_criteria = [
    FundingCriterion("Non-Profit Organisations", 0.95)
]





# --------------------------------------------------
# CREATE SAMPLE PROJECTS
# Each Project receives:
#   1) A project name.
#   2) Its total project cost.
# Only some Funding Criteria currently contain Projects. 
# This is intentional because it allows us to test what happens when there is no project in a category
# The interface must handle that without causing an error.
# --------------------------------------------------

# Adds two Projects to: Priority 1 -> Regulation 1A -> Private Companies.
priority_1.regulations[0].funding_criteria[0].projects = [
    Project("Company Project A", 100000),
    Project("Company Project B", 50000)
]

# Add two Projects to:
# Priority 1 -> Regulation 1A -> Non-Profit Organisations.
priority_1.regulations[0].funding_criteria[1].projects = [
    Project("Youth Centre", 30000),
    Project("Sports Programme", 20000)
]







# --------------------------------------------------
# USER INTERFACE
# --------------------------------------------------

# Displays a temporary MASGZ / Brandenburg-inspired header (red background, white text)

st.markdown( # allows us to include some HTML styling
    '<div style="background-color:#C8102E;color:white;padding:20px;">'
    '<b>STATE OF BRANDENBURG</b><br>'
    'Ministry of Labour, Social Affairs, Health and Social Cohesion'
    '</div>',
    unsafe_allow_html=True
)

# Displays the main heading of the page
# "st.title" also usable but the font is visually too big
st.header("Funding Overview")

# Displays a short description under the heading
st.caption(
    "Prototype for monitoring and managing funding"
)

# Adds a horizontal divider to separate page heading from the interactive part of the page
st.divider()





# --------------------------------------------------
# PRIORITY SELECTION
# The Priority is the first level of the funding hierarchy.
# Lower levels are only displayed after the previous/upper one has been selected
# --------------------------------------------------



# The next level only appears after the user selects one.
selected_priority = st.selectbox(
    "Priority",
    priorities, # the dropdown receives the list of priority objects created above
    index=None,  # No Priority is automatically selected. Prevents the app from displaying data before the user has selected anything
    placeholder="Select a Priority...", # Placeholder text while nothing is selected
    format_func=lambda priority: priority.name  # the priority list contains objects, so with this we make sure the user can only see the names of those objects
)

# Continue only when the user has selected a Priority.
# Without this check, selected_priority would be None and attempting to access selected_priority.regulations would produce an error.
if selected_priority is not None:

    # Calculates the total cost of every Project belonging to the selected Priority.
    # Going through: Priority -> Regulations -> Funding Criteria -> Projects
    priority_total = 0 # starts priority costs at 0

# Goes down the hierarchy
    for regulation in selected_priority.regulations:
        for criterion in regulation.funding_criteria:
            for project in criterion.projects:
                priority_total += project.project_cost # Adds the cost to the running total


    # Displays the EU restriction belonging to the selected Priority
    # :.0% converts a decimal into a %. The 0 means that no decimal places will be displayed.
    st.write(
        "EU restriction:",
        f"{selected_priority.eu_limit:.0%}"
    )

    # Displays the total cost of every Project found anywhere inside the selected Priority.
    st.write(
        "Total cost of all Projects in this Priority:",
        format_euro(priority_total) # converts the numerical total into a euro amount before it is shown to the user.
    )






    # --------------------------------------------------
    # REGULATION SELECTION
    # Only appears once a Priority has been selected and shows only the regulations for the selcted priority
    # --------------------------------------------------

    selected_regulation = st.selectbox(
        "Regulation",
        selected_priority.regulations,
        index=None,
        placeholder="Select a Regulation...",
        format_func=lambda regulation: regulation.name
    )


    if selected_regulation is not None:

        # Calculate the cost of all Projects that belong to the selected Regulation.

        # We go through: Regulation -> Funding Criteria -> Projects
        regulation_total = 0

        for criterion in selected_regulation.funding_criteria:
            for project in criterion.projects:
                regulation_total += project.project_cost


        # This value belongs to the Regulation, so it is displayed directly underneath it.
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

            # Adds together all Project costs that belong directly to the selected Funding Criterion.
            criterion_total = sum(
                project.project_cost
                for project in selected_criterion.projects
            )


            # Information belonging to the Funding Criterion is displayed directly underneath it.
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
            # Only appears when this Funding Criterion actually contains Projects.
            # --------------------------------------------------

            if selected_criterion.projects:

                selected_project = st.selectbox(
                    "Project",
                    selected_criterion.projects,
                    index=None,
                    placeholder="Select a Project...",
                    format_func=lambda project: project.name
                )


                # Only shows a Project cost once the user has actually selected a Project.
                if selected_project is not None:

                    st.write(
                        "Project cost:",
                        format_euro(selected_project.project_cost)
                    )


            # If there are no Projects, shows this message instead of trying to create an empty dropdown.
            else:

                st.info(
                    "No projects have been added to this Funding Criterion yet."
                )