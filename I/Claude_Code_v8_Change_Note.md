# Change note: version 6 to version 8

This note replaces the version 7 change note. If you have already started on version 7, keep that work: everything in version 7 is still valid, and version 8 adds to it.

Use `docs/Final_Project_Documentation_v8.md` and `.pdf` from now on. If they are missing, stop and ask me. Where this note and the first brief disagree, follow this note. The "How to work" rules in the first brief still apply: report first, one phase at a time, and never delete data without asking me.

## Main decision

**The AI service gives all advice, not Django.** It has two components:

- **Prediction:** machine learning, for Computer Science only, and only when a model is approved.
- **Advice:** a rule-based expert system. It covers academic advice, workload advice, study-plan advice, field selection, and Pre-Engineering department selection.

Django checks permissions, collects the data, calls the AI service, stores the result, and shows it.

## What changed

| Topic | Version 6 | Version 8 |
|---|---|---|
| Academic and selection advice | Rules in Django | AI service |
| Workload | Django finds conflicts | AI service analyzes the load and suggests which courses to **keep, drop, or add** |
| Study plan | Django suggests it, CS only | AI service suggests it, **for CS, IT, and IS** |
| Course difficulty | None | Department head labels each course **easy, medium, or hard** |
| Add and drop period | None | Registrar enters the last day to add or drop |
| Use cases | 18 | 20 |
| Database | 37 tables | 38 tables |

## Database changes

Check these against Tables 4.9 to 4.16:

| Table | Change |
|---|---|
| `CourseLoadSuggestion` | New table: workload record, course offering, action (keep, drop, add), reason |
| `CurriculumCourse` | New field `difficulty_label` |
| `AcademicPeriod` | New field `add_drop_deadline` |
| `WorkloadRecord` | New fields `load_level` and `rule_version` |
| `AdviceRecord`, `SelectionAdvice` | New field `rule_version` |
| `StudyPlan` | New field `rule_version`, empty for a plan made by hand |

Rows that already exist have no difficulty label or deadline. Tell me how you will handle them before you write the migration. Do not invent labels.

## Numbers that moved

- **Use cases:** SUC-001 to SUC-009 are unchanged. SUC-010 is now Generate Advice, 011 history, 012 progress, 013 Request Workload Advice, 014 Request Study Plan Advice, 015 Manage Study Plan, 016 notifications, 017 academic schedule, 018 lecturer history, 019 curriculum, 020 lecturer assignment.
- **Requirements:** FR-01 to FR-32 are unchanged. AI model management is FR-29 to FR-33, academic advice FR-34 to FR-41, selection advice FR-42 to FR-49, history FR-50 to FR-54, progress, workload, and study plan FR-55 to FR-67, schedule FR-68 to FR-71, curriculum and assignment FR-72 to FR-78, notifications FR-79 and FR-80.

## Workload advice

The AI service looks for a course change when there are too many hard courses or too many credit hours. Check in this order:

1. The add and drop period is still open. If not, give study-time advice and suggest **no** course change.
2. Choose the hard course that delays later courses the least. A course that later courses require should normally be kept.
3. The replacement is easier, is offered in the same semester, and is in the student's curriculum.
4. The student has passed the replacement's prerequisites.
5. Total credit hours stay within the minimum and maximum.
6. The replacement's class and exam times do not overlap with the other courses.

If one option fails, try the next. If nothing works, suggest dropping only if the credit hours stay within the limit, or keeping the courses with a study plan.

Always show the reasons, when the dropped course can be taken again, and any delay to later courses. Use the example in Table 4.7 as a test case.

**The app never adds or drops a course.** It only suggests. Always show that the student must do it through university registration.

This advice is mostly used at the start of a semester, before any marks exist, so it must work without a prediction.

## Study plan

- **Request Study Plan Advice** calls the AI service. Near deadlines, hard courses, and courses at risk come first. Show the tasks that do not fit.
- **Manage Study Plan** does not call the AI service. The student can edit the plan, or make one by hand, even when the AI service is down.

## Rules for the AI service

- It does not connect to the database and stores no student data.
- It never receives a name, email, or student number.
- Advice comes from **rules, not from a trained model or a language model**. Do not describe it as learned from data anywhere in the app.
- Advice works without a trained prediction model, and for IT and IS students.
- Keep the rules in one readable file with a version number. Start with the examples in Table 4.6, marked as examples until lecturers have reviewed them.
- If no rule applies, return a referral to the lecturer or department.
- Each reason says whether it comes from an external factor, so that Django can hide it from lecturers when it is not shared.
- If the service is down, prediction and advice show a clear message and everything else keeps working.

**Proposal:** one endpoint, `POST /advise`, with `"type"` set to `academic`, `workload`, `study_plan`, or `selection`. Show me the contract before you build it. Example for workload, with fictional data:

```json
{ "type": "workload",
  "add_drop_open": true,
  "limits": { "min_credits": 12, "max_credits": 20, "max_hard_courses": 1 },
  "current": [
    { "code": "C1", "credits": 4, "difficulty": "hard", "required_by_later": true },
    { "code": "C2", "credits": 4, "difficulty": "hard", "required_by_later": false },
    { "code": "C3", "credits": 6, "difficulty": "medium", "required_by_later": false } ],
  "available": [
    { "code": "C4", "credits": 3, "difficulty": "easy", "prerequisites_passed": true, "overlaps": false } ] }

200 OK
{ "rule_version": "rules-0.1", "load_level": "too_heavy",
  "suggestions": [
    { "code": "C1", "action": "keep", "reasons": [ { "text": "A later course requires it.", "is_external": false } ] },
    { "code": "C2", "action": "drop", "reasons": [ { "text": "No later course requires it, and two hard courses are taken together.", "is_external": false } ] },
    { "code": "C3", "action": "keep", "reasons": [ { "text": "It does not add to the problem.", "is_external": false } ] },
    { "code": "C4", "action": "add", "reasons": [ { "text": "Its prerequisites are passed and the credit hours stay within the limits.", "is_external": false } ] } ] }
```

Django works out `add_drop_open`, `required_by_later`, `prerequisites_passed`, and `overlaps` from the database and sends them as facts. The AI service makes the decision.

## Settings

Keep these in Django settings, not in a SystemConfiguration table, and send them with the request when a rule needs them:

- pass mark
- minimum and maximum credit hours
- number of hard courses allowed in one semester
- deadline-crowding rule

Mark every value as a sample until I confirm it.

## Front end

- **Curriculum page:** add a difficulty column and field, as in Figure 4.12. Do not publish a curriculum version with a missing label.
- **Academic Periods page:** add the last day to add or drop.
- **Workload page:** a button to request advice, the findings, and one row for each course with the suggestion and reason.
- **Study Plan page:** a button to suggest a plan, and editing by hand. Show it to all three departments.

## Extra tests

- After the add and drop deadline, no response contains a drop or add suggestion.
- A course whose prerequisites are not passed is never suggested.
- A course that is not offered this semester is never suggested.
- Credit hours after the suggested change stay within the limits.
- No workload request changes `StudentCourse`.
- Two hard courses, one of them required by a later course: the other one is suggested for dropping.
- Advice, workload, and study plans work for IT and IS students and when no model is approved.
- The student can edit a study plan while the AI service is stopped.
- No request to the AI service contains a name, email, or student number, and a request without the secret key is refused.
- A lecturer cannot see a student's workload record or study plan.

## Do this first

1. Tell me what you have already built for advice, selection, workload, and study plans, and how you will move it.
2. Show me the changed phases and the migration plan. I suggest building the AI service with its advice component before the advice, workload, and selection phases.
3. Wait for my reply before changing code.
