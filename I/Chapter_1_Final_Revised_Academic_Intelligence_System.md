# CHAPTER ONE
# INTRODUCTION

## 1.1 Background of the Study

Higher education institutions generate and maintain substantial amounts of academic information throughout the student lifecycle. Such information may include student profiles, course registrations, assessment results, semester grades, cumulative grade point averages (CGPA), attendance records, curriculum requirements, and academic progress. These records are important not only for documenting students' academic histories but also for supporting decisions about learning, advising, course selection, and institutional planning.

Traditionally, academic information systems have concentrated on storing records and producing reports. Although these functions are essential, descriptive reports alone may not provide sufficient support for identifying students who are beginning to experience academic difficulties, understanding patterns in their performance, or evaluating the workload created by a particular combination of courses. Educational Data Mining (EDM) and Learning Analytics have emerged as areas that use educational data to identify patterns and produce information that can support teaching, learning, and institutional decision-making. Machine learning techniques have been applied to educational data to predict performance, identify students who may need support, and examine factors associated with learning outcomes. Reviews of this research show that previous academic performance, assessment results, and student engagement are among the commonly investigated predictors, although the usefulness of a model depends on the quality, relevance, and context of its data (Ersozlu et al., 2024; Almalawi et al., 2024).

Artificial intelligence (AI) can contribute to academic support in more than one way. Machine learning can estimate likely academic outcomes from suitable historical data. Rule-based systems can check formal requirements such as prerequisites, programme rules, credit limits, and course eligibility. Workload-analysis procedures can examine course combinations, assessment deadlines, and timetable conflicts. Recommendation and advising components can present relevant information in a form that helps students and authorized academic staff consider possible actions. These functions should be distinguished because not every academic decision requires machine learning. For example, checking whether a student has completed a prerequisite is normally a rule-based task, while estimating a future course outcome may require a predictive model trained and evaluated using historical records.

Research conducted in Ethiopia also demonstrates the relevance of educational data analysis and academic advising technologies. Getachew (2020), in a study conducted at Hawassa University, developed academic performance prediction models using student data from a teacher-training college. The study examined machine learning methods and academic attributes, demonstrating that institutional academic records can be investigated for performance-related patterns. Tsegab (2017) developed the Higher Education Students Advising System (HESAS), a dialogue-based advising system intended to support students and academic advisors in Ethiopian public universities. These studies provide relevant local research foundations, but their existence also means that the present project should not claim that academic prediction or technology-supported advising has never been studied in Ethiopia. Instead, the proposed project focuses on an integrated system that combines selected academic intelligence functions and staged academic field-selection guidance within the defined institutional context.

The proposed project, titled **AI-Powered Academic Intelligence & Student Performance Prediction System**, is intended for Hawassa University, Institute of Technology, School of Informatics, with a primary operational focus on the Faculty of Informatics. The Faculty of Informatics includes Computer Science (CS), Information Technology (IT), and Information Systems (IS). These departments have distinct programme requirements while sharing some courses. Therefore, the system will use a common course information structure in which a course can be associated with more than one department or curriculum where equivalence has been verified. Student registrations, assessment records, and results will remain linked to the relevant student, programme, course offering, and academic period.

The project also considers academic field and programme selection at two distinct stages of the university student lifecycle. At the first stage, the system is intended to support all eligible students who participate in the university-wide field-selection process, regardless of the field they may ultimately enter. It will present the fields officially available in the relevant placement cycle and provide guidance based on students' preferences, interests, academic strengths, and verified eligibility criteria. At the second stage, guidance for choosing a specific Engineering programme will be provided only to students who have selected Pre-Engineering and are required to make that subsequent choice. The exact timing of this second stage, the academic results used, the available programme list, and the applicable thresholds must be taken from the university's current placement policy; they will not be assumed by the project. Both stages are advisory and must remain separate from the university's official placement decision.

For students already enrolled in the Faculty of Informatics, the system will provide academic information management, progress monitoring, advising support, and selected analytics. The depth of implementation will differ by department. Computer Science will receive the full set of core and advanced academic intelligence features, subject to data availability. Information Technology and Information Systems will receive selected services such as student academic profiles, shared course information, performance records, basic progress monitoring, and rule-grounded academic guidance. Advanced machine-learning prediction and advanced analytics for IT and IS will not be promised unless sufficient historical data are available and the resulting models can be separately validated.

The project therefore brings together academic record management, predictive analytics, workload intelligence, rule-based academic guidance, and staged field-selection support in one web-based platform. Its purpose is to support students and authorized university personnel with timely, understandable information while preserving the authority of academic advisors and university decision-makers.

## 1.2 Problem Statement

Students make important academic decisions at different stages of their university experience. Before entering a specific programme, students may need to choose an academic field or engineering discipline. After joining a department, they must monitor their academic progress, select courses in accordance with curriculum requirements, manage semester workloads, and respond to difficulties in individual courses. Academic advisors, lecturers, department heads, and other authorized personnel also need reliable information to guide students and monitor academic performance.

However, academic information is not automatically transformed into useful guidance simply because records exist. Student grades, course registrations, assessment results, and curriculum information may be maintained in different records or systems. Where analysis depends mainly on manual review or basic reports, identifying a declining performance pattern, a difficult course combination, or a student who needs timely support may require additional effort. The extent to which these conditions occur in the Faculty of Informatics at Hawassa University will be investigated through student questionnaires, interviews with relevant academic personnel, observation where permitted, and analysis of authorized academic documents. The project will not assume that every process is manual or that the university has no existing digital system.

A further challenge concerns the interpretation of academic performance. A final grade indicates an outcome, but it may not provide an early indication that a student is experiencing difficulty. Without suitable analysis of previous academic records and current assessment information, students and advisors may have limited support for recognizing emerging performance patterns before the end of a semester. Research reviews indicate that machine learning has been widely investigated for student performance prediction, but they also emphasize the importance of appropriate data, model evaluation, and the educational context in which predictions are used (Ersozlu et al., 2024; Almalawi et al., 2024). A model developed using another institution's data cannot automatically be assumed to perform reliably for Hawassa University students.

Students may also experience difficulties managing the combined demands of courses within a semester. The total number of credit hours does not necessarily describe the full workload: several courses may have major assessments scheduled close together, assignment deadlines may overlap, or a student may be repeating a course while taking new courses. Timetable and examination conflicts can create additional difficulties. These conditions require analysis of course, assessment, and scheduling information rather than relying only on a student's overall GPA. If such information is not brought together, students may find it difficult to evaluate the practical demands of a proposed course combination or prepare a realistic study plan.

Academic field and programme selection create another decision-support need. Eligible students participating in the university-wide field-selection process may have to choose among several university-approved fields after completing common freshman coursework. Students who proceed to Engineering may face a second selection among engineering programmes. Students may know the names of the available programmes but may not have sufficient structured information to compare their academic content, relevant subject requirements, or relationship to their interests and strengths. Guidance based only on informal opinions may not consistently present verified eligibility rules and programme information. The proposed system will address this need through a transparent guidance process based on official programme information and student-provided preferences, subject to verification of the university's current placement policy.

The problem addressed by this project is therefore the absence, fragmentation, or limited accessibility of integrated decision-support functions for the defined student groups and academic processes. The project will investigate the actual practices at the university before finalizing detailed requirements. It will then design and implement a web-based system that combines verified academic information, explainable performance prediction where adequate data exist, workload analysis, rule-based academic guidance, and staged field-selection support. The system is intended to complement—not replace—existing student information systems, academic advisors, lecturers, registrars, department heads, or official university placement authorities.

## 1.3 Objectives of the Project

### 1.3.1 General Objective

To design and implement an AI-powered web-based academic intelligence and student performance prediction system that supports academic monitoring, explainable performance prediction, workload analysis, academic advising, and staged academic field and programme selection guidance at Hawassa University, with full advanced feature coverage for Computer Science and selected academic support services for Information Technology and Information Systems.

### 1.3.2 Specific Objectives

The specific objectives of the project are:

1. To review relevant literature, existing academic information systems, educational data mining approaches, student performance prediction methods, and technology-supported academic advising systems.
2. To investigate current academic information, advising, course-selection, placement-guidance, and performance-monitoring practices relevant to the target student groups.
3. To gather and analyze functional and non-functional requirements from students, lecturers, academic advisors, department representatives, and other authorized university personnel.
4. To design a centralized academic data structure that represents students, departments, programmes, courses, curriculum versions, course offerings, registrations, assessments, results, and academic periods while supporting verified courses shared by multiple departments.
5. To design and implement role-based access to academic information and system functions for authorized users.
6. To implement student academic profile and progress-monitoring functions for Computer Science, Information Technology, and Information Systems students.
7. To develop and evaluate separate, appropriately validated prediction tasks for Computer Science students where sufficient authorized historical data are available: course-level outcome or academic-risk estimation for an individual registered course, and semester-level academic performance estimation such as semester GPA or an approved performance category. The prediction time point and available input variables will be determined from the assessment calendar and the authorized dataset to prevent information leakage.
8. To implement academic workload analysis for the Computer Science scope, including course-combination considerations and the identification of available timetable, examination, and assessment-deadline conflicts from verified data.
9. To implement academic advising support that presents relevant student records, verified programme rules, explanations, and recommendations for review by students and authorized academic advisors.
10. To develop a staged field and programme selection guidance module for all eligible students participating in the university-wide field-selection process and students who have selected Pre-Engineering and are required to choose a specific Engineering programme, using verified university field-selection and Pre-Engineering programme-selection policies. Stage one covers all eligible fields university-wide; stage two applies only to students who selected Pre-Engineering. The timing and academic inputs for stage two remain subject to the official placement policy.
11. To implement personalized study-planning support for Computer Science students based on their courses, academic workload, available study time, and identified areas requiring attention.
12. To provide appropriate reports, dashboards, and notifications for students and authorized academic personnel.
13. To test the system through unit, integration, system, security, and user-acceptance testing, and to evaluate the predictive component using suitable validation procedures where data permit.

## 1.4 Scope and Limitations

### 1.4.1 Scope

The project will develop a responsive web-based application for Hawassa University. Its institutional focus is the student groups and academic processes described below.

**A. University-wide field-selection guidance**

The system will support all eligible students participating in the university-wide field-selection process. It will present the fields officially available in the applicable placement cycle and provide transparent guidance using student preferences, interests, academic strengths, and verified university-approved eligibility criteria. The guidance will apply across the eligible fields rather than being restricted to Natural Science or Engineering. It will not determine or guarantee official placement.

**B. Pre-Engineering programme-selection guidance**

For students who have selected Pre-Engineering and are required to choose a specific Engineering programme, the system will provide information and guidance about the programmes officially available in the relevant placement cycle. The options will be limited to the Engineering programmes officially offered to the relevant Pre-Engineering cohort in that placement cycle. The programme list and eligibility rules must be verified from current university documents before configuration. The system will include only current, verified programme descriptions and eligibility rules. It will not guarantee placement or override official selection procedures.

**C. Faculty of Informatics academic support**

The system will serve the three departments of the Faculty of Informatics:

- **Computer Science (CS):** Full implementation of the planned core and advanced features, subject to data availability and validation. These include academic profiles and records, progress monitoring, performance prediction and early warning, workload analysis, academic advising support, personalized study planning, reporting, analytics, and notifications.
- **Information Technology (IT):** Selected features, including student profiles, basic academic information, shared course information, performance records, basic academic progress monitoring, and limited academic guidance based on verified common-course and programme requirements.
- **Information Systems (IS):** Selected features, including student profiles, basic academic information, shared course information, performance records, basic academic progress monitoring, and limited academic guidance based on verified common-course and programme requirements.

Advanced machine-learning prediction, advanced workload analytics, personalized study planning, and advanced analytics will be implemented primarily for Computer Science. Their extension to IT or IS will require adequate historical data, separate model evaluation, and approval of the expanded scope.

**D. Main system functions**

The proposed system will include the following functions within the boundaries stated above:

1. User authentication and role-based authorization.
2. Management of student profiles and authorized academic information.
3. Management of departments, programmes, courses, curriculum versions, prerequisites, and course offerings.
4. Recording or importing authorized registrations, assessments, and academic results.
5. Academic progress monitoring and visualization.
6. Performance prediction and early-warning support for the validated Computer Science scope.
7. Academic workload and course-combination analysis for the Computer Science scope.
8. Rule-based checks of prerequisites, programme requirements, and other verified academic rules.
9. Academic advising support with explanations and human review.
10. University-wide field-selection guidance for all eligible participants and conditional Pre-Engineering programme-selection guidance for students who proceed to the second stage.
11. Personalized study planning for Computer Science students.
12. Reports, dashboards, notifications, and audit records appropriate to user roles.

**E. Data and integration boundaries**

The system will use academic information that is lawfully and officially made available for the project. Data may be entered through authorized interfaces or imported from approved files during the prototype phase. Direct integration with an existing university information system will be undertaken only if the university provides the necessary technical access and authorization. Course equivalence across departments will be established using official course codes, credit values, syllabi, and other approved curriculum information; similarly named courses will not automatically be treated as equivalent.

**F. Platform boundary**

The project will deliver a responsive web application accessible through supported web browsers. A separate native Android or iOS application is not included in the current scope. The planned final deployment is a React frontend hosted on Vercel, a Django and Django REST Framework backend hosted on Render, and a Supabase managed database. Final deployment remains subject to service availability, configuration, cost limits, and any institutional approval requirements.

### 1.4.2 Limitations

The project is subject to the following limitations:

1. **Availability of historical academic data:** The accuracy and reliability of performance prediction depend on the availability, completeness, consistency, and relevance of authorized historical records. If sufficient data are unavailable, the predictive module will be restricted to a prototype or omitted from claims of validated performance.
2. **Departmental coverage of predictive models:** Advanced machine-learning prediction is initially limited to the Computer Science scope. Models will not be assumed to generalize to IT or IS without adequate data and separate validation.
3. **Placement-policy dependency:** Field and programme-selection guidance depends on current official university information. The system cannot provide authoritative recommendations where eligibility rules, placement capacity, or programme availability have not been verified.
4. **No authority over official decisions:** The system will not admit students, assign departments, approve registration exceptions, change official grades, certify graduation eligibility, or make other binding academic decisions.
5. **Limited institutional integration:** Direct, real-time integration with university systems may not be possible without authorization, documentation, and technical cooperation. Approved data imports may therefore be used during development and testing.
6. **Data quality and completeness:** Missing, inconsistent, outdated, or incorrectly entered records may affect reports, rule checks, workload analysis, and predictions.
7. **Time and resource constraints:** The project is a final-year academic project. The available development period, team capacity, computing resources, and access to stakeholders may limit the number of advanced features that can be completed and evaluated.
8. **No coverage of unrelated university services:** Financial aid administration, student health records, accommodation management, library circulation, payroll, and other unrelated administrative functions are outside the scope.
9. **No automatic lecturer ranking or blame attribution:** Course-level patterns may be reported for review, but the system will not automatically infer that a lecturer caused poor performance or rank lecturers based solely on student outcomes.
10. **No guarantee of outcomes:** Predictions and recommendations are decision-support outputs. They do not guarantee improved grades, admission to a preferred field or programme, or successful completion of a degree. Stage Two guidance is restricted to students who selected Pre-Engineering.

The limitations will be reviewed during implementation. Any change to the scope will be documented and agreed with the project supervisor and relevant university stakeholders.

## 1.5 Significance of the Project

The proposed system is expected to provide benefits to the following stakeholders:

**Students:** All eligible students participating in the university-wide field-selection process may access structured information about available fields, verified requirements, and explanations of suggested options. Students who select Pre-Engineering and proceed to the second selection stage may additionally access guidance about the Engineering programmes officially available to their cohort. Students in CS, IT, and IS may use the system to view academic information and monitor progress. Computer Science students may additionally receive performance estimates, workload analysis, advising support, and personalized study-planning assistance.

**Academic advisors:** Advisors may access organized academic information, review students' progress, consider system-generated warnings and recommendations, and record advising decisions. The system is intended to support their work by presenting relevant information; it does not replace their professional judgment.

**Lecturers and instructors:** Where authorized, lecturers may access relevant course and assessment information and use reports to identify patterns that may require academic attention. Access to student records will be limited according to institutional permissions.

**Department heads and programme coordinators:** Authorized department personnel may use summarized reports to monitor academic progress, course performance patterns, and selected programme-level indicators. Such reports may support investigation and planning but should not be treated as proof of causation.

**Faculty and university management:** The system may provide consolidated information that supports academic monitoring and evidence-informed planning within the approved scope. The staged guidance module may also help communicate official programme information to students at important selection points.

**The university:** The project may demonstrate how academic records and verified programme rules can be organized into a unified decision-support platform. It may provide a foundation for further institutional work on learning analytics, early-warning support, academic advising, and student guidance.

**Future researchers and developers:** The project may serve as a reference for future work on educational data mining, explainable prediction, academic workload analysis, rule-based advising, and programme-selection guidance in Ethiopian higher education. Its evaluation results and documented limitations may help future researchers identify areas requiring additional data and validation.

## 1.6 Feasibility of the Project

The feasibility study considers whether the proposed system can be designed, implemented, and evaluated using the available technical, economic, operational, and time resources. The conclusions below are preliminary and must be updated if institutional access, data availability, or project resources differ from the assumptions.

### 1.6.1 Technical Feasibility

The project is technically feasible because the proposed functions can be developed using established web-development, database, and machine-learning technologies. A relational database can represent students, departments, programmes, courses, curricula, registrations, assessments, results, and advising records. A web application can provide role-specific interfaces for students and authorized staff. Python-based machine-learning libraries can be used to develop and evaluate predictive models when suitable academic data are available.

The planned technical environment is:

| Component | Proposed technology | Purpose |
|---|---|---|
| Backend | Python and Django | Application logic, authentication, permissions, and server-side processing |
| API layer | Django REST Framework | Controlled communication between the frontend and backend |
| Frontend | React and JavaScript | Responsive user interface and dashboards |
| Database | Supabase (managed PostgreSQL database) | Managed relational storage for structured academic and system data |
| Data processing | Python, pandas, NumPy | Data cleaning, transformation, and analysis |
| Machine learning | scikit-learn | Baseline and candidate performance-prediction models |
| Visualization | Chart.js | Academic charts and dashboard visualizations |
| Modeling and documentation | UML tools and diagrams.net | Requirements and system design diagrams |
| Version control | Git and GitHub | Source-code management and collaboration |
| Testing | Django testing tools and appropriate JavaScript testing tools | Unit, integration, and application testing |

The final implementation will use the technologies listed above as the proposed project stack. The React frontend is planned for deployment on Vercel, the Django and Django REST Framework backend on Render, and the Supabase managed database will provide persistent storage. Any change required by the development environment or supervisor will be documented rather than leaving multiple competing frameworks in the final design.

The main technical risks are data access, data quality, integration with existing university systems, and the availability of verified curriculum and placement rules. These risks can be reduced through early consultation with authorized offices, data profiling, controlled data imports, and staged implementation. The predictive component will be evaluated using suitable training and test procedures. Where possible, chronological or cohort-based separation will be used to reduce the risk of information leakage. Model evaluation will consider class-wise precision, recall, F1-score, confusion matrices, and other appropriate measures rather than relying only on overall accuracy.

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

The system is operationally feasible if its functions align with the actual academic procedures and the responsibilities of university users. Students can use the system to view their own academic information and receive guidance. Academic advisors and authorized academic personnel can use role-specific functions to review relevant records and recommendations. Administrators can maintain user accounts, academic structures, and system configurations according to their permissions.

Operational feasibility depends on cooperation from the relevant departments and offices, especially for verifying course and curriculum information, academic rules, the verified university-wide field-selection and Pre-Engineering programme-selection requirements, and access to historical academic data. The system should be introduced with clear user guidance and documentation. Its recommendations must be understandable, and users must be able to distinguish system-generated suggestions from official university decisions.

The project will follow data-minimization and access-control principles. Only information needed for the defined functions will be collected or processed. Access to personal academic records will be restricted by role, and the use of student data will be subject to institutional authorization and applicable ethical and privacy requirements.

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

Both primary and secondary data will be used to understand the current situation and determine system requirements.

**Questionnaires and surveys:** A structured online questionnaire was prepared to investigate academic challenges, workload management, advising experiences, study-planning practices, and expectations for the proposed system. An initial questionnaire was conducted from 11 to 13 December 2026 and produced 14 usable responses: 13 from Computer Science students and one from an Information Technology student. No Information Systems response was recorded in this initial set. The responses were summarized in aggregate using descriptive counts. The sample is small and unevenly distributed, so its findings are treated as preliminary rather than representative of all students. Further questionnaire participation from the other target groups may be sought where access is approved. Participation is voluntary, and unnecessary identifying information is not required.

**Interviews:** Semi-structured interviews will be conducted with selected academic advisors, lecturers, department representatives, and other authorized personnel. Interviews will investigate academic advising procedures, student progress monitoring, course and curriculum information, assessment practices, placement guidance, reporting needs, and the rules that must be represented in the system.

**Document and record analysis:** Relevant approved documents may include curriculum documents, course descriptions, prerequisite lists, academic regulations, placement guidelines, sample reports, and authorized historical academic records. These documents will be examined to identify data fields, relationships, eligibility rules, and reporting requirements. Historical student records will only be accessed with appropriate institutional permission.

**Observation:** Where permitted, the project team may observe relevant academic information and advising procedures to understand how users currently obtain and interpret academic information. Observation will be limited to approved activities and will not interfere with official university processes.

A preliminary online questionnaire was conducted from 11 to 13 December 2026. The response export contained 15 submitted rows; 14 usable responses were included in the summary and one substantially incomplete submission was excluded. The usable responses came from 13 Computer Science students and one Information Technology student. Thirteen respondents were fourth-year students and one was a second-year student. No Information Systems student response was recorded in this initial set.

**Summary of preliminary questionnaire findings (14 usable responses):**

| Area investigated | Main findings |
|---|---|
| Academic difficulties | 11 of 14 respondents reported experiencing difficulties managing academic activities sometimes, frequently, or very frequently. The most selected challenges were difficulty understanding certain courses (6 selections) and difficulty managing study time (4 selections). |
| Overlapping academic activities | 13 of 14 respondents reported sometimes or frequently struggling with assignments or examination preparation when several activities occur around the same time. |
| Academic advising | 9 respondents had previously received academic advice and 5 had not. Among the 13 answers to the advising-access question, 5 respondents said they had never used the service and 2 described it as difficult to access. |
| Expected system functions | Early warnings and academic progress monitoring were each selected by 10 respondents. Performance prediction, course-combination/workload analysis, and personalized study planning were each selected by 9 respondents. |
| Usefulness of proposed support | 10 respondents rated personalized study planning as useful or very useful; 9 rated academic performance prediction as useful or very useful. |
| Explainability and trust | 13 respondents said explanations for course-risk predictions would be useful or very important. Eight said they would trust an explained recommendation that could be reviewed by an academic advisor, while six selected “Maybe.” |
| Early intervention | 12 respondents agreed or strongly agreed that an intelligent academic support system could help students identify academic problems earlier and take corrective action. |

The open-ended comments also mentioned time management, planning ahead, procrastination, balancing study and personal time, and study motivation. Suggestions included academic advising, tracking academic results and upcoming activities, clarifying prerequisite courses, and explaining how courses relate to real-world work.

These findings are preliminary descriptive evidence from a small and uneven respondent group. They are not statistically representative of the Faculty of Informatics or Hawassa University as a whole. Since the initial responses are concentrated in Computer Science and fourth-year students, and no Information Systems responses were received, further consultation with students from all target departments and with academic staff is still needed. The questionnaire supports initial problem exploration and requirements prioritization; it does not replace interviews, institutional document analysis, or verification of official academic procedures.

The collected information will be organized and analyzed to identify user needs, current-process limitations, functional requirements, non-functional requirements, and data dependencies. Questionnaire responses will be summarized using descriptive statistics, while interview and observation findings will be organized into themes.

### 1.7.2 System Analysis and Design Methodology

The project will use the following analysis and design activities:

1. **Current-system investigation:** Identify the existing academic information sources, users, advising processes, reports, and the two-stage university-wide field-selection and Pre-Engineering programme-selection procedures relevant to the project.
2. **Requirements analysis:** Define the system's functional requirements, non-functional requirements, user roles, assumptions, constraints, and external dependencies.
3. **Process modeling:** Represent important user interactions and system workflows using use case, activity, and sequence diagrams.
4. **Object-oriented modeling:** Identify system classes, attributes, operations, and relationships using a class diagram.
5. **Database design:** Develop a relational data model that supports students, departments, programmes, courses, curriculum versions, course offerings, registrations, assessments, results, predictions, study plans, advising records, and notifications.
6. **Interface design:** Prepare interface prototypes for the main user roles and modules before full implementation.
7. **Rule specification:** Document the verified academic rules used for prerequisites, programme requirements, placement eligibility, and other rule-based recommendations.

The design will support shared course records through relationships between courses and the relevant departments or curriculum versions. A course will not be duplicated solely because it is offered by more than one department. Equivalence will be based on official academic information.

### 1.7.3 System Implementation Methodology

Implementation will be carried out in increments, beginning with the common foundation of the application and then adding the main functional modules.

The first increment will implement authentication, role-based authorization, department and programme structures, and the core database. The second increment will implement student profiles, course information, academic records, and progress monitoring. The third increment will implement the staged field and engineering programme-selection guidance using verified university rules and programme information. The fourth increment will implement the Computer Science-focused workload analysis, advising support, study planning, and performance-prediction component where sufficient historical data are available. The final implementation increment will integrate reports, dashboards, notifications, and audit-related functions.

The implementation will use object-oriented programming principles, modular design, and controlled interfaces between the frontend, backend, database, and machine-learning component. Machine learning, rule-based eligibility checking, workload analysis, and advising support will be treated as distinct functions. This separation will make the system easier to test and reduce the risk of using a predictive model for decisions that should be determined by official rules.

### 1.7.4 Testing and Deployment Methodology

Testing will be conducted throughout development and after module integration.

- **Unit testing:** Individual functions and components will be tested, including data validation, rule checks, calculations, and access-control logic.
- **Integration testing:** Interactions among the frontend, backend, database, and prediction service will be tested.
- **System testing:** The complete application will be tested against the functional and non-functional requirements.
- **Security testing:** Authentication, authorization, role restrictions, input validation, and protection of academic records will be examined.
- **User acceptance testing:** Selected students and authorized university personnel will be invited to assess whether the implemented functions meet the agreed requirements.
- **Predictive-model evaluation:** If suitable historical data are available, models will be evaluated on data not used for training. The evaluation will include appropriate classification or regression metrics, error analysis, and checks for data leakage. Results will be reported with their limitations.
- **Deployment preparation:** The application will be configured for the approved hosting environment. Deployment will include database setup, environment configuration, backup considerations, access controls, and user documentation.

The system will be deployed for demonstration or institutional evaluation only after the required approvals and technical arrangements have been obtained. The project will not assume that production integration with university systems has been approved.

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

