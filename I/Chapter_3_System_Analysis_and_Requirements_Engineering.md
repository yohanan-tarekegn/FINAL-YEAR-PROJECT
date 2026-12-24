# CHAPTER THREE: SYSTEM ANALYSIS AND REQUIREMENTS ENGINEERING

## 3.1 Introduction

This chapter defines the requirements and system models for the **AI-Powered Academic Intelligence & Student Performance Prediction System** at Hawassa University. The academic-support scope covers Computer Science (CS), Information Technology (IT), and Information Systems (IS), with advanced prediction, workload analysis, and study planning initially focused on CS. A separate selection-guidance component supports all eligible students in Stage One of university-wide field selection and only students who selected Pre-Engineering in Stage Two.

### 3.1.1 Purpose

This chapter establishes the system's expected services, users, constraints, assumptions, dependencies, quality requirements, and behavioural and structural models. It provides a basis for design, implementation, and testing.

Requirements were informed in part by a preliminary online student questionnaire conducted from 11 to 13 December 2026 (Section 1.7). The questionnaire findings are preliminary and are not representative of all target users. Academic rules, staff workflows, security requirements, and institutional data must also be verified through approved documents and consultation. The questionnaire informed priorities but did not determine or expand the agreed scope.

## 3.2 Functional Requirements

Functional requirements describe the services that the proposed system must provide. They are grouped by module. In each group, the system shall:

**User Authentication and Access Management**

- **FR-01:** Allow registered users to log in using valid authentication credentials.
- **FR-02:** Validate user credentials before granting access to protected system functions.
- **FR-03:** Allow authorized administrators to create, update, activate, suspend, and deactivate user accounts.
- **FR-04:** Support role-based access for students, lecturers/instructors, academic advisors, department heads, system administrators, and authorized placement personnel.
- **FR-05:** Associate student accounts with their respective departments and academic programmes.
- **FR-06:** Restrict users to information and operations permitted by their assigned roles and departmental access rights.
- **FR-07:** Allow users to log out securely.
- **FR-08:** Provide an approved password-reset mechanism.
- **FR-09:** Record important authentication and account-management activities for auditing purposes.

**Student Academic Information Management**

- **FR-10:** Allow authorized administrators to register student academic profiles.
- **FR-11:** Store relevant student information, including institutional student number, name, department, programme, admission year, and academic status, subject to institutional approval.
- **FR-12:** Allow authorized users to view and update student information according to their permissions.
- **FR-13:** Maintain students' academic histories, including registered courses, completed courses, grades, and semester results.
- **FR-14:** Associate students with the correct department, programme, and applicable curriculum version.
- **FR-15:** Allow students to view their own academic information.
- **FR-16:** Prevent students from accessing another student's private academic records unless explicitly authorized.
- **FR-17:** Maintain historical academic records when a student repeats a course or changes academic status.

**Department, Programme, and Course Management**

- **FR-18:** Maintain information about the three departments: Computer Science, Information Technology, and Information Systems.
- **FR-19:** Allow authorized administrators to maintain academic programme information.
- **FR-20:** Maintain a centralized course catalogue containing course codes, titles, credit hours, and other approved course information.
- **FR-21:** Associate courses with the departments and programmes in which they are offered or required.
- **FR-22:** Support courses shared by more than one department without unnecessarily creating duplicate course records.
- **FR-23:** Maintain curriculum versions to accommodate changes in programme requirements across admission years.
- **FR-24:** Store prerequisite relationships between courses based on verified academic rules.
- **FR-25:** Allow authorized academic staff to update course and curriculum information.
- **FR-26:** Maintain course offerings for specific academic periods and sections.
- **FR-27:** Preserve historical course and curriculum information required to interpret previous student academic records.

**Academic Registration and Performance Management**

- **FR-28:** Allow authorized users to record or import student course registrations.
- **FR-29:** Associate each registration with the relevant student, course offering, and academic period.
- **FR-30:** Record assessment components and their corresponding marks where authorized data are available.
- **FR-31:** Maintain final course results according to the grading rules approved by the university.
- **FR-32:** Allow authorized lecturers or academic staff to enter or update assessment information within their assigned permissions.
- **FR-33:** Allow students to view their recorded academic results.
- **FR-34:** Maintain separate records for repeated course attempts rather than overwriting previous attempts.
- **FR-35:** Calculate relevant academic performance indicators, such as semester GPA and cumulative GPA, when the required official grading information is available.
- **FR-36:** Identify failed, repeated, completed, and outstanding courses using the applicable academic rules.

**Academic Performance Prediction**

- **FR-37:** Allow authorized users to request an academic performance prediction for an eligible CS student.
- **FR-38:** Retrieve the required academic information for prediction from authorized student records.
- **FR-39:** Validate prediction input data before submitting them to the prediction model.
- **FR-40:** Apply an approved machine-learning model to estimate the selected academic performance outcome.
- **FR-41:** Present the predicted result in an understandable format.
- **FR-42:** Provide an explanation of relevant input factors where the selected model and explanation method support it.
- **FR-43:** Record the prediction generation date and the model version used.
- **FR-44:** Allow authorized users to review available historical prediction records.
- **FR-45:** Inform users when a prediction cannot be generated because of missing data, unavailable models, or scope restrictions.
- **FR-46:** Clearly distinguish predicted performance from official academic results.
- **FR-47:** Support evaluation of the prediction model using appropriate performance measures, including precision, recall, F1-score, and confusion matrix for categorical targets, and mean absolute error and root mean squared error for numeric targets such as semester GPA.
- **FR-48:** Prevent the prediction module from presenting unsupported predictions for IT and IS students in the initial implementation.

**Academic Workload Intelligence**

- **FR-49:** Calculate the total registered credit hours for a student in an academic period.
- **FR-50:** Analyze the combination of courses registered by an eligible student.
- **FR-51:** Identify possible workload concerns based on approved course information and defined workload criteria.
- **FR-52:** Detect timetable overlaps among registered courses when timetable information is available.
- **FR-53:** Detect examination schedule conflicts.
- **FR-54:** Identify assignment and assessment deadline concentrations.
- **FR-55:** Consider repeated courses and prerequisite-related academic difficulties when relevant information is available.
- **FR-56:** Present workload warnings with explanations identifying the courses, dates, or conditions responsible.
- **FR-57:** Provide suggestions for reducing identified workload pressure where a feasible alternative exists.
- **FR-58:** Allow authorized academic staff to review relevant workload information.

**Academic Advising**

- **FR-59:** Allow students to request academic guidance through the system.
- **FR-60:** Retrieve the student's authorized academic information when responding to a request.
- **FR-61:** Identify outstanding courses and unmet programme requirements.
- **FR-62:** Check course prerequisite requirements using verified curriculum information.
- **FR-63:** Provide course-selection guidance based on the student's academic progress and applicable programme requirements.
- **FR-64:** Provide guidance concerning repeated courses and outstanding academic requirements.
- **FR-65:** Identify possible academic progression or graduation-delay concerns when sufficient information is available.
- **FR-66:** Explain the academic rules or student information supporting a recommendation.
- **FR-67:** Refer exceptional or ambiguous academic cases to an authorized academic advisor.
- **FR-68:** Allow authorized academic advisors to review relevant student progress and advising information.

**Personalized Study Planning**

- **FR-69:** Allow eligible CS students to create a personalized study plan.
- **FR-70:** Allow students to enter study tasks, deadlines, estimated durations, and course associations.
- **FR-71:** Allow students to specify their available study periods.
- **FR-72:** Generate a suggested study schedule based on available time and task requirements.
- **FR-73:** Identify study plans that contain conflicting or unrealistic task schedules.
- **FR-74:** Allow students to modify, update, and monitor their study plans.
- **FR-75:** Display task completion status and identify outstanding tasks.
- **FR-76:** Provide study-planning suggestions based on upcoming assessments and identified academic priorities.

**Reporting and Analytics**

- **FR-77:** Generate student academic progress reports.
- **FR-78:** Generate course registration and performance summaries.
- **FR-79:** Present relevant academic workload summaries.
- **FR-80:** Provide prediction evaluation reports to authorized users.
- **FR-81:** Generate department-level aggregated academic reports where authorized.
- **FR-82:** Allow authorized users to filter reports by academic period, department, programme, course, or other applicable criteria.
- **FR-83:** Restrict access to reports containing identifiable student information.
- **FR-84:** Support export of permitted reports in an appropriate format.
- **FR-85:** Present relevant academic information through tables, charts, and summary indicators.

**Notification Management**

- **FR-86:** Generate in-application notifications for relevant academic events.
- **FR-87:** Notify eligible students about newly available academic warnings or recommendations.
- **FR-88:** Provide study-plan reminders where the study planner is enabled.
- **FR-89:** Allow users to view and mark notifications as read.
- **FR-90:** Restrict notification access to the intended recipient.

**Academic Field and Programme Selection Guidance**

- **FR-91:** Maintain a configurable catalogue of academic fields and programmes officially available in each placement cycle, including descriptions and approved requirements.
- **FR-92:** Support Stage One field-selection guidance for all eligible students participating in the university-wide field-selection process, without restricting guidance to a particular freshman stream or faculty.
- **FR-93:** Collect and maintain student preferences and interests for advisory comparisons.
- **FR-94:** Evaluate Stage One eligibility and guidance criteria using the official, versioned university policy applicable to the student's placement cycle.
- **FR-95:** Enable Stage Two programme-selection guidance only for students recorded as having selected Pre-Engineering and who are required to choose a specific Engineering programme.
- **FR-96:** Evaluate Stage Two guidance using only programme options, academic results, thresholds, and rules verified from the official placement policy for that cohort.
- **FR-97:** Present the basis of each recommendation, including the criteria and policy version used.
- **FR-98:** Keep system recommendations separate from official placement decisions and record an official decision only when entered or imported by an authorized institutional user.
- **FR-99:** Allow authorized placement personnel to maintain approved field/programme information, policy versions, placement cycles, and eligibility criteria.
- **FR-100:** Prevent definitive eligibility results or recommendations when required policy information is missing, outdated, or unverified.

**Prediction Targets and Early Warning**

- **FR-101:** Support a course-level prediction task that estimates the risk or likely outcome for an individual registered CS course, when suitable course-level historical examples and authorized input data are available.
- **FR-102:** Support a separate semester-level prediction task that estimates an overall semester performance measure, such as semester GPA or an institutionally approved performance category, when suitable data are available.
- **FR-103:** Maintain separate target definitions, model versions, input validation, and evaluation results for the course-level and semester-level prediction tasks where separate models are required.
- **FR-104:** Determine the prediction time point and input variables from the verified assessment schedule and dataset, and exclude information recorded after the prediction point or target outcome to prevent data leakage.
- **FR-105:** Provide advisory early-warning indicators for eligible CS students when a validated prediction identifies possible academic risk at the defined prediction point, presenting them for review by the student and authorized advisor and not as a definitive outcome.

Prediction target definitions and prediction time points will be fixed only after the authorized dataset and assessment calendar have been examined. Selection guidance is rule-based and is not a machine-learning task.

## 3.3 Product Functions

The product functions summarize the services defined in the functional requirements.

**Table 3.1: Product functions and main capabilities**

| Product function | Main capability |
|---|---|
| User management | Authenticate users and manage accounts, roles, permissions, and access. |
| Student information management | Maintain authorized student profiles and academic histories. |
| Academic structure management | Maintain departments, programmes, courses, curricula, prerequisites, and offerings. |
| Staged selection guidance | Provide university-wide Stage One field guidance and conditional Stage Two guidance only for students who selected Pre-Engineering. |
| Academic performance prediction | Provide separate course-level and semester-level estimates for the validated CS scope, and advisory early-warning indicators for review. |
| Workload intelligence | Summarize credit load and identify supported timetable, examination, and assessment conflicts. |
| Academic advising | Explain verified academic rules and provide recommendations for human review. |
| Personalized study planning | Allow eligible CS students to create and edit study schedules. |
| Reporting and analytics | Generate role-appropriate student, course, and departmental summaries. |
| Notifications | Deliver relevant warnings, recommendations, and reminders to authorized recipients. |
| Department-specific services | Provide advanced features for CS and selected foundational services for IT and IS, as summarized below. |

**Table 3.2: Feature availability by department**

| Product function | CS | IT | IS |
|---|---|---|---|
| Student profile, academic records, course information | Full | Basic | Basic |
| Progress monitoring and rule-based guidance | Full | Basic / verified rules | Basic / verified rules |
| Performance prediction | Full, subject to data validation | Not initially enabled | Not initially enabled |
| Academic advising | Advanced | Limited | Limited |
| Workload analysis | Advanced | Basic indicators | Basic indicators |
| Personalized study planning | Full | Not initially enabled | Not initially enabled |
| Advanced analytics | Full | Not initially enabled | Not initially enabled |

All departments use one application and database. Feature availability and access are controlled by role and department permissions.

## 3.4 Principal Actors

An actor is a user or external system that interacts with the application.

- **Student:** Views personal academic records, monitors progress, requests permitted guidance, reviews notifications, and uses workload or study-planning functions where enabled. Eligible students may use the applicable selection-guidance stage.
- **Lecturer / Instructor:** Accesses assigned course information and manages assessment information within approved permissions. Access to student records is limited to assigned academic responsibilities.
- **Academic Advisor:** Reviews assigned students' progress, considers warnings and recommendations, explains academic requirements, and provides human guidance.
- **Department Head:** Reviews authorized departmental summaries, performance trends, and relevant course or workload reports. Identifiable student information is accessible only where institutionally authorized.
- **System Administrator:** Manages accounts, roles, permissions, configuration, technical operation, and audit or backup procedures. Technical administration does not automatically authorize changes to official academic records.
- **Authorized University Placement Personnel:** Maintain verified placement-cycle information and policy versions, review selection guidance, and record official decisions only where institutional authority is assigned.
- **External Academic Data Source:** An approved university source may provide student, course, registration, or result information. This is a possible data source, not a claim that a live integration already exists; controlled entry or approved imports may be used.

## 3.5 General Constraints

The system is subject to the following constraints:

- **Institutional Academic Rules:** Grading, curricula, prerequisites, credit limits, programme requirements, and placement policies must come from current approved university sources. Missing thresholds or rules must not be inferred.
- **Department-Specific Feature Scope:** The platform supports CS, IT, and IS, but advanced prediction, workload analysis, and personalized study planning initially focus on CS. IT and IS receive selected foundational services.
- **Academic Data Availability:** Prediction and advanced analytics depend on sufficient authorized historical records. Synthetic or external data must be labelled and cannot establish real Hawassa University model performance.
- **Data Accuracy and Completeness:** Incorrect or incomplete profiles, results, course information, timetables, or assessment schedules may affect system outputs; validation and verification are required.
- **Privacy and Confidentiality:** Academic information must be processed only for approved purposes and made available only to authorized users under institutional privacy and ethics requirements.
- **Technology and Infrastructure:** The planned stack is React, Python/Django with Django REST Framework, and Supabase managed PostgreSQL, with hosting planned on Vercel and Render. Deployment depends on configuration, service availability, and approval.
- **Internet and Network Availability:** Users require network access to the web application; interruptions or hosting outages may affect availability.
- **Machine-Learning Limitations:** Prediction quality depends on the quantity, quality, and representativeness of data. Outputs are estimates and may be incorrect.
- **Time and Resource Limitations:** Development and evaluation must fit the available project period, team capacity, stakeholder access, and computing resources.
- **Human Academic Authority:** The system cannot change official grades, approve exceptions, determine final graduation eligibility, or replace authorized academic decisions.

## 3.6 Assumptions and Dependencies

The design relies on the following conditions, which must be verified during requirements validation and implementation. If a dependency is unavailable, the affected function will be limited and the limitation documented.

**Assumptions**

1. The Faculty of Informatics scope includes CS, IT, and IS, with some verified shared courses.
2. One integrated platform can support the three departments through role and feature permissions.
3. Advanced features initially focus on CS; IT and IS receive selected basic services.
4. Authorized academic information can be obtained through approved entry, imports, or institutional data access.
5. Current curricula and regulations can be obtained to define prerequisites and programme requirements.
6. Users can access the application through supported web browsers.
7. Advisors retain responsibility for decisions requiring human judgment.
8. Suitable historical CS records may be available for prediction, subject to approval and data-quality assessment.

**Dependencies**

- **Curriculum information:** Verified course codes, credits, programme structures, prerequisites, and curriculum versions.
- **Student records:** Authorized academic histories, registrations, and results for progress monitoring and prediction.
- **Placement policy:** Current university-wide field lists and the Engineering options available to students who selected Pre-Engineering, including verified timing and eligibility criteria.
- **Assessment and timetable data:** Reliable examination schedules, deadlines, and timetable information for workload checks.
- **Institutional approval:** Permission and, where applicable, ethical approval for processing student records.
- **Development and hosting services:** React, Django, Django REST Framework, Supabase, Vercel, Render, and suitable Python data-analysis libraries.
- **Academic staff participation:** Verification of rules and review of system recommendations.
- **Data quality and network access:** Consistent records and connectivity for the hosted application.

## 3.7 Non-Functional Requirements

Non-functional requirements define the quality attributes and operational conditions of the proposed system.

**Usability**

- **NFR-01:** The system shall provide a clear and understandable user interface.
- **NFR-02:** The system shall provide role-appropriate navigation and dashboards.
- **NFR-03:** The system shall use consistent labels, controls, and navigation patterns.
- **NFR-04:** The system shall provide understandable messages when users make invalid requests or encounter errors.
- **NFR-05:** Academic warnings and recommendations shall include explanations of their underlying reasons where possible.
- **NFR-06:** The system shall distinguish official academic records from predictions and system-generated recommendations.
- **NFR-07:** The interface shall be responsive and usable on common desktop, tablet, and mobile screen sizes.

**Performance**

- **NFR-08:** The system shall process ordinary user requests within a reasonable response time under the expected project workload.
- **NFR-09:** The system shall retrieve student academic information without unnecessary database operations.
- **NFR-10:** The system shall perform workload calculations and academic rule checks efficiently for supported student records.
- **NFR-11:** Prediction requests shall return results within a reasonable period after required input validation and model execution.
- **NFR-12:** The system shall provide feedback when a requested operation requires additional processing time.

**Security**

- **NFR-13:** The system shall require authentication before granting access to protected functions.
- **NFR-14:** The system shall enforce role-based and department-aware authorization.
- **NFR-15:** Passwords shall be stored using a secure password-hashing mechanism.
- **NFR-16:** Communication between users and the deployed application shall use an encrypted connection.
- **NFR-17:** The system shall prevent unauthorized users from accessing or modifying student academic records.
- **NFR-18:** The system shall validate user input on the server side.
- **NFR-19:** The system shall protect sensitive information from unnecessary exposure in error messages and application logs.
- **NFR-20:** Important security and administrative actions shall be recorded in protected audit logs.

**Reliability**

- **NFR-21:** The system shall maintain the consistency of stored academic records.
- **NFR-22:** The system shall handle invalid or incomplete input without corrupting existing records.
- **NFR-23:** The system shall provide clear error messages when an operation fails.
- **NFR-24:** Database transactions shall protect important operations against partial updates.
- **NFR-25:** The system shall support regular database backup and recovery procedures.
- **NFR-26:** The system shall preserve historical academic attempts and prediction records where required.

**Maintainability**

- **NFR-27:** The system shall be developed using a modular structure.
- **NFR-28:** The system shall separate user-interface logic, business rules, data access, and prediction logic.
- **NFR-29:** The source code shall follow consistent naming and documentation practices.
- **NFR-30:** Academic rules and curriculum information should be configurable where practical rather than permanently embedded in source code.
- **NFR-31:** The system shall support testing of individual modules without requiring the entire application to be executed for every test.

**Scalability**

- **NFR-32:** The system design shall support the addition of further students, courses, and academic periods without requiring a complete redesign.
- **NFR-33:** The database design shall support the three departments through shared academic entities and department-specific relationships.
- **NFR-34:** The architecture shall allow additional analytical functions to be introduced in future versions.
- **NFR-35:** The system shall allow individual modules to be optimized or separated if future usage justifies it.

**Accuracy and Explainability**

- **NFR-36:** Academic progress calculations shall use verified curriculum and grading rules.
- **NFR-37:** Prediction results shall be evaluated using appropriate machine-learning evaluation measures.
- **NFR-38:** The system shall clearly identify prediction results as estimates rather than official academic outcomes.
- **NFR-39:** Academic recommendations shall be based on verified rules and available student information.
- **NFR-40:** The system shall identify when required data are missing or insufficient to produce a reliable result.
- **NFR-41:** The system shall record the model version used for each stored prediction.

**Compatibility and Portability**

- **NFR-42:** The web application shall support commonly used modern browsers.
- **NFR-43:** The system shall be designed so that it can be deployed in an approved university or hosting environment.
- **NFR-44:** The application shall use documented configuration settings to separate development, testing, and production environments.

**Privacy and Ethical Use**

- **NFR-45:** The system shall collect and process only academic and personal information required for approved functions.
- **NFR-46:** Student information shall be accessible only to authorized users.
- **NFR-47:** Reports shall avoid exposing identifiable student information when aggregated information is sufficient.
- **NFR-48:** Model-generated recommendations shall not be used as the sole basis for high-impact academic decisions.
- **NFR-49:** The system shall provide a way for uncertain or exceptional cases to be reviewed by an authorized academic advisor.
- **NFR-50:** The project shall follow relevant institutional approval, privacy, and research-ethics requirements when using real academic records.

Specific response-time targets will be set and tested after the deployment environment and expected user load are known.

## 3.8 System Models

System models represent the structure, behaviour, and interactions of the proposed system using use case, sequence, activity, and class diagrams.

### 3.8.1 Use Case Models – Use Case Diagram

The proposed system has six principal human actors: Student, Lecturer/Instructor, Academic Advisor, Department Head, System Administrator, and Authorized University Placement Personnel. The External Academic Data Source is shown as an additional system actor; it interacts with the system only when an approved data-import or integration process is available. Stage Two guidance extends Stage One guidance because it is available only to students who selected Pre-Engineering.

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor Student
actor "Lecturer / Instructor" as Lecturer
actor "Academic Advisor" as Advisor
actor "Department Head" as Head
actor "System Administrator" as Admin
actor "Authorized University Placement Personnel" as Placement
actor "External Academic Data Source" as DataSource <<system>>

rectangle "AI-Powered Academic Intelligence & Student Performance Prediction System" {
    usecase "Log in / Log out" as UC_Login
    usecase "View / Manage Student Profile" as UC_Profile
    usecase "View Academic Records" as UC_Records
    usecase "Monitor Academic Progress" as UC_Progress
    usecase "View Courses and Prerequisites" as UC_Courses
    usecase "Request Course-Level Risk Assessment" as UC_CourseRisk
    usecase "Request Semester Performance Prediction" as UC_SemesterPrediction
    usecase "Analyze Academic Workload" as UC_Workload
    usecase "Request Academic Advising" as UC_Advising
    usecase "Create and Manage Study Plan" as UC_StudyPlan
    usecase "Manage Assessment and Results" as UC_Results
    usecase "Generate Academic Reports" as UC_Reports
    usecase "View Notifications" as UC_Notify
    usecase "Manage User Accounts and Roles" as UC_Users
    usecase "Manage Courses and Curriculum" as UC_Curriculum
    usecase "Import Academic Data" as UC_Import
    usecase "Review Audit Information" as UC_Audit
    usecase "Request Stage One University-Wide\nField Guidance" as UC_Field
    usecase "Request Stage Two Pre-Engineering\nProgramme Guidance" as UC_Engineering
    usecase "Manage Placement Cycles and Rules" as UC_Placement
}

Student -- UC_Login
Student -- UC_Profile
Student -- UC_Records
Student -- UC_Progress
Student -- UC_Courses
Student -- UC_CourseRisk
Student -- UC_SemesterPrediction
Student -- UC_Workload
Student -- UC_Advising
Student -- UC_StudyPlan
Student -- UC_Reports
Student -- UC_Notify
Student -- UC_Field
Student -- UC_Engineering

Lecturer -- UC_Login
Lecturer -- UC_Results
Lecturer -- UC_Reports
Lecturer -- UC_Notify

Advisor -- UC_Login
Advisor -- UC_Records
Advisor -- UC_Progress
Advisor -- UC_CourseRisk
Advisor -- UC_SemesterPrediction
Advisor -- UC_Workload
Advisor -- UC_Advising
Advisor -- UC_Reports
Advisor -- UC_Notify

Head -- UC_Login
Head -- UC_Progress
Head -- UC_Reports

Admin -- UC_Login
Admin -- UC_Users
Admin -- UC_Profile
Admin -- UC_Curriculum
Admin -- UC_Import
Admin -- UC_Reports
Admin -- UC_Audit

Placement -- UC_Login
Placement -- UC_Placement
Placement -- UC_Field
Placement -- UC_Engineering
Placement -- UC_Reports

DataSource -- UC_Import

UC_Engineering .> UC_Field : <<extend>>

note right of UC_Engineering
  Available only to students
  who selected Pre-Engineering
  and are eligible for Stage Two.
end note

note bottom of UC_CourseRisk
  Advanced prediction functions
  are initially scoped to CS,
  subject to data availability
  and model validation.
end note
@enduml
```

**Figure 3.1: Use case diagram of the proposed system**

### 3.8.2 Use Case Descriptions

The following tables describe the use cases in Figure 3.1. SUC-004 covers both prediction requests, SUC-008 covers student profiles and assessment results, and SUC-010 covers both selection stages.

**Table 3.3: Use case description: Log in / Log out**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-001 |
| **Use Case Name** | Log in / Log out |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Lecturer, Academic Advisor, Department Head, System Administrator, Placement Personnel |
| **Description** | Verify a user and open the dashboard permitted by the user's role. |
| **Trigger** | The user opens the login page. |
| **Preconditions** | The user has an active account. |
| **Normal Flow** | 1. Enter username and password.<br>2. Submit the credentials.<br>3. System validates the input and verifies the account.<br>4. System retrieves role and department permissions.<br>5. System opens the appropriate dashboard. |
| **Post Conditions** | The user is authenticated and can use permitted functions. |
| **Alternative Flows** | Invalid credentials or missing fields: the system shows an error and returns to the login form.<br>Inactive account: the system shows the account status and denies access. |
| **Exceptions** | The authentication service is unavailable. |
| **Priority** | High |
| **Frequency of Use** | Every session |
| **Business Rules** | As defined in FR-01 to FR-09 |

**Table 3.4: Use case description: View Academic Records**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-002 |
| **Use Case Name** | View Academic Records |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Academic Advisor |
| **Description** | Show registrations, results, and summaries for a student. |
| **Trigger** | The user opens Academic Records. |
| **Preconditions** | The user is authenticated and permitted to view the record. |
| **Normal Flow** | 1. Open Academic Records.<br>2. System identifies the student and checks permission.<br>3. System retrieves the available records.<br>4. System displays registrations, results, and summaries by course and academic period. |
| **Post Conditions** | Authorized academic information is displayed. |
| **Alternative Flows** | Missing or incomplete records: the system identifies what is missing.<br>Unauthorized request: the system denies access. |
| **Exceptions** | The records cannot be retrieved. |
| **Priority** | High |
| **Frequency of Use** | Several times each semester |
| **Business Rules** | As defined in FR-13, FR-15, FR-16, FR-33 |

**Table 3.5: Use case description: Monitor Academic Progress**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-003 |
| **Use Case Name** | Monitor Academic Progress |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Academic Advisor, Department Head |
| **Description** | Compare completed and registered courses with programme requirements. |
| **Trigger** | The user opens Progress. |
| **Preconditions** | A student profile and applicable curriculum are available. |
| **Normal Flow** | 1. Open Progress.<br>2. System retrieves the programme, curriculum version, completed courses, and registrations.<br>3. System compares them with programme requirements.<br>4. System calculates the supported progress indicators.<br>5. System displays completed and outstanding requirements. |
| **Post Conditions** | A progress summary is displayed. |
| **Alternative Flows** | Missing curriculum or results: the system reports the missing information.<br>Case needs interpretation: the system refers it to an authorized advisor. |
| **Exceptions** | The records cannot be retrieved. |
| **Priority** | High |
| **Frequency of Use** | Several times each semester |
| **Business Rules** | As defined in FR-36, FR-61, FR-65 |

**Table 3.6: Use case description: Request Performance Prediction**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-004 |
| **Use Case Name** | Request Performance Prediction |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student (CS), Academic Advisor |
| **Description** | Estimate a course-level or semester-level outcome and explain the estimate. |
| **Trigger** | The user selects a prediction task. |
| **Preconditions** | The student is within the enabled scope, required data are suitable, and an approved model is available. |
| **Normal Flow** | 1. Select course-level or semester-level prediction.<br>2. System checks scope and permissions.<br>3. System retrieves and validates the input data.<br>4. System applies the approved model version.<br>5. System stores the prediction and its context.<br>6. System displays the estimate, explanation, and limitations. |
| **Post Conditions** | An estimate is stored and displayed separately from official results. |
| **Alternative Flows** | Unsupported department: the system explains that prediction is not enabled.<br>Missing or invalid data: the system lists what is needed and makes no prediction. |
| **Exceptions** | The model is unavailable or returns invalid output. |
| **Priority** | High |
| **Frequency of Use** | A few times each semester |
| **Business Rules** | As defined in FR-37 to FR-48, FR-101 to FR-105 |

**Table 3.7: Use case description: Analyze Academic Workload**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-005 |
| **Use Case Name** | Analyze Academic Workload |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Academic Advisor |
| **Description** | Summarize credit load and identify schedule or assessment conflicts. |
| **Trigger** | The user opens Workload. |
| **Preconditions** | Registration data and relevant timetable or assessment data are available. |
| **Normal Flow** | 1. Open Workload for an academic period.<br>2. System retrieves registered courses, credits, timetables, and assessment dates.<br>3. System checks overlaps and deadline concentration.<br>4. System displays the findings with explanations. |
| **Post Conditions** | Workload indicators and detected conflicts are displayed. |
| **Alternative Flows** | Incomplete schedule data: the system shows only supported calculations.<br>No conflict found: the system reports that result. |
| **Exceptions** | The schedule data cannot be retrieved. |
| **Priority** | Medium |
| **Frequency of Use** | Weekly during the semester |
| **Business Rules** | As defined in FR-49 to FR-58 |

**Table 3.8: Use case description: Request Academic Advising**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-006 |
| **Use Case Name** | Request Academic Advising |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Academic Advisor |
| **Description** | Give guidance based on verified academic rules or refer the student to an advisor. |
| **Trigger** | The student submits a question or selects a topic. |
| **Preconditions** | The student is authenticated and relevant rules or records are available. |
| **Normal Flow** | 1. Submit a question or select a topic.<br>2. System identifies the programme and retrieves relevant records.<br>3. System checks verified requirements.<br>4. System displays an explanation and recommendation. |
| **Post Conditions** | Guidance, an advisory recommendation, or a referral is provided. |
| **Alternative Flows** | Unsupported question or unverified rule: the system refers the student to the assigned advisor. |
| **Exceptions** | The rules or records cannot be retrieved. |
| **Priority** | High |
| **Frequency of Use** | Several times each semester |
| **Business Rules** | As defined in FR-59 to FR-68 |

**Table 3.9: Use case description: Create and Manage Study Plan**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-007 |
| **Use Case Name** | Create and Manage Study Plan |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student (CS) |
| **Description** | Build an editable study schedule from tasks and available time. |
| **Trigger** | The student opens Study Plan. |
| **Preconditions** | The student is authenticated and the planner is enabled. |
| **Normal Flow** | 1. Enter tasks, courses, deadlines, and estimated durations.<br>2. Enter available study periods.<br>3. System checks feasibility and proposes a schedule.<br>4. System highlights overloaded periods.<br>5. Revise and save the plan. |
| **Post Conditions** | An editable plan is saved. |
| **Alternative Flows** | Missing task details: the system requests correction.<br>Insufficient time: the system highlights the conflict and allows revision. |
| **Exceptions** | The plan cannot be saved. |
| **Priority** | Medium |
| **Frequency of Use** | Weekly |
| **Business Rules** | As defined in FR-69 to FR-76 |

**Table 3.10: Use case description: Manage Academic Information**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-008 |
| **Use Case Name** | Manage Academic Information |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | System Administrator, Lecturer |
| **Description** | Create or update student profiles, assessments, and results. |
| **Trigger** | The user selects a record to add or change. |
| **Preconditions** | The user has permission for the requested operation. |
| **Normal Flow** | 1. Select a record.<br>2. Enter or change the information.<br>3. Submit the change.<br>4. System validates fields and relationships.<br>5. System saves the data and records the action in the audit log.<br>6. System confirms the result. |
| **Post Conditions** | Valid information is saved. |
| **Alternative Flows** | Missing fields or duplicate record: the system reports the problem and does not save.<br>Insufficient permission: the system denies the operation. |
| **Exceptions** | A database error occurs; existing records are not changed. |
| **Priority** | High |
| **Frequency of Use** | Daily during assessment periods |
| **Business Rules** | As defined in FR-10 to FR-14, FR-28 to FR-34 |

**Table 3.11: Use case description: Generate Academic Reports**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-009 |
| **Use Case Name** | Generate Academic Reports |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Lecturer, Academic Advisor, Department Head, System Administrator, Placement Personnel |
| **Description** | Produce a report within the user's permissions. |
| **Trigger** | The user opens Reports. |
| **Preconditions** | The user may access the requested report data. |
| **Normal Flow** | 1. Select the report type and filters.<br>2. System validates permissions and filters.<br>3. System retrieves the permitted information.<br>4. System displays the report.<br>5. Export the report in an allowed format, if needed. |
| **Post Conditions** | A report is displayed or exported. |
| **Alternative Flows** | No matching records: the system shows an empty-result message.<br>Restricted data: the system withholds it. |
| **Exceptions** | The report cannot be generated. |
| **Priority** | Medium |
| **Frequency of Use** | Monthly and at the end of the semester |
| **Business Rules** | As defined in FR-77 to FR-85 |

**Table 3.12: Use case description: Request Selection Guidance**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-010 |
| **Use Case Name** | Request Selection Guidance |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Placement Personnel |
| **Description** | Compare Stage One fields or Stage Two Engineering programmes using verified policy. |
| **Trigger** | The student opens Selection Guidance. |
| **Preconditions** | The placement cycle is identified, and the policy and catalogue are verified. |
| **Normal Flow** | 1. Open Selection Guidance.<br>2. System identifies the placement cycle and confirms Stage One eligibility.<br>3. Enter preferences and interests.<br>4. System evaluates the approved fields using verified criteria.<br>5. System displays an advisory comparison and its policy version.<br>6. If the student selected Pre-Engineering, the system repeats the evaluation for the approved Engineering programmes. |
| **Post Conditions** | An advisory comparison is displayed; no official decision is made. |
| **Alternative Flows** | Student did not select Pre-Engineering: Stage Two stays unavailable.<br>Missing or unverified policy: the system gives no definitive result. |
| **Exceptions** | The policy or academic results cannot be retrieved. |
| **Priority** | High |
| **Frequency of Use** | Once in each placement cycle |
| **Business Rules** | As defined in FR-91 to FR-98, FR-100 |

**Table 3.13: Use case description: Manage Placement Cycles and Rules**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-011 |
| **Use Case Name** | Manage Placement Cycles and Rules |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Placement Personnel |
| **Description** | Maintain placement cycles, fields, Engineering options, and eligibility criteria. |
| **Trigger** | The user selects a placement cycle or policy version. |
| **Preconditions** | The user is authenticated with a placement role. |
| **Normal Flow** | 1. Select a placement cycle or policy version.<br>2. Enter or update fields, options, requirements, and criteria.<br>3. System validates the information.<br>4. System saves it with its version and approval reference.<br>5. System records the action in the audit log and confirms the result. |
| **Post Conditions** | Approved placement information is saved as a versioned record. |
| **Alternative Flows** | Unverified policy: the affected guidance stays unavailable.<br>Invalid data or insufficient permission: the system rejects the change. |
| **Exceptions** | The record cannot be saved. |
| **Priority** | High |
| **Frequency of Use** | Each placement cycle |
| **Business Rules** | As defined in FR-91, FR-98 to FR-100 |

**Table 3.14: Use case description: Manage User Accounts and Roles**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-012 |
| **Use Case Name** | Manage User Accounts and Roles |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | System Administrator |
| **Description** | Create, update, activate, suspend, or deactivate accounts and assign roles. |
| **Trigger** | The administrator selects an account operation. |
| **Preconditions** | The administrator is authenticated. |
| **Normal Flow** | 1. Select an account operation.<br>2. Enter the account details, role, department, and programme.<br>3. System validates the input.<br>4. System saves the change and records it in the audit log.<br>5. System confirms the result. |
| **Post Conditions** | The account is created or updated. |
| **Alternative Flows** | Missing fields or duplicate account: the system reports the problem and does not save. |
| **Exceptions** | The account cannot be saved. |
| **Priority** | High |
| **Frequency of Use** | As needed |
| **Business Rules** | As defined in FR-03 to FR-06, FR-09 |

**Table 3.15: Use case description: Manage Courses and Curriculum**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-013 |
| **Use Case Name** | Manage Courses and Curriculum |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | System Administrator |
| **Description** | Maintain departments, programmes, courses, curricula, prerequisites, and offerings. |
| **Trigger** | The user selects an item of the academic structure. |
| **Preconditions** | The user has permission for the requested operation. |
| **Normal Flow** | 1. Select the item to maintain.<br>2. Enter or change the information.<br>3. System validates fields and relationships.<br>4. System preserves historical information and saves the change.<br>5. System records the action in the audit log and confirms the result. |
| **Post Conditions** | Valid course or curriculum information is saved. |
| **Alternative Flows** | Course equivalence not verified: the system does not treat the course as shared.<br>Missing fields or duplicate record: the system does not save. |
| **Exceptions** | The record cannot be saved. |
| **Priority** | High |
| **Frequency of Use** | Each semester |
| **Business Rules** | As defined in FR-18 to FR-27 |

**Table 3.16: Use case description: Review Audit Information**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-014 |
| **Use Case Name** | Review Audit Information |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | System Administrator |
| **Description** | View protected records of important system actions. |
| **Trigger** | The administrator opens Audit Logs. |
| **Preconditions** | The administrator is permitted to view audit records. |
| **Normal Flow** | 1. Open Audit Logs.<br>2. System verifies permission.<br>3. System retrieves the recorded actions.<br>4. System displays the records. |
| **Post Conditions** | Protected audit records are displayed. |
| **Alternative Flows** | No matching records: the system shows an empty-result message.<br>No permission: the system denies access. |
| **Exceptions** | The audit records cannot be retrieved. |
| **Priority** | Medium |
| **Frequency of Use** | As needed |
| **Business Rules** | As defined in FR-09 |

**Table 3.17: Use case description: Import Academic Data**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-015 |
| **Use Case Name** | Import Academic Data |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | System Administrator, External Academic Data Source |
| **Description** | Load approved academic records from a file or source. |
| **Trigger** | The user selects an approved file or source. |
| **Preconditions** | The user has permission and the file or source is approved. |
| **Normal Flow** | 1. Select the approved file or source.<br>2. System validates its structure and relationships.<br>3. System links records to the student, offering, and period.<br>4. System saves the valid records and records the action in the audit log.<br>5. System reports accepted and rejected records. |
| **Post Conditions** | Valid records are imported and invalid records are reported. |
| **Alternative Flows** | Unapproved source or unsupported format: the system rejects it.<br>Invalid records: the system reports them without changing existing records. |
| **Exceptions** | The import is interrupted; no partial record is saved. |
| **Priority** | High |
| **Frequency of Use** | Each semester |
| **Business Rules** | As defined in FR-28, FR-29 |

**Table 3.18: Use case description: View Notifications**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-016 |
| **Use Case Name** | View Notifications |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Lecturer, Academic Advisor |
| **Description** | Read warnings, recommendations, and reminders sent to the user. |
| **Trigger** | The user opens Notifications. |
| **Preconditions** | The user is authenticated. |
| **Normal Flow** | 1. Open Notifications.<br>2. System retrieves the notifications addressed to the user.<br>3. System displays them.<br>4. Mark notifications as read. |
| **Post Conditions** | Notifications are displayed and may be marked as read. |
| **Alternative Flows** | No notifications: the system shows an empty-result message. |
| **Exceptions** | The notifications cannot be retrieved. |
| **Priority** | Medium |
| **Frequency of Use** | Daily |
| **Business Rules** | As defined in FR-86 to FR-90 |

**Table 3.19: Use case description: View Courses and Prerequisites**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-017 |
| **Use Case Name** | View Courses and Prerequisites |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Show course information and verified prerequisites. |
| **Trigger** | The student opens Courses. |
| **Preconditions** | The student is authenticated and verified course information is available. |
| **Normal Flow** | 1. Open Courses and select a course.<br>2. System retrieves the code, title, credit hours, and verified prerequisites for the student's curriculum version.<br>3. System displays the information. |
| **Post Conditions** | Course information and verified prerequisites are displayed. |
| **Alternative Flows** | Prerequisite missing or unverified: the system says so and does not assume one. |
| **Exceptions** | The course information cannot be retrieved. |
| **Priority** | Medium |
| **Frequency of Use** | Each registration period |
| **Business Rules** | As defined in FR-20, FR-24 |

### 3.8.3 Sequence Diagrams

Sequence diagrams show how actors and system components communicate over time. The main scenarios are shown below.

Figure 3.2 shows the policy-controlled flow for Stage One and the conditional activation of Stage Two (SUC-010).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Web Interface
    participant Service as Selection Guidance Service
    participant Policy as Approved Policy Store
    participant DB as Academic Database
    Student->>UI: Open selection guidance
    UI->>Service: Request guidance for placement cycle
    Service->>Policy: Retrieve active policy and catalogue
    Policy-->>Service: Verified Stage One rules and fields
    Service->>DB: Retrieve eligibility data and preferences
    DB-->>Service: Student academic data and preferences
    Service->>Service: Evaluate Stage One criteria
    Service-->>UI: Field comparisons and advisory results
    UI-->>Student: Display Stage One guidance
    alt Student selected Pre-Engineering and Stage Two is open
        Student->>UI: Request programme guidance
        UI->>Service: Request Stage Two evaluation
        Service->>Policy: Retrieve verified Stage Two rules
        Policy-->>Service: Programme options and criteria
        Service->>DB: Retrieve required approved academic results
        DB-->>Service: Available student results
        Service->>Service: Evaluate Stage Two criteria
        Service-->>UI: Advisory programme comparison
        UI-->>Student: Display Stage Two guidance
    else Stage Two conditions not met
        Service-->>UI: Stage Two unavailable with explanation
        UI-->>Student: Display explanation
    end
```

**Figure 3.2: Staged selection guidance sequence diagram**

Figure 3.3 shows the interaction between a user, the login interface, the authentication service, and the user database (SUC-001).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Login Interface
    participant Auth as Authentication Service
    participant DB as User Database

    Student->>UI: Open login page
    UI-->>Student: Display login form
    Student->>UI: Submit username and password
    UI->>Auth: Send credentials
    Auth->>DB: Retrieve account information
    DB-->>Auth: Return account and password hash
    Auth->>Auth: Verify credentials and account status

    alt Valid credentials and active account
        Auth-->>UI: Authentication successful
        UI-->>Student: Display student dashboard
    else Invalid credentials or inactive account
        Auth-->>UI: Authentication failed
        UI-->>Student: Display error message
    end
```

**Figure 3.3: Student login sequence diagram**

Figure 3.4 shows how an eligible student requests a prediction and how the system retrieves, validates, and processes the academic data (SUC-004).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant Auth as Authorization Service
    participant Academic as Academic Data Service
    participant ML as Prediction Service
    participant DB as Database

    Student->>UI: Request performance prediction
    UI->>API: Submit prediction request
    API->>Auth: Verify identity, role and department
    Auth-->>API: Authorization result

    alt Student is eligible
        API->>Academic: Retrieve required academic data
        Academic->>DB: Query academic records
        DB-->>Academic: Return academic data
        Academic-->>API: Return validated input data
        API->>ML: Submit prepared prediction input
        ML->>ML: Apply approved model
        ML-->>API: Return prediction and model metadata
        API->>DB: Save prediction record
        DB-->>API: Confirm storage
        API-->>UI: Return prediction and explanation
        UI-->>Student: Display prediction as an estimate
    else Student is not eligible
        API-->>UI: Return scope or authorization message
        UI-->>Student: Display unavailable feature message
    end
```

**Figure 3.4: Academic performance prediction sequence diagram**

Figure 3.5 shows how the system uses academic records and verified curriculum rules to give guidance (SUC-006).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Advising Interface
    participant API as Application API
    participant Academic as Academic Data Service
    participant Rules as Academic Rule Engine
    participant Advice as Advising Service
    participant DB as Database

    Student->>UI: Submit academic question
    UI->>API: Send advising request
    API->>Academic: Retrieve student and programme information
    Academic->>DB: Query records and curriculum
    DB-->>Academic: Return academic information
    Academic-->>API: Provide authorized data
    API->>Rules: Evaluate applicable academic rules
    Rules-->>API: Return rule evaluation
    API->>Advice: Prepare recommendation
    Advice->>Advice: Generate explanation and check scope
    Advice-->>API: Return recommendation or referral
    API-->>UI: Send advising response
    UI-->>Student: Display guidance and explanation
```

**Figure 3.5: Academic advising sequence diagram**

Figure 3.6 shows how the system uses course and schedule information to identify workload concerns (SUC-005).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant Academic as Academic Data Service
    participant Workload as Workload Analysis Service
    participant DB as Database

    Student->>UI: Request workload analysis
    UI->>API: Submit workload request
    API->>Academic: Retrieve current registrations
    Academic->>DB: Query registrations and course information
    DB-->>Academic: Return course data
    Academic->>DB: Query timetables and assessments
    DB-->>Academic: Return schedule data
    Academic-->>API: Provide academic and schedule data
    API->>Workload: Analyze workload and conflicts
    Workload->>Workload: Check credit load and schedule overlaps
    Workload->>Workload: Evaluate assessment concentration
    Workload-->>API: Return workload findings
    API-->>UI: Send analysis results
    UI-->>Student: Display warnings and explanations
```

**Figure 3.6: Workload analysis sequence diagram**

### 3.8.4 Activity Diagrams

Activity diagrams show the workflow of a process, including its activities, decisions, and alternative paths.

Figure 3.7 shows the Stage One process and the conditional Stage Two process; guidance is withheld when policy information is not verified.

```mermaid
flowchart TD
    A([Start]) --> B[Student opens selection guidance]
    B --> C[Load placement cycle and approved policy]
    C --> D{Policy and field catalogue verified?}
    D -- No --> E[Explain that guidance is unavailable]
    E --> Z([End])
    D -- Yes --> F{Eligible for Stage One?}
    F -- No --> G[Display eligibility explanation]
    G --> Z
    F -- Yes --> H[Collect preferences and approved academic information]
    H --> I[Evaluate university-wide field criteria]
    I --> J[Display advisory field comparisons]
    J --> K{Student selected Pre-Engineering?}
    K -- No --> L[Keep Stage Two disabled]
    L --> Z
    K -- Yes --> M{Stage Two policy and required results verified?}
    M -- No --> N[Explain Stage Two information is unavailable]
    N --> Z
    M -- Yes --> O[Evaluate approved Engineering programme criteria]
    O --> P[Display advisory programme comparisons]
    P --> Q[Refer official placement to university process]
    Q --> Z
```

**Figure 3.7: Staged field and programme selection activity diagram**

Figure 3.8 shows how the system verifies credentials and account status before granting access.

```mermaid
flowchart TD
    A([Start]) --> B[Open login page]
    B --> C[Enter username and password]
    C --> D[Submit credentials]
    D --> E{Credentials valid?}
    E -- No --> F[Display authentication error]
    F --> C
    E -- Yes --> G{Account active?}
    G -- No --> H[Display account status message]
    H --> Z([End])
    G -- Yes --> I[Retrieve user role and department]
    I --> J[Open appropriate dashboard]
    J --> Z
```

**Figure 3.8: Student login activity diagram**

Figure 3.9 shows the steps required to generate an academic performance prediction.

```mermaid
flowchart TD
    A([Start]) --> B[Student requests prediction]
    B --> C[Verify identity and permissions]
    C --> D{Eligible for prediction?}
    D -- No --> E[Display feature unavailable message]
    E --> Z([End])
    D -- Yes --> F[Retrieve academic records]
    F --> G[Validate input data]
    G --> H{Data sufficient and valid?}
    H -- No --> I[Display missing or invalid data message]
    I --> Z
    H -- Yes --> J[Prepare model input]
    J --> K[Execute approved prediction model]
    K --> L{Prediction successful?}
    L -- No --> M[Display prediction service error]
    M --> Z
    L -- Yes --> N[Store prediction and model version]
    N --> O[Prepare explanation]
    O --> P[Display prediction as an estimate]
    P --> Z([End])
```

**Figure 3.9: Academic performance prediction activity diagram**

Figure 3.10 shows how the system responds to a student's academic question.

```mermaid
flowchart TD
    A([Start]) --> B[Student submits advising request]
    B --> C[Identify department and programme]
    C --> D[Retrieve academic records]
    D --> E[Retrieve verified curriculum rules]
    E --> F{Required information available?}
    F -- No --> G[Explain missing information]
    G --> Z([End])
    F -- Yes --> H[Evaluate prerequisites and programme requirements]
    H --> I{Can system provide supported guidance?}
    I -- No --> J[Refer student to academic advisor]
    J --> Z
    I -- Yes --> K[Prepare recommendation]
    K --> L[Explain supporting academic rules]
    L --> M[Display guidance to student]
    M --> Z([End])
```

**Figure 3.10: Academic advising activity diagram**

Figure 3.11 shows how a personalized study plan is created and reviewed.

```mermaid
flowchart TD
    A([Start]) --> B[Student opens study planner]
    B --> C{Feature enabled for student?}
    C -- No --> D[Display unavailable feature message]
    D --> Z([End])
    C -- Yes --> E[Enter study tasks and deadlines]
    E --> F[Enter estimated task durations]
    F --> G[Specify available study periods]
    G --> H[Validate task and time information]
    H --> I{Information valid?}
    I -- No --> J[Request correction]
    J --> E
    I -- Yes --> K[Generate suggested study schedule]
    K --> L{Schedule feasible?}
    L -- No --> M[Identify overloaded periods and conflicts]
    M --> N[Allow student to revise plan]
    N --> K
    L -- Yes --> O[Review suggested plan]
    O --> P[Save study plan]
    P --> Q[Display saved plan]
    Q --> Z([End])
```

**Figure 3.11: Personalized study planning activity diagram**

### 3.8.5 Class Diagram

The class diagram identifies the principal classes, their attributes, operations, and relationships at the analysis level. Figure 3.12 is presented in parts for readability; a class shown without attributes is defined in another part.

```mermaid
classDiagram
class User {
        +int userId
        +string username
        +string passwordHash
        +string email
        +string accountStatus
        +authenticate()
        +logout()
    }
class Role {
        +int roleId
        +string roleName
        +string description
    }
class Department {
        +int departmentId
        +string departmentCode
        +string departmentName
    }
class Programme {
        +int programmeId
        +string programmeCode
        +string programmeName
    }
class Student {
        +int studentId
        +string studentNumber
        +string fullName
        +int admissionYear
        +string academicStatus
        +viewAcademicRecord()
        +viewProgress()
    }
class CurriculumVersion {
        +int curriculumVersionId
        +string versionName
        +int effectiveYear
    }
class CurriculumCourse {
        +int curriculumCourseId
        +string requirementType
        +int recommendedYear
    }
class Course {
        +int courseId
        +string courseCode
        +string courseTitle
        +decimal creditHours
    }
class CoursePrerequisite {
        +int prerequisiteId
        +bool isVerified
    }
User "*" -- "*" Role : has
Department "1" -- "*" Programme : administers
Programme "1" -- "*" Student : includes
Programme "1" -- "*" CurriculumVersion : maintains
CurriculumVersion "1" -- "*" CurriculumCourse : contains
Course "1" -- "*" CurriculumCourse : referenced by
Course "1" -- "*" CoursePrerequisite : has prerequisite
Course "1" -- "*" CoursePrerequisite : is prerequisite for
User "1" -- "0..1" Student : account of
User "*" -- "0..1" Department : has access to
Student "*" -- "0..1" CurriculumVersion : follows
Student "*" -- "*" User : advised by
```

**Figure 3.12: Proposed system class diagram (Part 1 of 6: users, academic organization, and curriculum)**

```mermaid
classDiagram
class AcademicPeriod {
        +int periodId
        +string academicYear
        +string semester
        +date startDate
        +date endDate
    }
class CourseOffering {
        +int offeringId
        +string section
    }
class Registration {
        +int registrationId
        +string registrationStatus
    }
class Assessment {
        +int assessmentId
        +string assessmentTitle
        +string assessmentType
        +float weight
        +date dueDate
    }
class AssessmentScore {
        +int scoreId
        +float marksObtained
        +datetime recordedAt
    }
class Result {
        +int resultId
        +float score
        +string grade
        +datetime recordedAt
    }
Course "1" -- "*" CourseOffering : delivered as
AcademicPeriod "1" -- "*" CourseOffering : contains
Student "1" -- "*" Registration : makes
CourseOffering "1" -- "*" Registration : receives
CourseOffering "1" -- "*" Assessment : has
Registration "1" -- "0..1" Result : receives
Registration "1" -- "*" AssessmentScore : has
Assessment "1" -- "*" AssessmentScore : scored in
class Course
class Student
```

**Figure 3.12: Proposed system class diagram (Part 2 of 6: course offerings, registrations, and results)**

```mermaid
classDiagram
class Prediction {
        +int predictionId
        +string predictedOutcome
        +float probability
        +string predictionTask
        +datetime generatedAt
    }
class PredictionModelVersion {
        +int modelVersionId
        +string versionCode
        +string predictionTask
        +string targetDefinition
    }
class StudyPlan {
        +int planId
        +string status
        +date startDate
        +date endDate
        +createPlan()
        +updatePlan()
    }
class StudyTask {
        +int taskId
        +string taskTitle
        +datetime dueAt
        +int estimatedMinutes
        +string taskStatus
    }
class TimetableEvent {
        +int eventId
        +datetime startAt
        +datetime endAt
        +string eventType
    }
Student "1" -- "*" Prediction : has
Registration "0..1" -- "*" Prediction : course-level target
Student "1" -- "*" StudyPlan : owns
StudyPlan "1" -- "*" StudyTask : contains
CourseOffering "1" -- "*" TimetableEvent : schedules
AcademicPeriod "1" -- "*" Prediction : target period
PredictionModelVersion "1" -- "*" Prediction : produces
class AcademicPeriod
class CourseOffering
class Student
class Registration
```

**Figure 3.12: Proposed system class diagram (Part 3 of 6: prediction and study planning)**

```mermaid
classDiagram
class AdvisoryRecord {
        +int advisoryId
        +string category
        +string recommendation
        +datetime createdAt
    }
class Notification {
        +int notificationId
        +string message
        +datetime createdAt
        +bool isRead
    }
class AuditLog {
        +int auditId
        +string action
        +datetime createdAt
    }
Student "1" -- "*" AdvisoryRecord : receives
User "1" -- "*" AdvisoryRecord : creates
User "1" -- "*" Notification : receives
User "1" -- "*" AuditLog : performs
class User
class Student
```

**Figure 3.12: Proposed system class diagram (Part 4 of 6: advisory records, notifications, and audit)**

```mermaid
classDiagram
class PlacementCycle {
        +int placementCycleId
        +string academicYear
        +string status
        +date stageOneStart
        +date stageOneEnd
        +date stageTwoStart
        +date stageTwoEnd
    }
class AcademicField {
        +int fieldId
        +string fieldCode
        +string fieldName
        +string description
    }
class EngineeringProgrammeOption {
        +int optionId
        +string programmeCode
        +string programmeName
        +string availabilityStatus
    }
class PlacementPolicyVersion {
        +int policyVersionId
        +string versionCode
        +date effectiveFrom
        +date effectiveTo
        +string approvalReference
    }
class StudentPreference {
        +int preferenceId
        +int preferenceRank
        +string preferenceStage
    }
PlacementCycle "1" -- "*" AcademicField : makes available
AcademicField "1" -- "*" StudentPreference : selected as field preference
EngineeringProgrammeOption "1" -- "*" StudentPreference : selected as programme preference
PlacementCycle "1" -- "*" EngineeringProgrammeOption : makes available
PlacementCycle "1" -- "*" PlacementPolicyVersion : governed by
Student "1" -- "*" StudentPreference : records
class Student
```

**Figure 3.12: Proposed system class diagram (Part 5 of 6: placement cycles, options, policies, and preferences)**

```mermaid
classDiagram
class EligibilityEvaluation {
        +int evaluationId
        +string stage
        +string outcome
        +datetime evaluatedAt
        +string explanation
    }
class PlacementRecommendation {
        +int recommendationId
        +string stage
        +string recommendationText
        +datetime createdAt
    }
class OfficialPlacementDecision {
        +int decisionId
        +string decisionStatus
        +datetime recordedAt
    }
Student "1" -- "*" EligibilityEvaluation : evaluated for
PlacementPolicyVersion "1" -- "*" EligibilityEvaluation : applies
Student "1" -- "*" PlacementRecommendation : receives
EligibilityEvaluation "1" -- "*" PlacementRecommendation : supports
Student "1" -- "*" OfficialPlacementDecision : may receive
PlacementCycle "1" -- "*" OfficialPlacementDecision : belongs to
User "1" -- "*" OfficialPlacementDecision : records (authorized placement role)
class User
class PlacementCycle
class Student
class PlacementPolicyVersion
```

**Figure 3.12: Proposed system class diagram (Part 6 of 6: eligibility evaluation, recommendation, and decision)**
