# Ministry Funding Dashboard/Application

A Python-based prroject for monitoring and managing EU and state funding across **Priorities, Regulations, Funding Criteria and individual Projects**.

The goal is to give the ministry a clear overview of current funding and, later, help adjust funding rates to maximise the use of available EU funds while minimising required state funding.

---

<br />
<br />
<br />
<br />

# Setup

## 1. Install the required software

Before working on the project, install:

- Git
- Python 3.11 or newer
- Visual Studio Code
- Python extension for Visual Studio Code by Microsoft

## 2. Get the project from GitHub

Open the GitHub repository and select:

**Code -> HTTPS -> Copy**

Then open a terminal and run:

    git clone REPOSITORY-URL

Replace `REPOSITORY-URL` with the URL copied from GitHub.

Then open the downloaded project folder in Visual Studio Code:

**File -> Open Folder**

Select the `Ministry_Funding_Dashboard` folder.

## 3. Create a virtual Python environment

Open a terminal in Visual Studio Code:

**Terminal -> New Terminal**

Run:

    python -m venv .venv

Activate the environment on Windows PowerShell:

    .venv\Scripts\Activate.ps1

If successful, the terminal should begin with:

    (.venv)

The `.venv` folder is local to each developer and is not uploaded to GitHub.

## 4. Install Streamlit

With the virtual environment active, run:

    pip install streamlit

Streamlit is currently the only external Python package required by the project.

A `requirements.txt` can be added later when the project begins using additional packages such as Pandas or Excel-processing libraries.

## 5. Run the application

Make sure the virtual environment is active and run:

    streamlit run app.py

The application should automatically open in your browser.

To stop it, return to the terminal and press `Ctrl + C`.

---
<br />
<br />
<br />
<br />
<br />
<br />

# Current Project Structure

The application represents the funding structure using four levels:

    Priority
    |
    +-- Regulation
        |
        +-- Funding Criterion
            |
            +-- Project

## Priority

The highest level of the hierarchy. The EU defines a maximum funding percentage for each Priority.

Example:

    Priority 1
    EU restriction: 60%

## Regulation

A subcategory belonging to a Priority. Regulations are primarily used to organise the funding programme into further categories.

## Funding Criterion

A category within a Regulation.

A Funding Criterion can, for example, represent:

- a type of applicant
- a type of funding
- another funding-related classification

The ministry defines funding rates/restrictions at this level based on its funding plan and predictions.

Example:

    Private Companies: 50%
    Non-Profit Organisations: 80%

## Project

The innermost level. Projects contain the actual project costs.

Example:

    Company Project A
    Project cost: 100.000,00 EUR

Project costs are aggregated upwards through the hierarchy:

    Projects
       -> Funding Criterion total
       -> Regulation total
       -> Priority total

---
<br />
<br />
<br />
<br />
<br />

# Current Prototype

The prototype currently supports:

- Priority selection
- Regulations that depend on the selected Priority
- Funding Criteria that depend on the selected Regulation
- Projects that depend on the selected Funding Criterion
- EU percentage restrictions at Priority level
- funding rates at Funding Criterion level
- project costs
- automatic Funding Criterion totals
- automatic Regulation totals
- handling Funding Criteria without Projects
- euro formatting
- a basic MASGZ-inspired interface

**Important:** All current names, percentages and financial values are sample data and should not be interpreted as real Brandenburg funding rules or project data.

---

<br />
<br />
<br />
<br />
<br />

# Next Steps / Tasks

The next development work is divided into two phases. **Phase 1 focuses on completing a clear, usable and presentable dashboard prototype. Phase 2 introduces more complex calculations, relationships and external data input.**

---

# Phase 1 - Complete the Dashboard Prototype

The goal of Phase 1 is to create a working interface that makes the existing funding hierarchy and financial information easy to view and manually adjust. Complex optimisation and automated external data import are not part of this phase.

## Task 1 - Editable Categories, Projects and Funding Rates

**Assigned to:** `[Name]`

Allow users to manually edit the information shown in the application instead of relying only on values hard-coded in `app.py`.

Users should eventually be able to:

- rename Priorities
- rename Regulations
- rename Funding Criteria
- rename Projects
- edit the EU restriction of a Priority
- edit the funding rate of a Funding Criterion
- edit Project costs
- add new Projects
- add new Funding Criteria, Regulations or Priorities where required

Possible controls include edit buttons/icons and `+ Add` buttons next to the relevant hierarchy level.

For the first prototype, the focus is on making manual changes possible and understandable. Persistent storage can be introduced separately once the editing workflow works correctly.

---

## Task 2 - Complete the Financial Overview

**Assigned to:** `[Name]`

Add the important financial values that are still missing from the current prototype and make sure each value is displayed at the hierarchy level where it is most useful.

This should include at least:

- **Project cost** at Project level
- **Funding Criterion total** at Funding Criterion level
- **Regulation total** at Regulation level
- **Priority total** at Priority level
- **maximum EU funding available** for the selected Priority based on its EU restriction
- **EU funding currently used / allocated** based on the Funding Criterion rates and current Projects
- **remaining EU funding** for the Priority
- funding rates and EU restrictions shown next to the level to which they actually belong

Example Priority overview:

    Priority 1
    Total project volume:        200.000,00 EUR
    EU restriction:                       60%
    Maximum EU funding:          120.000,00 EUR
    EU funding currently used:  [calculated value]
    EU funding remaining:       [calculated value]

The aim is that a user can understand the funding situation of a Priority without having to manually calculate values from individual Projects.

---

## Task 3 - Improve Placement and Hierarchy of Information

**Assigned to:** `[Name]`

Rework the layout so the relationship between the four levels is immediately understandable:

    Priority
       -> Regulation
          -> Funding Criterion
             -> Project

Currently the prototype uses progressive dropdowns. Continue improving the interface so that:

- Priority-level information appears close to the Priority selection
- Regulation totals appear with the selected Regulation
- Funding Criterion totals and rates appear with the selected Funding Criterion
- individual Project costs appear with the selected Project
- users can clearly see which information belongs to which hierarchy level
- important totals are visually easier to find than secondary information

Avoid making banks or bank reports a primary dashboard category. They provide source data, while the funding hierarchy remains the main structure of the application.

---

## Task 4 - Make Financial Information Easier to Understand

**Assigned to:** `[Name]`

Improve the presentation of the numbers so users can understand the current funding situation quickly.

Possible improvements include:

- consistent EUR formatting
- clearer spacing and section headings
- visually separating totals from individual values
- showing percentages next to the corresponding financial values
- highlighting remaining or available EU funding
- comparing available EU funding with funding already used

Charts should only be added when they make a specific financial relationship easier to understand.

Useful visualisations to investigate include:

### EU Funding Usage

A progress-style chart showing:

    EU funding used      vs.      EU funding remaining

### Funding Distribution

A bar chart or pie/donut chart showing how the selected Priority's project volume or EU funding is distributed between its Funding Criteria.

### Planned vs. Actual Funding

Once planned values are available, a bar chart comparing:

    Planned amount      vs.      Actual/current amount

Avoid adding charts purely for decoration. Every graph should answer a specific question a ministry user may have.

---

## Task 5 - Complete and Polish the Demo UI

**Assigned to:** `[Name]`

Prepare the current Streamlit interface so it can be demonstrated clearly to other team members and lecturers.

This includes:

- keeping the MASGZ-inspired red/white visual style
- ensuring the progressive dropdown hierarchy works without errors
- handling empty Funding Criteria/Project lists cleanly
- keeping terminology and formatting consistent
- reviewing labels and names
- testing several sample funding scenarios
- removing obvious temporary/debug output

The finished Phase 1 prototype should allow a user to navigate the hierarchy, inspect the important financial values and manually change the relevant inputs.

---
<br />
<br />
<br />

# Phase 2 - Calculations, Data Relationships and Data Input

Phase 2 begins once the basic dashboard and manual editing workflow are stable. The focus moves from primarily displaying/editing information to processing real data and modelling more complex funding relationships.

## Task 6 - Planned vs. Actual Funding Model

**Assigned to:** `[Name]`

Introduce separate planned and actual/current values.

The system should be able to compare:

- predicted number/value of Projects
- actual applications/current Project volume
- planned EU funding
- actual EU funding used
- planned Funding Criterion distribution
- actual Funding Criterion distribution

This is required to show where reality is deviating from the ministry's original funding plan.

---

## Task 7 - More Complete Funding Calculations

**Assigned to:** `[Name]`

Extend the financial model beyond simple totals.

This may include calculations for:

- EU contribution per Funding Criterion
- EU contribution per Project
- state contribution
- remaining EU budget
- effects of changing a Funding Criterion rate
- fixed versus adjustable funding rates
- checks that Priority-level EU restrictions are not exceeded

The exact calculation rules should be confirmed before implementing assumptions that could conflict with the real funding rules.

---

## Task 8 - Persistent Data Storage

**Assigned to:** `[Name]`

Move the current sample data out of `app.py` and make user changes persistent.

A simple first implementation may use JSON. A later implementation may use SQLite or another suitable database.

The project should increasingly separate:

    User Interface
        -> Application / calculation logic
        -> Stored data

---

## Task 9 - Bank Report / External Data Import

**Assigned to:** `[Name]`

Investigate and implement input of the reports received by the ministry.

The reports are expected to often be provided in Excel format, but their actual structure must be confirmed using representative files before building the final importer.

The import process should eventually:

1. read the incoming report,
2. identify the relevant Projects and financial values,
3. assign the information to the correct Funding Criteria, Regulations and Priorities,
4. update the dashboard totals automatically.

Banks themselves should remain secondary metadata unless the ministry explicitly requires bank-specific analysis.

---

## Task 10 - Funding Optimisation / Recommendations

**Assigned to:** `[Name]`

Once the funding rules and real data relationships are sufficiently understood, implement the optimisation component.

The aim is to determine suitable adjustable Funding Criterion rates that:

1. maximise the use of available EU funding,
2. minimise required state funding,
3. respect fixed Funding Criterion restrictions,
4. respect the maximum EU restriction at Priority level.

Machine learning is not required. This should be approached as an optimisation/minimisation/maximisation problem based on the applicable funding rules.

Conceptually:

    Current Projects / Applications
                 +
    Priority EU Restrictions
                 +
    Fixed Funding Rates
                 +
    Adjustable Funding Rates
                 |
                 v
            Optimisation
                 |
                 v
       Recommended Funding Rates

---

<br />
<br />
<br />
<br />
<br />

# Phase Overview

## Phase 1 - Dashboard Prototype

Focus: **What does the current funding situation look like, and can the user view and manually adjust it?**

Main work:

- editable categories, rates, Projects and costs
- Priority total
- EU funding available / used / remaining
- correct placement of financial information
- clearer presentation of numbers
- useful graphs and visualisations
- polished demo interface

## Phase 2 - Data and Financial Logic

Focus: **How can actual data and more complex funding relationships be processed automatically?**

Main work:

- planned vs. actual relationships
- more complete funding calculations
- persistent data storage
- external/bank report input
- automated updates
- optimisation and funding recommendations


---

# Overall Funding Process

## 1. EU funding is allocated

The EU allocates funding to the State of Brandenburg for a funding period. The EU defines restrictions for individual Priorities.

Example:

    Total project volume: 100.000 EUR
    EU restriction: 60%
    Maximum EU contribution: 60.000 EUR

## 2. The ministry creates a funding plan

At the beginning of the funding period, the ministry predicts how funding is likely to be distributed.

The prediction may consider:

- previous funding periods
- expected applications
- expected types of applicants
- estimated project costs
- relevant funding restrictions

Based on these predictions, the ministry creates and publishes a funding plan.

## 3. Actual applications differ from the prediction

The ministry cannot know exactly which Projects or types of applicants will actually request funding.

For example, it may predict a certain ratio between applications from private companies and non-profit organisations. The actual applications may be distributed very differently.

This creates a difference between the planned funding distribution and the actual funding situation.

## 4. Funding restrictions apply

Different restrictions exist at different levels.

### Priority level

The EU defines the maximum EU funding percentage.

### Funding Criterion level

The ministry defines funding rates based on the applicable rules and its funding plan. Some rates may be fixed while others may be adjustable.

Example:

    Private Companies
    Project costs: 1.000 EUR
    Funding rate: 50%
    EU contribution: 500 EUR

Suppose Non-Profit Organisations have project costs of 500 EUR.

The total Priority volume is:

    1.000 EUR + 500 EUR = 1.500 EUR

If the Priority's EU restriction is 60%:

    1.500 EUR x 60% = 900 EUR

A maximum of 900 EUR can therefore come from EU funds.

Private Companies receive:

    1.000 EUR x 50% = 500 EUR

This leaves:

    900 EUR - 500 EUR = 400 EUR

for the Non-Profit Organisations.

Their resulting rate would be:

    400 EUR / 500 EUR = 80%

This demonstrates why adjustable funding rates can help the ministry use the available EU funding efficiently.

## 5. Actual funding information is received

Banks provide regular reports to the ministry containing current funding information. The reports are expected to often be provided as Excel files.

The application should eventually import this information and associate it with the relevant Projects.

The core hierarchy remains:

    Priority
       -> Regulation
       -> Funding Criterion
       -> Project

## 6. The ministry monitors the funding period

The application should help the ministry understand:

- how much funding has been applied for,
- where the funding is being used,
- how actual applications compare with the original plan,
- how much EU funding has already been used,
- how much EU funding remains,
- where funding rates may need to be adjusted.

## 7. Funding rates can be adjusted

Where the applicable rules permit changes, the ministry can adjust funding rates during the funding period.

The application should eventually show the financial effect of these changes.

## 8. Optimisation

In later project phases, the application should be able to determine or suggest suitable adjustable funding rates.

Conceptually:

    Current Projects
            +
    EU Restrictions
            +
    Fixed Funding Rates
            +
    Adjustable Funding Rates
            |
            v
       Optimisation
            |
            v
    Recommended Funding Rates

The overall objective is:

**Maximise the use of available EU funding while minimising the amount of state funding required and respecting all applicable funding restrictions.**

---

# Development Phases

## Phase 1 - Prototype

- hierarchical user interface
- sample data
- manual input
- editable categories
- automatic totals
- basic funding overview

## Phase 2 - Data and Optimisation

- actual funding data
- planned vs. actual comparison
- more complete financial calculations
- optimisation logic
- funding recommendations

## Phase 3 - Integration and Improvements

- automatic bank-report import
- persistent data storage/database
- improved data visualisation
- validation and error handling
- additional ministry requirements
