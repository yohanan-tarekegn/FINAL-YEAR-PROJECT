# CHAPTER ONE
# INTRODUCTION

## 1.1 Background of the Study

Higher education institutions maintain academic information throughout a student's university experience, including profiles, programme and course registrations, assessment results, semester grades, cumulative grade point averages (CGPA), and curriculum requirements. These records document academic progress and provide a basis for advising, course planning, and institutional decisions.

Traditional academic information systems primarily store records and generate reports. Educational Data Mining (EDM) and Learning Analytics extend this use by examining educational data to identify patterns and support decisions. Machine-learning methods have been investigated for predicting academic outcomes and identifying students who may need support. Reviews identify previous academic performance, assessment results, and student engagement as commonly studied predictors, while emphasizing that model usefulness depends on data quality and context (Ersozlu et al., 2024; Almalawi et al., 2024).

Different academic-support tasks require different methods. Machine learning may estimate a likely academic outcome from suitable historical data; rule-based procedures can check prerequisites, credit limits, and programme eligibility; workload analysis can identify assessment overlaps and timetable conflicts. Advising tools can present these results to students and authorized staff. Formal academic rules should not be replaced by predictive models.

Ethiopian research demonstrates that educational data analysis and technology-supported advising have already been studied locally. Getachew (2020) developed academic performance prediction models using data from a teacher-training college at Hawassa University, while Tsegab (2017) developed a dialogue-based advising system for Ethiopian public universities. The present project builds on this research by designing an integrated platform for selected academic intelligence functions and staged field-selection guidance in the defined institutional context.

The **AI-Powered Academic Intelligence & Student Performance Prediction System** is intended for Hawassa University, Institute of Technology, School of Informatics. Its main departmental scope covers Computer Science (CS), Information Technology (IT), and Information Systems (IS). The data model will support shared courses where equivalence is confirmed through official curriculum information. Student registrations and results will remain linked to the relevant student, course offering, programme, and academic period.

The project also addresses two separate selection stages. Stage One provides guidance to all eligible students participating in the university-wide field-selection process. Stage Two applies only to students who selected Pre-Engineering and must choose a specific Engineering programme. Available fields, programme options, eligibility rules, timing, and academic inputs must be verified against the applicable university policy. Both stages provide advice only and do not replace official placement decisions.

Within the Faculty of Informatics, all three departments will receive foundational academic information and progress services. Advanced prediction and analytics will initially focus on Computer Science, subject to data availability and separate validation. The system therefore combines academic information management, performance analysis, workload intelligence, rule-based guidance, advising support, and study planning while preserving the authority of university personnel.

## 1.2 Problem Statement

Students must make academic decisions throughout university: selecting a field or programme, choosing courses, managing semester workloads, monitoring progress, and responding to difficulties in individual courses. Advisors, lecturers, department heads, and other authorized personnel also need reliable information to guide students and review academic performance.

The existence of academic records does not automatically provide timely decision support. Grades, registrations, assessment results, and curriculum information may be held in different records or systems. Where analysis relies on manual review or basic reports, identifying declining performance, difficult course combinations, or students who may need support can require additional effort. The actual practices at Hawassa University will be established through stakeholder consultation and authorized document analysis; the project does not assume that all processes are manual or that no digital system exists.

Final grades describe completed outcomes but may not reveal emerging difficulties early enough for intervention. Research has investigated machine learning for performance prediction, while emphasizing the need for appropriate data, careful evaluation, and context-specific validation (Ersozlu et al., 2024; Almalawi et al., 2024). Models developed elsewhere cannot be assumed to perform reliably for Hawassa University students.

Students may also find it difficult to assess the combined demands of a course load. Credit hours alone do not show whether assignments, examinations, laboratory sessions, or repeated courses create overlapping demands. Such analysis requires reliable course, assessment, and timetable information. Without a consolidated view, students may have difficulty planning study time and evaluating course combinations.

Field and programme selection presents a further decision-support need. Eligible students may need to compare university-approved fields, while students who select Pre-Engineering may later choose among Engineering programmes. Structured information about programme content, student interests, academic strengths, and verified eligibility rules can make this process more transparent. The exact selection criteria and timing must come from official university policy.

The central problem is therefore the limited integration or accessibility of academic information and decision-support functions for the defined users and processes. This project addresses the need by designing a web-based platform that combines verified academic information, explainable prediction where adequate data exist, workload analysis, rule-based guidance, advising support, and staged field-selection assistance. It is intended to complement existing university systems and personnel, not replace official records or academic authority.

## 1.3 Objectives of the Project

### 1.3.1 General Objective

To design and implement an AI-powered web-based academic intelligence and student performance prediction system that supports academic monitoring, explainable performance prediction, workload analysis, academic advising, and staged academic field and programme selection guidance at Hawassa University, with full advanced feature coverage for Computer Science and selected academic support services for Information Technology and Information Systems.

### 1.3.2 Specific Objectives

The specific objectives are to:

1. Review relevant research on academic information systems, educational data mining, performance prediction, and technology-supported advising.
2. Investigate academic information, advising, course-selection, placement-guidance, and performance-monitoring practices relevant to the intended users.
3. Identify functional and non-functional requirements through consultation with students and authorized university personnel.
4. Design a centralized academic data structure for students, departments, programmes, courses, curricula, registrations, assessments, results, and academic periods, including verified shared courses.
5. Provide role-based access to academic information and system functions.
6. Support academic profiles and progress monitoring for CS, IT, and IS students.
7. Define and evaluate separate CS prediction tasks: course-level outcome or risk estimation for a registered course, and semester-level performance estimation. Targets, input variables, and prediction times will be defined to prevent data leakage.
8. Provide CS workload analysis using available course, assessment, timetable, and examination information.
9. Support academic advising through relevant records, verified rules, explanations, and recommendations for human review.
10. Provide Stage One guidance for all eligible university-wide field-selection participants and Stage Two guidance only for eligible students who selected Pre-Engineering, using verified placement policies.
11. Provide editable, personalized study-planning support for CS students.
12. Provide role-appropriate dashboards, reports, and notifications.
13. Test the system and evaluate predictive functions using suitable procedures where authorized data permit.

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

- **Students:** Access to structured field and programme information, personal academic records, progress monitoring, and—within the CS scope—performance indicators, workload analysis, advising, and study-planning support.
- **Academic advisors:** Organized student information and explainable indicators to support consultations while preserving professional judgment.
- **Lecturers and instructors:** Authorized access to relevant course and assessment information for reviewing academic patterns.
- **Department heads and programme coordinators:** Summarized reports that may support academic monitoring and planning without implying unsupported causal conclusions.
- **Faculty and university management:** Consolidated information for evidence-informed academic monitoring and communication of verified programme information.
- **The university:** A design foundation for integrating academic information with learning analytics, early-warning support, advising, and student guidance.
- **Future researchers and developers:** A documented reference for context-specific work on educational data mining, explainable prediction, workload analysis, advising, and programme-selection guidance.

## 1.6 Feasibility of the Project

The feasibility study considers whether the proposed system can be designed, implemented, and evaluated using the available technical, economic, operational, and time resources. The conclusions below are preliminary and must be updated if institutional access, data availability, or project resources differ from the assumptions.

### 1.6.1 Technical Feasibility

The system can be developed using established web, database, and data-analysis technologies. The relational data model will represent students, programmes, courses, curricula, registrations, assessments, results, and advising records. React will provide the user interface; Python, Django, and Django REST Framework will implement application logic and APIs; Supabase will provide managed PostgreSQL storage. pandas and NumPy will support data preparation, while scikit-learn will support candidate prediction models where suitable data are available.

| Component | Proposed technology | Purpose |
|---|---|---|
| Frontend | React and JavaScript | Responsive interface and dashboards |
| Backend and API | Python, Django, Django REST Framework | Application logic, authentication, permissions, and APIs |
| Database | Supabase (managed PostgreSQL) | Persistent relational storage |
| Data processing | pandas and NumPy | Data cleaning and analysis |
| Machine learning | scikit-learn | Candidate prediction models |
| Visualization | Chart.js | Dashboard charts |
| Version control | Git and GitHub | Source management |
| Testing and modeling | Django/JavaScript testing tools; UML and diagrams.net | Software testing and system models |
| Hosting | Vercel, Render, Supabase | Frontend, backend, and database hosting |

The main technical risks are access to historical data, data quality, integration permissions, and verification of academic and placement rules. Data profiling, controlled imports, and staged development will help manage these risks. Prediction models will use appropriate data separation and class-wise evaluation rather than relying only on overall accuracy.

### 1.6.2 Economic Feasibility

The proposed system is expected to be economically feasible for a final-year project because its planned software stack consists primarily of open-source technologies. Development can be carried out using available computers and free development tools. The largest practical costs are expected to relate to internet access, transportation for data collection, printing and documentation, and any hosting or deployment resources not provided by the university.

The preliminary cost categories are shown below. Actual amounts must be completed using current local prices, quotations, and the resources already available to the project team. No unverified prices are presented as confirmed project costs.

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

### 1.6.3 Operational Feasibility

The system is operationally feasible if its functions reflect approved academic procedures and user responsibilities. Students will view their own records and guidance; advisors and authorized staff will review permitted information; administrators will maintain accounts and configurations within their assigned permissions. Successful use depends on stakeholder cooperation to verify curricula, academic rules, placement policies, and data access. Role-based access, data minimization, clear explanations, and user guidance will support responsible operation.

### 1.6.4 Schedule Feasibility

The project can be developed within the academic project period through an iterative process. Work will be divided into requirements investigation, system analysis and design, implementation, testing, evaluation, and documentation. The schedule below is an indicative 16-week plan and should be adjusted to the actual university calendar, supervisor feedback, and availability of data.

| No. | Major activity | Planned duration |
|---:|---|---|
| 1 | Review literature, project guidelines, and existing systems | Weeks 1–2 |
| 2 | Prepare questionnaires and interview guides; collect requirements | Weeks 2–3 |
| 3 | Analyze current processes, academic rules, university-wide field-selection and Pre-Engineering programme-selection information, and data availability | Weeks 3–4 |
| 4 | Specify functional and non-functional requirements | Weeks 4–5 |
| 5 | Design system architecture, database, UML models, and interface prototypes | Weeks 5–6 |
| 6 | Implement authentication, roles, and academic structure management | Weeks 7–8 |
| 7 | Implement student profiles, academic records, and progress monitoring | Weeks 8–9 |
| 8 | Implement field/programme guidance and verified rule checks | Weeks 9–10 |
| 9 | Implement CS workload analysis, advising support, and study planning | Weeks 10–12 |
| 10 | Prepare data and develop/evaluate the CS prediction component, subject to data availability | Weeks 11–13 |
| 11 | Integrate modules and implement reports and notifications | Weeks 13–14 |
| 12 | Conduct testing, collect user feedback, and refine the system | Weeks 14–15 |
| 13 | Finalize documentation, deployment preparation, and presentation | Week 16 |

The schedule is a plan rather than a record of completed work. If authorized historical data or placement-policy information is delayed, the dependent features will be adjusted and the limitation documented.

## 1.7 Methodology and Work Plan

The project will follow an iterative software development methodology supported by object-oriented analysis and design. This approach is suitable because the system contains several related modules, and requirements may need refinement after discussions with students and university personnel. The work will proceed through requirements gathering, analysis, design, implementation, testing, and deployment preparation. Each iteration will produce a reviewable part of the system.

### 1.7.1 Data Collection Methodology

Primary and secondary data are used to understand current practices and identify requirements.

- **Questionnaire:** An online student questionnaire examined academic challenges, workload, advising, study planning, and expected system functions. An initial response set was analyzed descriptively; its limitations are stated below.
- **Interviews:** Semi-structured interviews with advisors, lecturers, department representatives, and authorized personnel will examine advising, monitoring, assessment, placement guidance, reporting, and academic rules.
- **Document analysis:** Approved curricula, course descriptions, prerequisites, regulations, placement guidelines, sample reports, and authorized academic records will be reviewed to identify data and rule requirements.
- **Observation:** Relevant procedures may be observed where permission is granted and without interfering with official activities.

The preliminary questionnaire was conducted from 11 to 13 December 2026. Of 15 submitted rows, 14 usable responses were summarized and one substantially incomplete response was excluded. Respondents included 13 Computer Science students and one Information Technology student; 13 were fourth-year and one was second-year. No Information Systems response was received.

**Summary of preliminary questionnaire findings (14 usable responses):**

| Area | Main findings |
|---|---|
| Academic difficulties | 11/14 reported difficulties at least sometimes; the most selected challenges were understanding certain courses (6) and managing study time (4). |
| Overlapping activities | 13/14 sometimes or frequently struggled when assignments or exam preparation overlapped. |
| Advising | 9 had received academic advice; 5 had not. Of 13 answers about access, 5 had never used the service and 2 described access as difficult. |
| Expected functions | Early warnings and progress monitoring: 10 selections each; prediction, workload analysis, and personalized planning: 9 each. |
| Usefulness | 10 rated personalized planning useful or very useful; 9 did so for performance prediction. |
| Explainability and trust | 13 considered prediction explanations useful or very important; 8 would trust an explained recommendation reviewed by an advisor and 6 selected “Maybe.” |
| Early intervention | 12 agreed or strongly agreed that intelligent support could help identify academic problems earlier. |

Open-ended responses mentioned time management, planning, procrastination, balancing study and personal time, motivation, academic advising, tracking results and upcoming activities, clarifying prerequisites, and explaining course relevance.

The findings are preliminary, not representative of Hawassa University or the Faculty of Informatics. The sample is concentrated in CS and fourth-year students and includes no IS students. Further consultation with all target departments and academic staff is needed. The questionnaire informed initial problem exploration and requirements priorities; it does not replace interviews, document analysis, or verification of official procedures. Responses were summarized using descriptive counts, while interview and observation findings will be organized thematically.

### 1.7.2 System Analysis and Design Methodology

The analysis and design activities are to:

1. Investigate existing academic information sources, users, advising, reports, and the two selection stages.
2. Specify functional and non-functional requirements, roles, constraints, assumptions, and dependencies.
3. Model user interactions and workflows with use-case, activity, and sequence diagrams.
4. Identify classes, attributes, operations, and relationships.
5. Design the relational database for academic records and system functions.
6. Prepare role-based interface prototypes.
7. Document verified rules for prerequisites, programme requirements, and placement eligibility.

Shared courses will be represented without unnecessary duplication, and equivalence will be based on official academic information.

### 1.7.3 System Implementation Methodology

Implementation will proceed incrementally: first, authentication, roles, academic structures, and the database; second, student profiles, course information, records, and progress monitoring; third, staged selection guidance based on verified rules; fourth, CS workload analysis, advising, study planning, and prediction where adequate data exist; and finally, reporting, dashboards, notifications, and audit functions.

The frontend, backend, database, and prediction component will communicate through defined interfaces. Machine learning, rule-based eligibility checks, workload analysis, and advising will remain distinct so that predictive estimates are not used in place of official rules.

### 1.7.4 Testing and Deployment Methodology

Testing will cover:

- **Unit testing:** Individual functions, calculations, validation, and access-control logic.
- **Integration testing:** Communication among frontend, backend, database, and prediction services.
- **System testing:** Compliance with functional and non-functional requirements.
- **Security testing:** Authentication, authorization, input validation, and protection of academic records.
- **User acceptance testing:** Review by selected students and authorized university personnel.
- **Model evaluation:** Where suitable data exist, evaluate on held-out data using appropriate metrics, error analysis, and leakage checks.
- **Deployment preparation:** Configure hosting, database access, backups, security controls, and user documentation.

Deployment and institutional integration are subject to required approvals and technical arrangements.

### 1.7.5 Development Environment

The proposed software development environment is summarized below.

| Category | Proposed environment |
|---|---|
| Operating system | Linux or another supported development operating system |
| Backend language and framework | Python with Django |
| API framework | Django REST Framework |
| Frontend | React, JavaScript, HTML, and CSS |
| Database platform | Supabase (managed PostgreSQL) |
| Data analysis | pandas and NumPy |
| Machine learning | scikit-learn |
| Visualization | Chart.js |
| Code editor/IDE | A suitable Python and JavaScript development editor |
| Version control | Git and GitHub |
| Modeling tools | diagrams.net and UML-compatible modeling tools |
| Testing tools | Django test framework and suitable frontend testing tools |
| Frontend hosting | Vercel |\n| Backend hosting | Render |

### 1.7.6 Hardware Requirements

The project requires a development computer capable of running the selected development tools, a stable internet connection for research and collaboration, and sufficient storage for source code, approved datasets, and database backups. A dedicated GPU is not assumed because the initial predictive models can be developed using conventional machine-learning algorithms on a CPU. The final server requirements will depend on the number of users, data volume, and deployment environment.

### 1.7.7 System Requirements

The proposed system will require:

**Software requirements**
- A supported operating system for development and deployment.
- Python and the Django framework for backend development.
- React and a modern web browser for the frontend.
- Supabase for managed persistent data storage (PostgreSQL).
- Machine-learning and data-processing libraries for the predictive component.
- Version-control and testing tools.
- Vercel for frontend hosting, Render for backend hosting, and Supabase for the managed database.

**Hardware requirements**
- A development computer with sufficient memory and storage to run the development environment.
- A server or hosting environment appropriate to the expected demonstration or deployment load.
- Network connectivity for authorized users.
- Backup storage for approved system and database backups.

The final minimum specifications will be established after the implementation environment and expected user load are confirmed.

## References

Almalawi, A., Soh, B., Li, A., & Samra, H. (2024). Predictive models for educational purposes: A systematic review. *Big Data and Cognitive Computing, 8*(12), Article 187. https://doi.org/10.3390/bdcc8120187

Ersozlu, Z., Taheri, S., & Koch, I. (2024). A review of machine learning methods used for educational data. *Education and Information Technologies, 29*, 22125–22145. https://doi.org/10.1007/s10639-024-12704-0

Getachew, F. (2020). *Academic performance prediction model for teacher's training colleges using machine learning approach* [Master's thesis, Hawassa University]. Hawassa University Institutional Repository. https://etd.hu.edu.et/items/b4feabc9-5981-47b2-96b6-81096fd0a315

Tsegab, D. (2017). *Dialogue system for advising Ethiopian public universities students* [Thesis, Addis Ababa University]. Addis Ababa University Institutional Repository. https://etd.aau.edu.et/items/6147c7db-dcd2-4ad2-b80c-93b31c50d8ee

