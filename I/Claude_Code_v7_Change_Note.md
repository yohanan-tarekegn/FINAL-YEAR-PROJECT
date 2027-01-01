# Change note: version 6 to version 7

We have changed one main decision: **the AI model now gives the advice, not Django.** The rest of your version 6 plan stays the same. The "How to work" rules in the first brief still apply: report first, one phase at a time, and never delete data without asking me.

Use `docs/Final_Project_Documentation_v7.md` and `.pdf` from now on. If they are missing, stop and ask me. Where this note and the first brief disagree, follow this note.

## What changed

| Topic | Version 6 | Version 7 |
|---|---|---|
| Academic advice | Rules in Django | **Advice component of the AI service** |
| Field and Pre-Engineering department advice | Rules and match score in Django | **Advice component of the AI service** |
| FastAPI service | Prediction only | Two components: **prediction** (machine learning) and **advice** (rule-based expert system) |
| New use case | None | *Generate Advice* (SUC-010), done by the AI model |
| Database | 37 tables | The same 37 tables. New field `rule_version` in `AdviceRecord` and `SelectionAdvice` |

Workload analysis, progress, and study planning stay in Django.

## Numbers that moved

- Use cases: old SUC-010 to SUC-018 are now SUC-011 to SUC-019.
- Requirements: FR-01 to FR-32 are unchanged. AI model management is now FR-29 to FR-33, academic advice FR-34 to FR-41, selection advice FR-42 to FR-49, history FR-50 to FR-54, progress, workload, and study plan FR-55 to FR-63, schedule FR-64 to FR-67, curriculum and assignment FR-68 to FR-73, notifications FR-74 and FR-75.
- Data dictionary: now Tables 4.8 to 4.15. Update these numbers in comments, tests, and docs if you used them.

## How advice must work

1. Django checks the user, collects the student's data, external factors, latest risk indicators, and the curriculum rules or option criteria, and sends them to the AI service. It never sends a name, email, or student number.
2. The AI service matches the facts with its rules and returns the advice, the reasons, and the rule version.
3. Django stores the result and shows it to the student.

- The AI service does not connect to the database and stores no student data.
- The advice comes from **rules, not from a trained model or a language model**. Do not describe it as learned from data anywhere in the app.
- Advice must work **without a trained prediction model**. When there is no prediction, or the student is in IT or IS, use the student's data and the curriculum rules only.
- If no rule applies, return a referral to the lecturer or department.
- If the AI service is down, prediction and advice show a clear message, and the other functions keep working.
- Keep the rules in one readable file in the AI service, with a version number. Start with the examples in Table 4.6 and mark them as examples until we have reviewed them with lecturers.
- Each reason must say if it comes from an external factor, so that Django can hide it from lecturers when it is not shared.

**Proposal** for the contract. Show me your version before you build it:

```json
POST /advise
{ "type": "academic", "topic": "course_risk",
  "student": { "previous_gpa": 3.52, "total_credits": 19 },
  "risk": { "risk_class": "at_risk", "indicators": [ { "feature": "marks_share", "direction": "raises", "contribution": 0.22, "is_external": false } ] },
  "external_factors": [ { "category": "illness", "impact_level": 2 } ],
  "curriculum": { "missing_prerequisites": [] } }

200 OK
{ "rule_version": "rules-0.1",
  "advice": [ { "text": "Plan extra study sessions before the next assessment and speak with the course lecturer.",
                "reasons": [ { "text": "Your early marks are low in this course.", "is_external": false } ] } ] }
```

Selection advice uses the same endpoint with `"type": "selection"`, the stage, results, interests, strengths, weaknesses, and option criteria. It returns the options in order with `match_score` and reasons for and against.

## Settings

Keep the pass mark, workload credit limit, and deadline-crowding rule in Django settings instead of a SystemConfiguration table. Send the pass mark to the AI service with the request when a rule needs it.

## Extra tests

- Advice works when no prediction model is approved.
- An IT or IS student gets advice but no prediction.
- A lecturer's response hides the text and reason of any advice based on a factor that is not shared.
- A request to the AI service without the secret key is refused.
- No request to the AI service contains a name, email, or student number.
- Every stored piece of advice has a `rule_version`.

## Do this first

1. Tell me whether you have already built any advice or selection logic in Django, and how you will move it.
2. Show me the changed phases. I suggest building the AI service with its advice component before the selection advice and academic advice phases.
3. Wait for my reply before changing code.
