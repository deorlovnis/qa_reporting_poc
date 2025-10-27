# QA Reporting PoC

## Core Assumption to be Tested

The 2-3 hours of manual effort spent by QA specialists on monthly reporting is primarily consumed by:

1. Unstructured sentiment analysis of Zendesk tickets to find trends
2. Manually cross-referencing and mapping those tickets to Jira issues and Zephyr test cases

## Critical Steps

### Step 1: Baseline Data Gathering (Quantitative)

**Goal**: To establish a high-level quantitative baseline for the entire reporting process across different teams.

**Action**: Analyze the Jira tickets QAs create for their reports (as mentioned in the original proposal).

**Result (Deliverable)**: A simple spreadsheet showing:

| Column | Description |
|--------|-------------|
| Team   | Team name |
| QA_Specialist | Specialist name |
| Jira_Ticket_Start_Date | Start date |
| Jira_Ticket_Completion_Date | Completion date |
| Total_Report_Time (Hours) | Total hours spent |

**Analysis**: Identify the 2-3 teams/specialists who consistently take the longest to complete their reports. These will be the primary candidates for observation.

### Step 2: Process Observation (Qualitative)

**Goal**: To qualitatively understand the why behind the time measured in Step 1.

**Action**: Conduct 1-hour "shadowing sessions" with the 2-3 specialists identified in Step 1.

**Method**: Ask them to share their screen and create their report, narrating their process out loud.

**Result (Deliverable)**: A set of interview notes that breaks down the process. The observer will use a stopwatch to time the "blocks" of work:

- **Time_Data_Exporting** (e.g., pulling CSVs from Zendesk/Jira)
- **Time_Text_Analysis** (e.g., reading tickets, finding trends)
- **Time_Cross-Mapping** (e.g., "Find this Zendesk ID in Jira...")
- **Time_Data-Entry_&_Chart_Creation** (e.g., formatting the report/slides)

### Step 3: Assumption Validation (PoC Go/No-Go)

**Goal**: To formally accept or reject the core assumption and provide a "Go/No-Go" decision for the AI agent PoC.

**Result (Metric)**: A final summary that answers:

- **Is the assumption TRUE?** Yes/No.

- **Evidence**: "Based on our observation, QA specialists spend an average of X% of their time on Text Analysis and Y% on Cross-Mapping. This combined (X+Y)% accounts for the majority of the reporting effort."

- **Recommendation**:
  - **"Go"**: The assumption is validated. The AI agent PoC is feasible and targets the correct problem. Proceed with the RAG and Agent plans.
  - **"No-Go / Pivot"**: The assumption is false. "Specialists actually spend 80% of their time manually creating charts in Looker." The PoC must be redesigned to solve this different problem.
