# Service Operations Reporting: Dataverse + Power BI + DAX
 
A practice project that models a virtual services team's request data in **Microsoft Dataverse** and reports on it in **Power BI** with **DAX** measures.
 
## Why I built it
 
I built this to learn the Microsoft Power Platform data stack (Dataverse, Power Query, Power BI and DAX) on top of my experience with Domo, Tableau and SQL. The report is designed for an operations manager who needs to know whether the team is keeping up with client requests and which agents or teams need support.
 
**Note:** all data is synthetic, generated with a Python script for this project.
 
**AI assistance:** I built this in one day with help from an AI assistant (Claude). It generated the sample data, the Python helper scripts and the starting DAX formulas, walked me step by step through implementing the model in Dataverse, and helped me debug issues along the way, such as lookup import errors and choice values arriving as numbers in Power BI. I set up the Dataverse environment, solution and tables, imported the data, cleaned it in Power Query, built the Power BI model, measures and report pages, and wrote up the findings.
 
A project like this would normally take me several days with a new tool. Working with an AI assistant on debugging and step-by-step guidance made it faster to learn Dataverse and Power BI, and let me focus on understanding how each piece works.

**Report:** [See the dashboard](https://app.powerbi.com/groups/me/reports/226b04ac-c68a-4c91-9efc-a5f4cb58e00e/e5eae470d8cbaeb5d8b2?experience=power-bi)
 
## Business questions
 
1. How many requests are open, and how fast do we close them?
2. Which clients use the most of the team's hours?
3. Which agents and teams meet a 3-day service target?
4. Is satisfaction related to how quickly requests are closed?
 
## Dashboards
 
### Page 1: Service Operations Overview
![Service Operations Overview](./images/Dashboard1.png)
 
KPI cards (total requests, open requests, average satisfaction, average days to close), monthly request volume compared with the previous month, and total hours by client. Plan Tier and Request Type slicers filter every visual.
 
### Page 2: Agent Performance, 3-Day Service Target
![Agent Performance](./images/Dashboard2.png)
 
Agent scorecard with conditional formatting on % On Target (red below 70%, amber 70-85%, green 85% or more), average days to close by team, and a Team slicer.
 
## Key findings
 
| Metric | Result |
|---|---|
| Total requests (Jan-Nov 2026) | 300 |
| Closed requests | 214 |
| Open or in progress | 86 |
| Average days to close | 3.1 |
| Closed within 3 days | 65.9% |
| Average satisfaction (1-5) | 4.2 |
 
- **The team misses its 3-day target about a third of the time.** 65.9% of closed requests were resolved within 3 days, and no agent reached the 85% goal.
- **Billing and IT Support are the slowest teams.** Billing averages 3.6 days and IT Support 3.5 days to close, compared with 2.9 for Scheduling and 2.6 for HR.
- **Grace and Omar are the closest to target.** Grace (HR) closes requests in 1.9 days on average with 78.9% on target, and Omar (Scheduling) in 2.4 days with 76.7%.
- **Sam is the furthest from target.** Sam (IT Support) averages 4.1 days and 57.1% on target, which drives most of IT Support's delay.
- **Faster service goes with higher satisfaction.** The two fastest agents, Grace and Omar, also have the highest satisfaction scores (4.4 and 4.3).
- **Client workload is uneven.** Client E uses the most hours and Client A the fewest, so a few clients account for a large share of the team's time.
 
**Recommended next steps for a manager:** review Billing and IT Support workloads, pair Sam with Grace or Omar to share practices, and confirm whether 3 days is a realistic target for IT requests.
 
## Data model
 
Built in a Dataverse solution (`Service Ops`, publisher prefix `el_`):
 
| Table | Key columns | Rows |
|---|---|---|
| Client | Client Name, Industry (multi-select choice), Plan Tier (choice), Start Date, Monthly Hours Purchased | 15 |
| Agent | Agent Name, Team (choice), Hire Date | 8 |
| Service Request | Request Number (autonumber), Client (lookup), Agent (lookup), Request Type, Priority, Status (choices), Opened On, Closed On, Hours Spent, Satisfaction | 300 |
 
Client and Agent relate one-to-many to Service Request through lookup columns. In Power BI this forms a star schema, with a Date table related to `Opened On`.
 
## DAX measures
 
```DAX
-- Calculated column on Service Request
Days to Close =
IF('Service Request'[Status] = "Closed",
   DATEDIFF('Service Request'[Opened On], 'Service Request'[Closed On], DAY))
 
-- Measures
Total Requests       = COUNTROWS('Service Request')
Closed Requests      = CALCULATE([Total Requests], 'Service Request'[Status] = "Closed")
Open Requests        = CALCULATE([Total Requests], 'Service Request'[Status] <> "Closed")
Avg Days to Close    = AVERAGE('Service Request'[Days to Close])
Closed Within 3 Days = CALCULATE([Closed Requests], 'Service Request'[Days to Close] <= 3)
% On Target          = DIVIDE([Closed Within 3 Days], [Closed Requests])
Total Hours          = SUM('Service Request'[Hours Spent])
% of All Hours       = DIVIDE([Total Hours], CALCULATE([Total Hours], ALL(Client)))
Avg Satisfaction     = AVERAGE('Service Request'[Satisfaction])
Requests Prev Month  = CALCULATE([Total Requests], DATEADD('Date'[Date], -1, MONTH))
MoM Change %         = DIVIDE([Total Requests] - [Requests Prev Month], [Requests Prev Month])
```
 
## What I learned
 
- **Lookups store GUIDs, not names.** The CSV import into Dataverse rejected agent names in the lookup column, so I exported the Client and Agent tables and used an AI-generated Python script to replace names with each row's GUID before importing.
- **Choice columns store integers.** Power BI received values like `122150002` instead of labels, so I mapped them back to text with custom columns in Power Query. Multi-select choices behave differently from single-select ones in exports and reporting.
- **Calculated columns vs. measures.** Days to Close is computed once per row; the measures respond to every filter and slicer (filter context).
- **`ALL()` for share of total.** Removing the Client filter in the denominator gives each client's share of all hours, the DAX equivalent of a percent-of-total window function.
- **Solutions keep work organized.** Setting `Service Ops` as the preferred solution keeps new tables, columns and choices packaged together.
 
## Repository contents
 
| File | Purpose |
|---|---|
| `Dashboard1.png`, `Dashboard2.png` | Report screenshots |
| `generate_data.py` | Creates the synthetic CSVs (AI-generated) |
| `add_lookup_ids.py` | Replaces client and agent names with Dataverse GUIDs for import (AI-generated) |
| `clients.csv`, `agents.csv`, `service_requests.csv` | Sample data |
| `service-ops.pbix` | Power BI report |
 
## Tools
 
Microsoft Dataverse · Power Apps · Power Query · Power BI Desktop · DAX · Python
 
