# 02 Assessment: how good is what exists?

Assessment turns the discovery evidence into scored, prioritized findings, ready for the
**Day-30 gate**. It uses three instruments:

1. **Maturity scorecard** (`registers/maturity_scorecard.csv`): 35 capabilities across the seven
   pillars of the Databricks Well-Architected Lakehouse framework. Each capability is scored
   0–4 against the rubric below, with an `evidence_id`.
2. **Control testing** (`registers/control_register.csv`, `access_matrix.csv`): pass, fail or
   exception per control, run through WP-03 to WP-07 and WP-15.
3. **Findings report** ([findings_report_template.md](findings_report_template.md)): the
   narrative that goes to the sponsor.

The original Word assessment forms are in [`legacy/02_Platform_Assessment_Templates.docx`](../legacy/).
Use them for interviews or workshops where a printed form helps, then put the results into the registers.

## Scoring rubric (0–4)

| Score | Label | Meaning | Typical evidence |
|---|---|---|---|
| 0 | Absent | Not done, or not known | Nothing found; owner unaware |
| 1 | Ad hoc | Done by some teams, manually, inconsistently | Screenshots, tribal knowledge |
| 2 | Defined | Documented standard exists; partial adoption | Standard doc + partial inventory |
| 3 | Managed | Standard enforced (policy or CI) for new work; legacy exceptions tracked | Policy JSON, CI check, exception register |
| 4 | Optimized | Measured, monitored and improved continuously; owners act on signals | Dashboards, alerts tested, trend of improvement |

Rules:
- **No evidence means no score above 1.**
- Score what is true today, not what has been promised.
- `target_score` is set with the sponsor. Not every capability needs a 4.
- `priority`: p1 means it blocks safety, compliance or the next program milestone. p2 means it carries material cost or reliability risk. p3 means it improves efficiency.

## Severity guide for findings

| Severity | Definition | Response |
|---|---|---|
| Critical | Active exposure of sensitive data, production at imminent risk, or a regulatory breach | Escalate the same day through the incident process |
| High | Control missing on a tier0/1 asset, or material unexplained spend | Owner and date within 5 days; fix within 30 |
| Medium | Control partial; standard not enforced | Planned within the quarter |
| Low | Hygiene and documentation | Backlog |

## Heat map (generate for the report)

```sql
-- Run in a notebook after loading maturity_scorecard.csv into a table (or use pandas)
SELECT pillar, round(avg(current_score),1) AS current, round(avg(target_score),1) AS target,
       count_if(priority = 'p1') AS p1_items
FROM platform_kit.maturity_scorecard GROUP BY pillar ORDER BY target - current DESC;
```
