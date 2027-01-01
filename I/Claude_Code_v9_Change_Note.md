# Change note: version 6 to version 9

This note replaces the version 7 and version 8 change notes. It covers everything since version 6.

If you already started on version 8, keep that work except for these points:

- **Remove lecturer assignment** by the department head. The registrar's class timetable now links lecturers to courses.
- **Change external factors** to one tick list with one level from 0 to 3.
- **Use the ten prediction inputs** listed below.
- **Add** past entry points, the match score, and resting time in the study plan.

Use `docs/Final_Project_Documentation_v9.md` and `.pdf` from now on. If they are missing, stop and ask me. Where this note and the first brief disagree, follow this note. The "How to work" rules in the first brief still apply: report first, one phase at a time, and never delete data without asking me.

## Main decision

**The AI service gives all advice, not Django.** It has two components:

- **Prediction:** machine learning, for Computer Science only, and only when a model is approved.
- **Advice:** a rule-based expert system. It covers academic advice, workload advice, study-plan advice, field selection, and Pre-Engineering department selection.

Django checks permissions, collects the data, calls the AI service, stores the result, and shows it.

## What changed

| Topic | Version 6 | Version 9 |
|---|---|---|
| Academic and selection advice | Rules in Django | AI service |
| Workload | Django finds conflicts | AI service analyzes the load and suggests which courses to **keep, drop, or add** |
| Study plan | Django suggests it, CS only | AI service suggests it, **for CS, IT, and IS** |
| Course difficulty | None | Department head labels each course **easy, medium, or hard** |
| Add and drop period | None | Registrar enters the last day to add or drop |
| Lecturer of a course | Assigned in the app | Comes from the registrar's published class timetable |
| External factors | One row for each category with its own level | One statement: ticked categories and **one** level, 0 to 3 |
| Prediction inputs | Loosely listed | Ten fixed inputs (Table 4.4) |
| Selection advice | Ordered options | Match score, and a **separate** entry point estimate |
| Past entry points | None | Registrar provides them |
| Use cases | 18 | 20 |
| Database | 37 tables | 40 tables |

## Database changes

Check these against Tables 4.11 to 4.18:

| Table | Change |
|---|---|
| `CourseLoadSuggestion` | New table: workload record, course offering, action (keep, drop, add), reason |
| `CurriculumCourse` | New field `difficulty_label` |
| `AcademicPeriod` | New field `add_drop_deadline` |
| `WorkloadRecord` | New fields `load_level`, `rule_version`, and `busiest_week_items` |
| `AdviceRecord`, `SelectionAdvice` | New field `rule_version` |
| `StudyPlan` | New fields `rule_version` (empty for a plan made by hand) and `resting_hours` |
| `LecturerAssignment` | `assigned_by` and `assigned_at` removed, `linked_at` added. Rows are created when a timetable is published |
| `StudentCourse` | New fields `study_hours_range` and `attendance_range`. `attempt_number` is counted by the app |
| `ExternalFactor` | `category` removed; `impact_level` is now 0 to 3 |
| `ExternalFactorCategory` | New table: one row for each ticked category |
| `ModelVersion` | `uses_external_factors` replaced by `feature_set`: records-only or full |
| `EntryPoint` | New table: option, registrar, year, points, maximum points, measurement |
| `SelectionOption` | New field `required_stream` |
| `SelectionRequest` | New fields `stream` and `student_points` |
| `SelectionAdvice` | New fields `entry_estimate_low`, `entry_estimate_high`, `entry_result` |

Rows that already exist have no difficulty label or deadline. Tell me how you will handle them before you write the migration. Do not invent labels. Old external factor rows with several levels also need a rule; propose one, for example keeping the highest level.

## Numbers that moved

- **Use cases:** SUC-001 to SUC-009 are unchanged. SUC-010 Generate Advice, 011 history, 012 progress, 013 Request Workload Advice, 014 Request Study Plan Advice, 015 Manage Study Plan, 016 notifications, 017 academic schedule, **018 past entry points**, 019 lecturer history, 020 curriculum. Assign Lecturers to Courses no longer exists.
- **Requirements:** accounts FR-01 to FR-08, data entry FR-09 to FR-17, prediction FR-18 to FR-30, AI model management FR-31 to FR-35, academic advice FR-36 to FR-43, selection advice FR-44 to FR-54, history FR-55 to FR-59, progress, workload, and study plan FR-60 to FR-72, schedule FR-73 to FR-77, past entry points FR-78 to FR-80, curriculum FR-81 to FR-86, notifications FR-87 and FR-88. Update any FR number in code comments or tests.

## Prediction inputs

A course is **at risk** when the final grade is below C (C-, D, Fx, F). Keep this in settings, because the department still has to confirm it.

| No. | Input | Where it comes from |
|---:|---|---|
| 1 | Marks so far, % of the marks available | Calculated |
| 2 | Share of the course already marked, % | Calculated |
| 3 | CGPA before the semester | Stored results |
| 4 | Course difficulty, 1 to 3 | Department label |
| 5 | Attempt number | Counted from history; ask "This is your 2nd attempt, correct?" |
| 6 | Total credit hours | Calculated |
| 7 | Busiest week | Most assignments, projects, tests, and exams due in any 7 days, over all courses |
| 8 | Weekly study hours | Student picks: 0-2, 3-5, 6-10, more than 10 |
| 9 | Class attendance | Student picks: below 50%, 50-74%, 75-89%, 90% and above |
| 10 | External factors level | Student picks: 0 none, 1 a little, 2 a lot, 3 very serious |

- The **records-only** model uses inputs 1 to 6. The **full** model uses all ten. The approved `ModelVersion` says which one is active.
- When the records-only model is active, tell the student that inputs 7 to 10 did not affect the estimate.
- The semester GPA model uses the averages over the courses plus the number of hard courses.
- Never send or use name, student number, sex, or place of origin. The final exam mark is never an input.
- Only the **level** of external factors goes to the prediction. The ticked categories go to the advice component only.
- No model is trained yet. Do not show invented predictions as real ones.

## Lecturers and course offerings

- The class timetable has a lecturer for each course and section. Lecturer accounts are created during setup.
- Publishing the timetable creates the `CourseOffering` and `LecturerAssignment` rows. Publishing a corrected timetable updates them, and a removed lecturer loses access.
- An unknown lecturer in an uploaded timetable is an error row. Nothing is published until it is corrected.
- Delete the Lecturer Assignment page, its menu item, and its endpoint.

## Selection advice

Give two results and never mix them into one number.

**1. Match score** (does the option suit the student?)

`match = 50% results + 30% interests + 20% strengths - 10 points if a stated weakness is important for the option`

- Results: weighted average of the option's subjects, on a scale of 100.
- Interests: share of the student's interests that belong to the option.
- Strengths: share of the option's main strengths that the student has.
- Grade 12 and first semester together: 50/50. Second and first semester together: 60/40.
- Up to three interests, three strengths, and three weaknesses from one shared topic list.
- Leave out options that are not open to the student's stream. Show a score below 0 as 0.
- Call it "match", never "chance of admission". Keep all weights in settings.

**2. Entry point estimate** (is the student likely to have enough points?)

- Weighted average of the last three comparable years, weights 1, 2, 3, with the newest year highest.
- Range = estimate plus or minus the largest change between two consecutive years.
- Result: above, within, or below the range.
- Use only years with the same `measurement` and maximum points as the student's points.
- Fewer than three comparable years: show the past points and **no** estimate (`not estimated`).
- This is not machine learning. Label it as an estimate that does not promise admission.

Use Tables 4.8 and 4.9 as test cases. They are fictional. Do not ship invented entry points or subject weights as real data; I will get the real ones later.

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

- **Request Study Plan Advice** calls the AI service. Near deadlines, hard courses, and courses at risk come first. Keep the student's resting time free and warn when it is short. Resting time is never a prediction input. Show the tasks that do not fit.
- **Manage Study Plan** does not call the AI service. The student can edit the plan, or make one by hand, even when the AI service is down.

## Rules for the AI service

- Follow Figure 4.6 for its parts: feature preparation, classification, regression, explainable AI, rule engine, and selection calculator. Django checks the early warning threshold and stores the history.
- The prediction and advice components never call each other. Django sends the latest risk indicators with an advice request.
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
- at-risk grade limit
- match weights, weakness deduction, and entry point weights
- resting time below which a warning is shown

Mark every value as a sample until I confirm it.

## Front end

- **Curriculum page:** add a difficulty column and field, as in Figure 4.13. There is no lecturer column. Do not publish a curriculum version with a missing label.
- **My Academic Data page:** pick lists for study hours and attendance, a tick list for external factors with one level, and the attempt number to confirm.
- **Class Timetable page:** a lecturer column.
- **Past Entry Points page (registrar, new):** year, points, maximum points, and measurement for each option, by form or upload.
- **Selection Advice page:** the match score and the entry point result side by side, each with its reasons.
- **Academic Periods page:** add the last day to add or drop.
- **Workload page:** a button to request advice, the findings, and one row for each course with the suggestion and reason.
- **Study Plan page:** a button to suggest a plan, and editing by hand. Show it to all three departments.

## Extra tests

- The examples in Tables 4.8 and 4.9 give 76.5% and 48.3%, and 3.11 to 3.31 and 3.42 to 3.52.
- Two comparable years give no estimate. A year with another measurement is ignored.
- A lecturer sees only the sections under their name in the published timetable, and loses access when a new timetable removes them.
- The department head has no endpoint that assigns lecturers.
- A repeated course gets the correct attempt number.
- Seven items due in one week are counted over all courses, not for one course.
- A prediction request contains the level of external factors but no categories.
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

1. Tell me what you have already built for external factors, lecturer assignment, advice, selection, workload, and study plans, and how you will move it.
2. Show me the changed phases and the migration plan. I suggest building the AI service with its advice component before the advice, workload, and selection phases.
3. Wait for my reply before changing code.
