# CHAPTER ONE: INTRODUCTION

## 1.1 Background of the Study

Higher education institutions maintain academic information throughout a student's university experience, including profiles, programme and course registrations, assessment results, semester grades, cumulative grade point averages (CGPA), and curriculum requirements. These records document academic progress and provide a basis for advising, course planning, and institutional decisions.

Traditional academic information systems primarily store records and generate reports. Educational Data Mining (EDM) and Learning Analytics extend this use by examining educational data to identify patterns and support decisions. Machine-learning methods have been investigated for predicting academic outcomes and identifying students who may need support. Reviews identify previous academic performance, assessment results, and student engagement as commonly studied predictors, while emphasizing that model usefulness depends on data quality and context (Ersozlu et al., 2024; Almalawi et al., 2024).

Different academic-support tasks require different methods. Machine learning may estimate a likely academic outcome from suitable historical data; rule-based procedures can check prerequisites, credit limits, and programme eligibility; workload analysis can identify assessment overlaps and timetable conflicts. Advising tools can present these results to students and authorized staff. Formal academic rules should not be replaced by predictive models.

Ethiopian research demonstrates that educational data analysis and technology-supported advising have already been studied locally. Getachew (2020) developed an academic performance prediction model, in a Hawassa University thesis, using data from Hawassa College of Teacher Education, while Tsegab (2017) developed a dialogue-based advising system for Ethiopian public universities. The present project builds on this research by designing an integrated platform for selected academic intelligence functions and staged field-selection guidance in the defined institutional context.

The **AI-Powered Academic Intelligence & Student Performance Prediction System** is intended for Hawassa University, Institute of Technology, Faculty of Informatics. Its main departmental scope covers Computer Science (CS), Information Technology (IT), and Information Systems (IS). The data model will support shared courses where equivalence is confirmed through official curriculum information. Student registrations and results will remain linked to the relevant student, course offering, programme, and academic period.

The project also addresses two separate selection stages. Stage One provides guidance to all eligible students participating in the university-wide field-selection process. Stage Two applies only to students who selected Pre-Engineering and must choose a specific Engineering programme. Available fields, programme options, eligibility rules, timing, and academic inputs must be verified against the applicable university policy. Both stages provide advice only and do not replace official placement decisions.

The rest of this document is organized as follows. Chapter Two describes the existing system and introduces the proposed system. Chapter Three presents the system analysis, requirements, and system models. Chapter Four presents the system architecture and design. Chapter Five gives the conclusion and recommendations.

## 1.2 Problem Statement

**Current process and inefficiencies.** Students must choose fields and courses, manage semester workloads, and respond to academic difficulties, but grades, registrations, assessment results, and curriculum information may be held in different records or systems. Final grades describe completed outcomes and may not reveal emerging difficulties early enough for support, and credit hours alone do not show overlapping assignments, examinations, or repeated courses. In the preliminary student questionnaire (Section 1.7), 11 of 14 usable respondents reported academic difficulties at least sometimes, 13 of 14 sometimes or frequently struggled when assignments or exam preparation overlapped, and 5 had not received academic advice. These responses are preliminary and do not represent the whole university.

**Impact of the problem.** The problem affects students, who must make academic decisions with limited consolidated information, and advisors, lecturers, and department heads, who need reliable information to guide students. Existing solutions do not fully solve it: traditional academic information systems mainly store records and generate reports, prediction models developed elsewhere need context-specific validation (Ersozlu et al., 2024; Almalawi et al., 2024), and Ethiopian studies have examined individual functions such as performance prediction (Getachew, 2020) and dialogue-based advising (Tsegab, 2017) rather than an integrated system.

**Proposed computer science solution.** This project addresses the need by designing a web-based platform that combines verified academic information, explainable prediction where adequate data exist, workload analysis, rule-based guidance, advising support, and staged field-selection assistance. It is intended to complement existing university systems and personnel, not replace official records or academic authority.

## 1.3 Objectives of the Project

### 1.3.1 General Objective

To design and implement an AI-powered web-based academic intelligence and student performance prediction system that supports academic monitoring, explainable performance prediction, workload analysis, academic advising, and staged academic field and programme selection guidance at Hawassa University, with full advanced feature coverage for Computer Science and selected academic support services for Information Technology and Information Systems.

### 1.3.2 Specific Objectives

The specific objectives are to:

1. Review relevant research on academic information systems, educational data mining, performance prediction, and technology-supported advising.
2. Investigate academic information, advising, course-selection, placement-guidance, and performance-monitoring practices relevant to the intended users.
3. Identify functional and non-functional requirements through consultation with students and authorized university personnel.
4. Design a centralized academic data structure for students, departments, programmes, courses, curricula, registrations, assessments, results, and academic periods, including verified shared courses.
5. Design the overall system architecture and role-based user interface prototypes.
6. Provide role-based access to academic information and system functions.
7. Support academic profiles and progress monitoring for CS, IT, and IS students.
8. Define and evaluate separate CS prediction tasks: course-level outcome or risk estimation for a registered course, and semester-level performance estimation. Targets, input variables, and prediction times will be defined to prevent data leakage.
9. Provide CS workload analysis using available course, assessment, timetable, and examination information.
10. Support academic advising through relevant records, verified rules, explanations, and recommendations for human review.
11. Provide Stage One guidance for all eligible university-wide field-selection participants and Stage Two guidance only for eligible students who selected Pre-Engineering, using verified placement policies.
12. Provide editable, personalized study-planning support for CS students.
13. Provide role-appropriate dashboards, reports, and notifications.
14. Implement the frontend, backend, database, and prediction components, and integrate them through defined interfaces.
15. Perform unit, integration, system, security, and user acceptance testing, and evaluate predictive functions using suitable procedures where authorized data permit.

## 1.4 Scope and Limitations

### 1.4.1 Scope

The project covers a responsive web application for the following users and academic processes.

**A. University-wide field-selection guidance:** All eligible students participating in the university-wide selection process may review the fields available in the relevant placement cycle. Guidance will consider student preferences, interests, academic strengths, and verified eligibility criteria. It will not determine or guarantee official placement.

**B. Pre-Engineering programme-selection guidance:** Students who selected Pre-Engineering and are required to choose a specific Engineering programme may review only the options officially available to their cohort. Programme lists, timing, and eligibility rules must be verified from current university documents.

**C. Faculty of Informatics academic support:**
- **Computer Science:** Academic profiles and records, progress monitoring, course-level and semester-level prediction where validated data exist, workload analysis, advising support, personalized study planning, reporting, and notifications.
- **Information Technology:** Student profiles, shared course information, performance records, basic progress monitoring, and limited guidance based on verified programme requirements.
- **Information Systems:** Student profiles, shared course information, performance records, basic progress monitoring, and limited guidance based on verified programme requirements.

Advanced prediction, workload analytics, and personalized study planning are initially focused on CS. Extension to IT or IS requires adequate historical data, separate validation, and approval.

**D. Main functions:** Authentication and role-based authorization; student and academic-structure management; authorized registration, assessment, and result handling; progress monitoring; prediction and early-warning support within the validated CS scope; workload analysis; rule-based prerequisite and programme checks; advising; staged selection guidance; study planning; reporting; notifications; and audit records.

**E. Data and integration:** Only lawfully authorized academic information will be used. Data may be entered or imported from approved files. Direct integration with university systems depends on institutional authorization and technical access. Course equivalence must be confirmed using official codes, credit values, syllabi, or approved curriculum records.

**F. Platform:** The project covers a browser-based web application. Native Android and iOS applications and unrelated university services are outside the scope.

### 1.4.2 Limitations

The project is subject to these limitations:

1. **Historical data:** Prediction quality depends on access to complete, relevant, authorized academic records. Without suitable data, real-world predictive performance cannot be claimed.
2. **Departmental coverage:** Advanced machine-learning prediction initially focuses on CS; IT and IS require separate data and validation.
3. **Placement-policy dependency:** Selection guidance depends on current, verified university fields, programme options, eligibility rules, and timing.
4. **Decision authority:** The system cannot assign students to programmes, change grades, approve exceptions, or make binding academic decisions.
5. **Institutional integration:** Real-time integration may require access and technical cooperation; approved imports may be used where direct integration is unavailable.
6. **Data quality:** Missing, inconsistent, or outdated records may affect reports, rule checks, workload analysis, and predictions.
7. **Project resources:** Time, stakeholder access, computing resources, and team capacity may limit advanced functionality and evaluation.
8. **Excluded services:** Financial aid, health records, accommodation, library circulation, payroll, and unrelated administrative functions are excluded.
9. **No lecturer blame or ranking:** The system will not infer lecturer causation or rank lecturers solely from student outcomes.
10. **No guaranteed outcomes:** Predictions and recommendations do not guarantee grades, placement, or degree completion. Stage Two guidance is restricted to students who selected Pre-Engineering.

Any material scope change will be documented and agreed with the supervisor and relevant stakeholders.

## 1.5 Significance of the Project

The proposed system may benefit the following stakeholders:

- **Students:** Access to structured field and programme information, personal academic records, progress monitoring, and—within the CS scope—performance indicators, workload analysis, advising, and study-planning support. Having this information in one place may reduce the effort of gathering it separately and may help students notice difficulties and overlapping workloads earlier.
- **Academic advisors:** Organized student information and explainable indicators to support consultations while preserving professional judgment. Consolidated records may reduce the effort of collecting information before consultations.
- **Lecturers and instructors:** Authorized access to relevant course and assessment information for reviewing academic patterns.
- **Department heads and programme coordinators:** Summarized reports that may support academic monitoring and planning without implying unsupported causal conclusions.
- **Faculty and university management:** Consolidated information for evidence-informed academic monitoring and communication of verified programme information.
- **The university:** A design foundation for integrating academic information with learning analytics, early-warning support, advising, and student guidance.
- **Academic community and future researchers and developers:** A documented reference for context-specific work on educational data mining, explainable prediction, workload analysis, advising, and programme-selection guidance.

These benefits are expected rather than measured. The project does not claim quantified time or cost savings; any efficiency gains will be assessed through testing and user feedback.

## 1.6 Feasibility of the Project

**Technical feasibility.** The proposed system is technically feasible using established web and data technologies. React will provide the frontend; Python, Django, and Django REST Framework will provide the backend and APIs; and Supabase will provide managed PostgreSQL storage. pandas, NumPy, and scikit-learn will support data preparation and candidate prediction models where suitable academic records are available. The tools are summarized in Section 1.7.

The principal technical risks are access to historical data, data quality, institutional integration permissions, and verification of academic and placement rules. Controlled imports, data profiling, and staged development will help manage these risks. Prediction models will use suitable data separation and class-wise evaluation rather than relying only on overall accuracy.

**Economic feasibility.** The proposed system is expected to be economically feasible for a final-year project because its planned software stack consists primarily of open-source technologies. Development can be carried out using available computers and free development tools. The largest practical costs are expected to relate to internet access, transportation for data collection, printing and documentation, and any hosting or deployment resources not provided by the university.

The preliminary cost categories are shown below. Actual amounts will be completed using current local prices, quotations, and the resources already available to the project team. No unverified prices are presented as confirmed project costs.

**Table 1.1: Preliminary cost categories**

| No. | Cost item | Basis for estimation | Estimated cost (ETB) |
|---:|---|---|---:|
| 1 | Internet and communication | Data collection, research, development, and collaboration | To be quoted |
| 2 | Transportation | Visits to relevant university offices and participants, where required | To be estimated |
| 3 | Printing and photocopying | Questionnaires, draft reports, and final documentation | To be quoted |
| 4 | Binding and final documentation | Required printed copies, if applicable | To be quoted |
| 5 | Hosting or deployment | Only if university-provided infrastructure is unavailable | To be quoted |
| 6 | Contingency | Reasonable allowance based on the confirmed subtotal | To be calculated |
|  | **Total** | **Sum of confirmed costs** | **To be calculated** |

No commercial software license is assumed in the proposed stack. Existing computers and university infrastructure will be used where available. The budget should be finalized after confirming which resources the university and project team can provide.

**Operational feasibility.** The system is operationally feasible if its functions reflect approved academic procedures and user responsibilities. Students will view their own records and guidance; advisors and authorized staff will review permitted information; administrators will maintain accounts and configurations within their assigned permissions. Successful use depends on stakeholder cooperation to verify curricula, academic rules, placement policies, and data access. Role-based access, data minimization, clear explanations, and user guidance will support responsible operation.

**Schedule feasibility.** The project can be developed within the academic project period through an iterative process covering requirements investigation, analysis and design, implementation, testing, and documentation. The indicative 16-week plan is shown as a Gantt chart in Section 1.7 and will be adjusted to the university calendar, supervisor feedback, and availability of data.

## 1.7 Methodology and Work Plan

**Software process model.** The project will follow an iterative and incremental software development model, supported by object-oriented analysis and design. This model is selected for the following reasons:

- The system contains several related modules, which can be developed and reviewed one increment at a time.
- Requirements may need refinement after discussions with students and university personnel. The preliminary questionnaire did not include Information Systems students or academic staff, and interviews and document analysis are still to be carried out. A sequential plan-driven model such as Waterfall assumes that requirements are fixed before design begins, which would make later corrections more costly.
- Some features depend on data availability and verification of academic and placement rules (Section 1.4.2). Iterations allow dependent modules to be adjusted without stopping the rest of the work.
- Each iteration produces a reviewable part of the system that can be checked with the supervisor and stakeholders.

Analysis will use functional and non-functional requirements and use case, sequence, activity, and class models; design will cover the architecture, database, and role-based interfaces. Implementation will proceed in increments: authentication, academic structure, and the database first; then records and progress monitoring; then selection guidance; then workload analysis, advising, study planning, and prediction where adequate data exist; and finally reporting and notifications. Each increment will be checked through unit, integration, system, security, and user acceptance testing, and prediction models will be evaluated on held-out data. Deployment depends on the required approvals.

**Data collection methods.** Primary and secondary data are used to understand current practices and identify requirements.

- **Questionnaire:** An online student questionnaire examined academic challenges, workload, advising, study planning, and expected system functions. An initial response set was analyzed descriptively; its limitations are stated below.
- **Interviews:** Semi-structured interviews with advisors, lecturers, department representatives, and authorized personnel will examine advising, monitoring, assessment, placement guidance, reporting, and academic rules.
- **Document analysis:** Approved curricula, course descriptions, prerequisites, regulations, placement guidelines, sample reports, and authorized academic records will be reviewed to identify data and rule requirements.
- **Observation:** Relevant procedures may be observed where permission is granted and without interfering with official activities.

The preliminary questionnaire was conducted from 11 to 13 December 2026. Of 15 submitted rows, 14 usable responses were summarized and one substantially incomplete response was excluded. The questionnaire is given in the Appendix. Respondents included 13 Computer Science students and one Information Technology student; 13 were fourth-year and one was second-year. No Information Systems response was received.

The main findings from the 14 usable responses are summarized below.

**Table 1.2: Summary of preliminary questionnaire findings**

| Area | Main findings |
|---|---|
| Academic difficulties | 11/14 reported difficulties at least sometimes; the most selected challenges were understanding certain courses (6) and managing study time (4). |
| Overlapping activities | 13/14 sometimes or frequently struggled when assignments or exam preparation overlapped. |
| Advising | 9 had received academic advice; 5 had not. Of 13 answers about access, 5 had never used the service and 2 described access as difficult. |
| Expected functions | Early warnings and progress monitoring: 10 selections each; prediction, workload analysis, and personalized planning: 9 each. |
| Usefulness | 10 rated personalized planning useful or very useful; 9 did so for performance prediction. |
| Explainability and trust | 13 considered prediction explanations useful or very important; 8 would trust an explained recommendation reviewed by an advisor and 6 selected “Maybe.” |
| Early intervention | 12 agreed or strongly agreed that intelligent support could help identify academic problems earlier. |

The findings are preliminary, not representative of Hawassa University or the Faculty of Informatics. The sample is concentrated in CS and fourth-year students and includes no IS students. Further consultation with all target departments and academic staff is needed. The questionnaire informed initial problem exploration and requirements priorities; it does not replace interviews, document analysis, or verification of official procedures. Responses were summarized using descriptive counts, while interview and observation findings will be organized thematically.

**Tools and technologies.** The development tools, languages, frameworks, and database engine are summarized below. Development requires a computer capable of running these tools, a stable internet connection, and storage for source code and approved backups; a dedicated GPU is not assumed because the initial models can be trained on a CPU.

**Table 1.3: Tools and technologies**

| Category | Proposed environment |
|---|---|
| Operating system | Linux or another supported development operating system |
| Backend language and framework | Python with Django |
| API framework | Django REST Framework |
| Frontend | React with Vite, JavaScript, HTML, and CSS |
| Database platform | Supabase (managed PostgreSQL) |
| Data analysis | pandas and NumPy |
| Machine learning | scikit-learn |
| Visualization | Chart.js |
| Code editor/IDE | A suitable Python and JavaScript development editor |
| Version control | Git and GitHub |
| Modeling tools | diagrams.net and UML-compatible modeling tools |
| Testing tools | Django test framework and suitable frontend testing tools |
| Frontend hosting | Vercel |
| Backend hosting | Render |

**Schedule and milestones.** The indicative 16-week plan is shown below as a chart (columns 1–16 are weeks) and as a list of milestones. Both are plans, to be adjusted to the university calendar, supervisor feedback, and data availability.

**Table 1.4: Project schedule (Gantt chart)**

| No. | Activity | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 | W13 | W14 | W15 | W16 |
|---:|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | Review literature, project guidelines, and existing systems | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2 | Prepare questionnaires and interview guides; collect requirements |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 3 | Analyze current processes, academic rules, selection information, and data availability |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |  |
| 4 | Specify functional and non-functional requirements |  |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |
| 5 | Design system architecture, database, UML models, and interface prototypes |  |  |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |
| 6 | Implement authentication, roles, and academic structure management |  |  |  |  |  |  | ■ | ■ |  |  |  |  |  |  |  |  |
| 7 | Implement student profiles, academic records, and progress monitoring |  |  |  |  |  |  |  | ■ | ■ |  |  |  |  |  |  |  |
| 8 | Implement field/programme guidance and verified rule checks |  |  |  |  |  |  |  |  | ■ | ■ |  |  |  |  |  |  |
| 9 | Implement CS workload analysis, advising support, and study planning |  |  |  |  |  |  |  |  |  | ■ | ■ | ■ |  |  |  |  |
| 10 | Prepare data and develop/evaluate the CS prediction component (subject to data availability) |  |  |  |  |  |  |  |  |  |  | ■ | ■ | ■ |  |  |  |
| 11 | Integrate modules; implement reports and notifications |  |  |  |  |  |  |  |  |  |  |  |  | ■ | ■ |  |  |
| 12 | Conduct testing, collect user feedback, and refine the system |  |  |  |  |  |  |  |  |  |  |  |  |  | ■ | ■ |  |
| 13 | Finalize documentation, deployment preparation, and presentation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ■ |

**Table 1.5: Project milestones**

| No. | Milestone | Target week |
|---:|---|---|
| 1 | Requirements specified | End of Week 5 |
| 2 | System design completed (architecture, database, UML models, interface prototypes) | End of Week 6 |
| 3 | Authentication, roles, academic structure, student profiles, records, and progress monitoring implemented | End of Week 9 |
| 4 | Field/programme guidance and verified rule checks implemented | End of Week 10 |
| 5 | CS workload analysis, advising support, and study planning implemented | End of Week 12 |
| 6 | CS prediction component developed and evaluated, subject to data availability | End of Week 13 |
| 7 | Modules integrated; reports and notifications implemented | End of Week 14 |
| 8 | Testing, user feedback, and refinement completed | End of Week 15 |
| 9 | Final documentation, deployment preparation, and presentation | Week 16 |
