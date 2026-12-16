# CHAPTER THREE
# SYSTEM ANALYSIS AND REQUIREMENTS ENGINEERING

## 3.1 Introduction

This chapter presents the system analysis and requirements engineering of the proposed **AI-Powered Academic Intelligence & Student Performance Prediction System**. It identifies the functional and non-functional requirements, describes the major functions of the proposed system, identifies the principal actors, and explains the constraints, assumptions, and dependencies that influence its development and operation. It also presents the system models that describe the proposed system's interactions, processes, and structural organization.

The proposed system is designed as a web-based academic intelligence and decision-support platform for the Faculty of Informatics at Hawassa University, together with a separate university-wide, two-stage field and programme selection guidance component. The faculty consists of three departments: Computer Science (CS), Information Technology (IT), and Information Systems (IS). Although these departments have distinct academic programmes, they share several courses and have related academic requirements.

The system will serve all three departments through one integrated platform. The selection-guidance component is institution-wide: Stage One applies to all eligible students in the university-wide field-selection process, while Stage Two applies only to students who selected Pre-Engineering and must choose a specific Engineering programme. However, the implementation scope will not be identical across the departments. Computer Science will receive the complete implementation of the proposed advanced features, including academic performance prediction, workload intelligence, personalized study planning, advanced academic advising, and academic analytics. Information Technology and Information Systems will receive selected basic features, including student academic profiles, shared-course information, basic academic progress monitoring, and limited academic guidance based on verified curriculum and programme requirements.

The system is intended to support students and authorized academic staff in understanding academic progress, identifying potential academic difficulties, evaluating course and semester workload, and making more informed academic decisions. It combines conventional academic information management with rule-based evaluation, workload analysis, machine-learning prediction, and AI-assisted explanations.

The proposed system will not replace academic advisors or university academic decision-making processes. Instead, it will provide information, analysis, and recommendations that can support students and authorized staff. Final decisions concerning registration, academic status, graduation, and other official matters will remain under the authority of the university.

### 3.1.1 Purpose

The purpose of this chapter is to define what the proposed system is expected to do and the conditions under which it should operate. It establishes a common understanding of the system requirements before proceeding to system architecture, database design, implementation, and testing.

Specifically, this chapter aims to:

- Identify the functional requirements of the proposed system.
- Define the services and operations the system should provide.
- Identify the principal actors and their responsibilities.
- Establish the general constraints affecting system development and operation.
- Define the assumptions and external dependencies of the system.
- Specify the non-functional requirements concerning security, performance, usability, reliability, maintainability, and scalability.
- Model the system using use case diagrams, use case descriptions, sequence diagrams, activity diagrams, and a class diagram.

The requirements were informed by an initial online student questionnaire conducted from 11 to 13 December 2026. Fourteen usable responses were analyzed: 13 from Computer Science students and one from an Information Technology student. One incomplete submission was excluded, and no Information Systems response was recorded. The questionnaire explored academic challenges, workload, advising, study-planning practices, and expected system capabilities.

The responses provide preliminary support for several requirement areas. Early-warning functionality and academic progress monitoring were each selected by 10 respondents; academic performance prediction, course-combination/workload analysis, and personalized study planning were each selected by 9. In addition, 13 respondents considered explanations for course-risk predictions useful or very important, and 12 agreed or strongly agreed that an intelligent support system could help identify academic problems earlier. These findings support the inclusion and prioritization of the corresponding requirement groups, including explainable prediction, workload analysis, progress monitoring, and editable study planning.

The questionnaire is not treated as the sole source of requirements or as a representative survey of all target users. Its respondents were concentrated in Computer Science and fourth year, with only one Information Technology response and no Information Systems responses. Requirements concerning official academic rules, placement policy, staff workflows, security, and institutional data must still be verified through authorized documents and consultation with relevant university personnel. The questionnaire does not change the agreed scope or make any feature dependent on a respondent vote.

The requirements defined in this chapter will serve as a reference for system design and implementation. Each major requirement should be traceable to an implemented function and a corresponding test.

## 3.3 Functional Requirements

Functional requirements describe the specific services and operations that the proposed system must provide. They explain how the system should respond to user requests, process academic information, and perform its major functions.

The functional requirements are organized into modules to make them easier to understand, implement, and test.

### 3.3.1 User Authentication and Access Management

This module manages user accounts and controls access to the system. Different users have different responsibilities and permissions.

The system shall:

**FR-01:** Allow registered users to log in using valid authentication credentials.

**FR-02:** Validate user credentials before granting access to protected system functions.

**FR-03:** Allow authorized administrators to create, update, activate, suspend, and deactivate user accounts.

**FR-04:** Support role-based access for students, lecturers/instructors, academic advisors, department heads, and system administrators.

**FR-05:** Associate student accounts with their respective departments and academic programmes.

**FR-06:** Restrict users to information and operations permitted by their assigned roles and departmental access rights.

**FR-07:** Allow users to log out securely.

**FR-08:** Provide an approved password-reset mechanism.

**FR-09:** Record important authentication and account-management activities for auditing purposes.

### 3.3.2 Student Academic Information Management

This module maintains student profiles and academic information required by the system.

The system shall:

**FR-10:** Allow authorized administrators to register student academic profiles.

**FR-11:** Store relevant student information, including institutional student number, name, department, programme, admission year, and academic status, subject to institutional approval.

**FR-12:** Allow authorized users to view and update student information according to their permissions.

**FR-13:** Maintain students' academic histories, including registered courses, completed courses, grades, and semester results.

**FR-14:** Associate students with the correct department, programme, and applicable curriculum version.

**FR-15:** Allow students to view their own academic information.

**FR-16:** Prevent students from accessing another student's private academic records unless explicitly authorized.

**FR-17:** Maintain historical academic records when a student repeats a course or changes academic status.

### 3.3.3 Department, Programme, and Course Management

This module manages the academic structure of the Faculty of Informatics.

The system shall:

**FR-18:** Maintain information about the three departments: Computer Science, Information Technology, and Information Systems.

**FR-19:** Allow authorized administrators to maintain academic programme information.

**FR-20:** Maintain a centralized course catalogue containing course codes, titles, credit hours, and other approved course information.

**FR-21:** Associate courses with the departments and programmes in which they are offered or required.

**FR-22:** Support courses shared by more than one department without unnecessarily creating duplicate course records.

**FR-23:** Maintain curriculum versions to accommodate changes in programme requirements across admission years.

**FR-24:** Store prerequisite relationships between courses based on verified academic rules.

**FR-25:** Allow authorized academic staff to update course and curriculum information.

**FR-26:** Maintain course offerings for specific academic periods and sections.

**FR-27:** Preserve historical course and curriculum information required to interpret previous student academic records.

A course shall only be treated as common across departments after its equivalence has been verified. Similar course names alone shall not be sufficient evidence of equivalence.

### 3.3.4 Academic Registration and Performance Management

This module manages student course registrations and recorded academic performance.

The system shall:

**FR-28:** Allow authorized users to record or import student course registrations.

**FR-29:** Associate each registration with the relevant student, course offering, and academic period.

**FR-30:** Record assessment components and their corresponding marks where authorized data are available.

**FR-31:** Maintain final course results according to the grading rules approved by the university.

**FR-32:** Allow authorized lecturers or academic staff to enter or update assessment information within their assigned permissions.

**FR-33:** Allow students to view their recorded academic results.

**FR-34:** Maintain separate records for repeated course attempts rather than overwriting previous attempts.

**FR-35:** Calculate relevant academic performance indicators, such as semester GPA and cumulative GPA, when the required official grading information is available.

**FR-36:** Identify failed, repeated, completed, and outstanding courses using the applicable academic rules.

### 3.3.5 Academic Performance Prediction

This module is one of the major advanced components of the proposed system. Its primary implementation will focus on Computer Science students.

The system shall:

**FR-37:** Allow authorized users to request an academic performance prediction for an eligible CS student.

**FR-38:** Retrieve the required academic information for prediction from authorized student records.

**FR-39:** Validate prediction input data before submitting them to the prediction model.

**FR-40:** Apply an approved machine-learning model to estimate the selected academic performance outcome.

**FR-41:** Present the predicted result in an understandable format.

**FR-42:** Provide an explanation of relevant input factors where the selected model and explanation method support it.

**FR-43:** Record the prediction generation date and the model version used.

**FR-44:** Allow authorized users to review available historical prediction records.

**FR-45:** Inform users when a prediction cannot be generated because of missing data, unavailable models, or scope restrictions.

**FR-46:** Clearly distinguish predicted performance from official academic results.

**FR-47:** Support evaluation of the prediction model using appropriate performance measures, including precision, recall, F1-score, and confusion matrix.

**FR-48:** Prevent the prediction module from presenting unsupported predictions for IT and IS students in the initial implementation.

The prediction target definitions, prediction time point, and separate validation requirements are specified in Section 3.3.12.

The prediction module will depend on the availability of suitable historical academic records. The final model, target variable, input parameters, and evaluation approach will be selected after examining the authorized dataset. The system will not assume that every proposed academic indicator is available or suitable for machine learning.

### 3.3.6 Academic Workload Intelligence

This module evaluates the workload associated with a student's registered courses and identifies possible academic scheduling pressures.

The system shall:

**FR-49:** Calculate the total registered credit hours for a student in an academic period.

**FR-50:** Analyze the combination of courses registered by an eligible student.

**FR-51:** Identify possible workload concerns based on approved course information and defined workload criteria.

**FR-52:** Detect timetable overlaps among registered courses when timetable information is available.

**FR-53:** Detect examination schedule conflicts.

**FR-54:** Identify assignment and assessment deadline concentrations.

**FR-55:** Consider repeated courses and prerequisite-related academic difficulties when relevant information is available.

**FR-56:** Present workload warnings with explanations identifying the courses, dates, or conditions responsible.

**FR-57:** Provide suggestions for reducing identified workload pressure where a feasible alternative exists.

**FR-58:** Allow authorized academic staff to review relevant workload information.

For IT and IS, workload functionality will initially be limited to basic academic indicators and verified course information. Advanced workload analysis will primarily be implemented for CS students.

### 3.3.7 Academic Advising

This module provides academic guidance using student records, curriculum information, prerequisite rules, and other verified academic requirements.

The system shall:

**FR-59:** Allow students to request academic guidance through the system.

**FR-60:** Retrieve the student's authorized academic information when responding to a request.

**FR-61:** Identify outstanding courses and unmet programme requirements.

**FR-62:** Check course prerequisite requirements using verified curriculum information.

**FR-63:** Provide course-selection guidance based on the student's academic progress and applicable programme requirements.

**FR-64:** Provide guidance concerning repeated courses and outstanding academic requirements.

**FR-65:** Identify possible academic progression or graduation-delay concerns when sufficient information is available.

**FR-66:** Explain the academic rules or student information supporting a recommendation.

**FR-67:** Refer exceptional or ambiguous academic cases to an authorized academic advisor.

**FR-68:** Allow authorized academic advisors to review relevant student progress and advising information.

For CS students, the advising module will provide advanced guidance covering course selection, prerequisite eligibility, credit-load considerations, retake recommendations, degree progress, and possible graduation-delay risks.

For IT and IS students, academic guidance will be limited to verified shared-course information, basic academic progress, and applicable programme requirements. The system will not provide unsupported recommendations based on rules that have not been confirmed by the respective departments.

### 3.3.8 Personalized Study Planning

This module helps eligible students organize their academic tasks and allocate available study time.

The system shall:

**FR-69:** Allow eligible CS students to create a personalized study plan.

**FR-70:** Allow students to enter study tasks, deadlines, estimated durations, and course associations.

**FR-71:** Allow students to specify their available study periods.

**FR-72:** Generate a suggested study schedule based on available time and task requirements.

**FR-73:** Identify study plans that contain conflicting or unrealistic task schedules.

**FR-74:** Allow students to modify, update, and monitor their study plans.

**FR-75:** Display task completion status and identify outstanding tasks.

**FR-76:** Provide study-planning suggestions based on upcoming assessments and identified academic priorities.

The study planner will initially be a full feature for CS students. It will not be assumed to be available to IT and IS students in the initial implementation.

### 3.3.9 Reporting and Analytics

This module provides academic summaries and reports to authorized users.

The system shall:

**FR-77:** Generate student academic progress reports.

**FR-78:** Generate course registration and performance summaries.

**FR-79:** Present relevant academic workload summaries.

**FR-80:** Provide prediction evaluation reports to authorized users.

**FR-81:** Generate department-level aggregated academic reports where authorized.

**FR-82:** Allow authorized users to filter reports by academic period, department, programme, course, or other applicable criteria.

**FR-83:** Restrict access to reports containing identifiable student information.

**FR-84:** Support export of permitted reports in an appropriate format.

**FR-85:** Present relevant academic information through tables, charts, and summary indicators.

Advanced analytics will primarily be implemented for CS. IT and IS will receive only the reports needed for their limited academic information and progress-monitoring functions.

### 3.3.10 Notification Management

The notification module informs users about relevant system events.

The system shall:

**FR-86:** Generate in-application notifications for relevant academic events.

**FR-87:** Notify eligible students about newly available academic warnings or recommendations.

**FR-88:** Provide study-plan reminders where the study planner is enabled.

**FR-89:** Allow users to view and mark notifications as read.

**FR-90:** Restrict notification access to the intended recipient.

Email or SMS notifications may be considered as future extensions if the required services and institutional approval are available. They are not assumed to be mandatory for the initial implementation.

### 3.3.11 Academic Field and Programme Selection Guidance

This module provides staged, rule-based guidance for students participating in the university placement process. It is separate from the Faculty of Informatics' department-specific academic-intelligence functions.

The system shall:

**FR-91:** Maintain a configurable catalogue of academic fields and programmes officially available in each placement cycle, including descriptions and approved requirements.

**FR-92:** Support Stage One field-selection guidance for all eligible students participating in the university-wide field-selection process, without restricting guidance to a particular freshman stream or faculty.

**FR-93:** Collect and maintain student preferences and interests for advisory comparisons.

**FR-94:** Evaluate Stage One eligibility and guidance criteria using the official, versioned university policy applicable to the student's placement cycle.

**FR-95:** Enable Stage Two programme-selection guidance only for students recorded as having selected Pre-Engineering and who are required to choose a specific Engineering programme.

**FR-96:** Evaluate Stage Two guidance using only programme options, academic results, thresholds, and rules verified from the official placement policy for that cohort.

**FR-97:** Present the basis of each recommendation, including the criteria and policy version used.

**FR-98:** Keep system recommendations separate from official placement decisions and record an official decision only when entered or imported by an authorized institutional user.

**FR-99:** Allow authorized placement personnel to maintain approved field/programme information, policy versions, placement cycles, and eligibility criteria.

**FR-100:** Prevent definitive eligibility results or recommendations when required policy information is missing, outdated, or unverified.

The exact timing of Stage Two and the academic results used for its evaluation must be established from the current university-approved placement policy before implementation. Selection guidance is deterministic and rule-based; it is not an ML prediction task.


### 3.3.12 Prediction Target and Validation Specification

The proposed prediction component supports two distinct tasks for eligible Computer Science students, subject to the availability of suitable authorized historical data. These are separate prediction problems and may require separate models.

**FR-101:** Support a course-level prediction task that estimates the risk or likely outcome for an individual registered CS course, when suitable course-level historical examples and authorized input data are available.

**FR-102:** Support a separate semester-level prediction task that estimates an overall semester performance measure, such as semester GPA or an institutionally approved performance category, when suitable data are available.

**FR-103:** Maintain separate target definitions, model versions, input validation, and evaluation results for the course-level and semester-level prediction tasks where separate models are required.

**FR-104:** Determine the prediction time point and input variables from the verified assessment schedule and dataset, and exclude information recorded after the prediction point or target outcome to prevent data leakage.

Cumulative GPA and previous course outcomes may be considered historical indicators or input features where appropriate, but they are not automatically defined as prediction targets. The final target definitions and prediction time points must be documented after the authorized dataset and assessment calendar have been examined. No model performance or accuracy is assumed before evaluation.

### 3.3.13 Requirements Verification and Traceability

To ensure that the proposed system is developed according to the requirements defined in this chapter, the project team will verify the requirements during implementation and testing.

Each requirement should be checked against its implementation and corresponding test case. The following table provides a summary of the main requirement groups and their verification methods.

| Requirement group | Example requirement | Verification method |
|---|---|---|
| Authentication | FR-01: Users can log in using valid credentials | Login success and failure tests |
| Access control | FR-06: Users access only permitted records | Role and department authorization tests |
| Student management | FR-10: Authorized users can register student profiles | Student registration and validation tests |
| Curriculum management | FR-20: Maintain centralized course information | Course creation and uniqueness tests |
| Academic records | FR-33: Students can view recorded results | Record retrieval and access tests |
| Performance prediction | FR-40: Apply an approved model to estimate performance | Model inference and evaluation tests |
| Workload analysis | FR-52: Detect timetable overlaps | Test using overlapping and non-overlapping schedules |
| Academic advising | FR-62: Check course prerequisites | Rule-engine tests using verified prerequisite examples |
| Study planning | FR-72: Generate a suggested study schedule | Study-plan feasibility tests |
| Reporting | FR-77: Generate academic progress reports | Report accuracy and authorization tests |
| Notifications | FR-86: Generate in-application notifications | Notification generation and recipient tests |
| University-wide field selection | FR-91–FR-94: Maintain the catalogue and evaluate Stage One guidance using approved policy | Test eligibility and recommendation output against versioned policy cases |
| Pre-Engineering programme selection | FR-95–FR-100: Restrict and evaluate Stage Two guidance | Test that Stage Two is disabled for non-Pre-Engineering students and follows approved rules |
| Course-level prediction | FR-101: Estimate registered-course risk where data permit | Evaluate against held-out course-level outcomes |
| Semester-level prediction | FR-102–FR-104: Estimate semester performance at a defined prediction point | Evaluate against held-out semester outcomes and test for data leakage |
| Security | NFR-17: Prevent unauthorized record modification | Security and permission tests |
| Reliability | NFR-24: Protect important operations using transactions | Database failure and transaction tests |
| Usability | NFR-01: Provide an understandable interface | User evaluation and usability testing |

#### 3.3.13.1 Functional Testing

Functional testing will verify whether the implemented modules perform their required operations correctly. It will include authentication testing, student record management, course management, academic progress calculations, prediction requests, workload analysis, advising, study planning, and reporting.

#### 3.3.13.2 Integration Testing

Integration testing will verify that the different modules communicate and exchange information correctly. For example, the advising module should retrieve academic records and curriculum rules correctly, while the workload module should retrieve registrations, timetables, and assessment information.

#### 3.3.13.3 Security Testing

Security testing will verify authentication, role-based access, department-level restrictions, data validation, and protection against unauthorized access. Tests should confirm that a student cannot retrieve another student's private academic records and that staff members cannot perform operations outside their assigned permissions.

#### 3.3.13.4 Prediction Model Evaluation

The prediction model will be evaluated separately from ordinary application functionality. Evaluation will use an appropriate training and testing strategy and relevant classification metrics. The project will examine possible data leakage, missing values, class imbalance, and differences between training and testing data.

A model will not be considered reliable solely because it reports high accuracy. Its performance must be examined using appropriate measures, including class-specific precision and recall, F1-score, and confusion matrix. The model's limitations must be documented.

#### 3.3.13.5 User Acceptance Testing

User acceptance testing will be conducted with appropriate representatives where access and institutional permission are available. The purpose is to determine whether the system's functions are understandable, relevant, and consistent with the needs of students and authorized academic staff.

Feedback may be collected from students, lecturers, academic advisors, and relevant departmental representatives. Any changes arising from user feedback will be evaluated against the agreed project scope.

## 3.4 Product Functions

The proposed system is an integrated academic intelligence and decision-support platform. Its product functions are grouped into related modules that work together to provide academic information and intelligent support.

### 3.4.1 User Management Function

The system provides account creation, authentication, role assignment, and access control. It ensures that students, lecturers, advisors, department heads, and administrators access only the functions and records appropriate to their responsibilities.

### 3.4.2 Student Information Management Function

The system maintains student profiles and academic histories. It provides students with access to their own academic information and allows authorized academic staff to manage relevant records.

### 3.4.3 Academic Structure Management Function

The system maintains departments, programmes, courses, curriculum versions, prerequisites, and course offerings. It supports shared courses across the three departments through centralized course records and department-specific curriculum relationships.

### 3.4.4 Staged Field and Programme Selection Guidance Function

The system provides two distinct advisory stages. Stage One supports all eligible students in the university-wide field-selection process. Stage Two is available only to students who selected Pre-Engineering and must choose a specific Engineering programme. Both stages use versioned, university-approved eligibility rules and catalogue information. Recommendations remain advisory and do not constitute official placement decisions.

### 3.4.5 Academic Performance Prediction Function

The system applies machine-learning techniques to estimate academic performance for eligible CS students. It uses authorized historical and current academic information, validates prediction inputs, and presents estimates with relevant explanations and limitations.

The prediction function is intended to identify possible academic risks early enough to support intervention. It does not guarantee a student's final result and does not replace official assessment or grading.

### 3.4.6 Workload Intelligence Function

The system evaluates the student's registered courses, credit hours, timetables, examination schedules, and assessment deadlines. It identifies direct scheduling conflicts and potential workload pressure and provides understandable warnings.

### 3.4.7 Academic Advising Function

The system provides recommendations concerning course selection, prerequisites, academic progress, outstanding requirements, and other approved academic matters. The depth of advising depends on the student's department and the availability of verified programme information.

### 3.4.8 Personalized Study Planning Function

For eligible CS students, the system supports study-task organization and time allocation. It helps students develop realistic study schedules based on available time, task deadlines, and academic priorities.

### 3.4.9 Reporting and Analytics Function

The system provides academic summaries and reports to students and authorized university staff. It supports monitoring of academic progress, workload, course performance, and prediction-model evaluation within the approved scope.

### 3.4.10 Notification Function

The system informs users about relevant warnings, recommendations, and study-planning reminders. Notifications are generated from system events and are delivered only to authorized recipients.

### 3.4.11 Department-Specific Product Functions

The system provides different feature levels according to department membership.

| Product function | CS | IT | IS |
|---|---|---|---|
| Student academic profile | Full | Basic | Basic |
| Course and curriculum information | Full | Basic/shared | Basic/shared |
| Academic progress monitoring | Full | Basic | Basic |
| Performance prediction | Full, subject to data validation | Not initially available | Not initially available |
| Academic advising | Advanced | Limited | Limited |
| Prerequisite checking | Full | Verified rules only | Verified rules only |
| Workload analysis | Advanced | Basic indicators | Basic indicators |
| Personalized study planning | Full | Not initially available | Not initially available |
| Advanced analytics | Full | Not initially available | Not initially available |

The system uses a common application and database. Department-specific functionality is controlled by authorization and feature availability rather than by developing separate applications for each department.

## 3.5 Principal Actors

An actor is an external user or system that interacts with the proposed system to perform a particular operation. The principal actors are identified according to their responsibilities and level of interaction with the system.

### 3.5.1 Student

A student is the primary end user of the proposed system. Students use the platform to access their academic information, monitor academic progress, receive permitted academic recommendations, and use available academic support functions.

Responsibilities include:

- Logging into the system.
- Viewing personal academic information.
- Viewing course registrations and recorded results.
- Monitoring academic progress.
- Requesting academic guidance.
- Viewing workload information available for their department.
- Creating and managing a study plan where the function is enabled.
- Reviewing notifications and recommendations.

### 3.5.2 Lecturer / Instructor

A lecturer or instructor interacts with the system to access authorized course information and manage relevant academic information.

Responsibilities include:

- Accessing assigned course information.
- Entering or updating assessment information where authorized.
- Reviewing relevant course-related academic information.
- Supporting the accuracy of academic records within assigned responsibilities.

A lecturer's access to student records must be limited to the courses and academic responsibilities assigned to them.

### 3.5.3 Academic Advisor

An academic advisor supports students in making academic decisions. The advisor uses the system to review authorized student progress, examine recommendations, and provide human guidance.

Responsibilities include:

- Reviewing academic progress of assigned or authorized students.
- Examining course and prerequisite information.
- Reviewing system-generated academic warnings.
- Providing academic guidance.
- Reviewing recommendations requiring human interpretation.
- Recording relevant advising outcomes where supported.

The system supports the advisor's work rather than replacing it.

### 3.5.4 Department Head

A department head is responsible for monitoring academic information relevant to their department.

Responsibilities include:

- Viewing authorized departmental academic summaries.
- Monitoring aggregated student performance information.
- Reviewing relevant course and workload reports.
- Monitoring academic progress trends.
- Supporting academic decisions using authorized system information.

Access to identifiable student records must be limited to cases where the department head has an approved academic or administrative reason.

### 3.5.5 System Administrator

The system administrator manages the technical and operational aspects of the platform.

Responsibilities include:

- Creating and managing user accounts.
- Assigning roles and access permissions.
- Maintaining department and programme information.
- Managing approved system configurations.
- Monitoring system operation.
- Reviewing security and audit records.
- Supporting backup and recovery procedures.

Technical administration does not automatically grant authority to change official academic results or approve academic decisions.

### 3.5.6 Authorized University Placement Personnel

Authorized university placement personnel maintain official information required for the two selection-guidance stages and review relevant system outputs within their assigned responsibilities.

Responsibilities include:

- Maintaining the approved list of fields and programmes for each placement cycle.
- Entering or updating official eligibility criteria and policy versions.
- Verifying that Stage One field-selection information is current.
- Maintaining Stage Two programme options for students who selected Pre-Engineering.
- Recording an official placement decision only where the person has institutional authority.
- Reviewing system recommendations without treating them as automatic placement decisions.

The system does not assign placement authority to this actor; the role and its permissions must be confirmed by the university.

### 3.5.7 External Academic Data Source

An authorized university academic record source may provide student, course, registration, or result information if the university approves access.

This is an external data source rather than a confirmed existing system integration. The initial implementation may rely on controlled data entry or approved data imports if no accessible integration interface is provided.

### 3.5.8 Actor Interaction Summary

| Actor | Main interactions |
|---|---|
| Student | View records, monitor progress, request advice, view workload, manage study plan where enabled |
| Lecturer / Instructor | Access assigned courses and authorized assessment information |
| Academic Advisor | Review student progress and provide academic guidance |
| Department Head | View authorized departmental reports and summaries |
| System Administrator | Manage users, roles, configuration, and technical operation |
| Authorized University Placement Personnel | Maintain verified placement-cycle information and review staged guidance |
| Authorized Academic Data Source | Supply approved academic information |

## 3.7 General Constraints

General constraints are conditions or restrictions that influence the development, operation, and implementation of the proposed system.

### 3.7.1 Institutional Academic Rules

The system must follow the academic regulations, curriculum structures, grading systems, prerequisite requirements, programme rules, and placement policies approved by Hawassa University. Placement rules must be maintained as versioned, cohort-specific policy data; the system must not infer missing thresholds or eligibility criteria.

The system must not invent credit limits, grading thresholds, or graduation requirements. Such information must be obtained from authorized university documents or responsible academic offices.

### 3.7.2 Department-Specific Feature Scope

Although the system supports all three departments, the complete implementation of advanced features is focused on Computer Science.

Information Technology and Information Systems will initially receive selected basic services and limited academic guidance. Advanced prediction and personalized study planning are not included for these departments in the initial implementation.

### 3.7.3 Academic Data Availability

The performance prediction and advanced analytics functions depend on access to suitable historical academic records.

If the university does not provide sufficient authorized data, the team may need to reduce the scope of prediction experiments or use a clearly identified demonstration dataset. External or synthetic data must not be presented as actual Hawassa University student records.

### 3.7.4 Data Accuracy and Completeness

The reliability of the system depends on the accuracy of student profiles, course information, registration records, grades, timetables, and assessment schedules.

Incomplete or incorrect information may produce misleading academic summaries, recommendations, or predictions. Therefore, input validation and data verification are necessary.

### 3.7.5 Privacy and Confidentiality

The system handles personal and academic information. Access must be restricted to authorized users, and the project must follow relevant institutional privacy policies and research-ethics requirements.

### 3.7.6 Technology and Infrastructure

The planned implementation uses a React frontend, a Python/Django backend with Django REST Framework, and Supabase as the managed database platform (PostgreSQL). The frontend is planned for deployment on Vercel and the backend on Render, with Supabase providing the hosted database. Final deployment depends on service availability, configuration, cost limits, and any required university approval.

### 3.7.7 Internet and Network Availability

Users require network access to communicate with the centralized web application. System availability may be affected by network interruptions or server downtime.

### 3.7.8 Machine-Learning Limitations

The prediction model's performance depends on the quality, quantity, and representativeness of the training data. Predictions are estimates and may contain errors. The system must not treat them as guaranteed academic outcomes.

### 3.7.9 Time and Resource Limitations

The project must be completed within the available academic project period and the development resources available to the project team. Consequently, some proposed features may require prioritization during implementation.

### 3.7.10 Human Academic Authority

The system cannot independently approve registration exceptions, change official grades, determine final graduation eligibility, or replace authorized academic decisions. Such matters remain subject to the university's established procedures.

## 3.8 Assumptions and Dependencies

The proposed system is designed based on the following assumptions and dependencies. These conditions must be verified during requirements validation and implementation.

### 3.8.1 Assumptions

1. The Faculty of Informatics consists of Computer Science, Information Technology, and Information Systems departments within the project scope.
2. The three departments have some common courses and related academic requirements.
3. The system will use one integrated platform for the three departments.
4. Computer Science will receive the full implementation of the advanced system features.
5. Information Technology and Information Systems will receive selected basic academic information and limited academic advising functions.
6. Authorized academic information can be obtained through approved data collection, controlled entry, or an institutional data export.
7. The university has official curriculum and academic regulations that can be used to define course prerequisites, credit requirements, and programme progress.
8. Students and authorized academic staff can access the system through web browsers.
9. Users will receive appropriate accounts and access permissions.
10. Academic advisors will remain responsible for decisions that require human judgment.
11. The project team will be able to obtain sufficient technical resources to develop and test the application.
12. Suitable historical CS academic records may be available for the performance-prediction component, subject to institutional authorization and data-quality assessment.

### 3.8.2 Dependencies

The successful implementation of the system depends on the following:

**Academic curriculum information:** Accurate course codes, credit hours, programme structures, prerequisite relationships, and curriculum versions must be provided or verified by authorized academic staff.

**Student academic records:** The prediction and progress-monitoring functions depend on access to accurate academic histories, course registrations, and recorded results.

**Placement policy and programme catalogue:** The two-stage selection-guidance component depends on current, approved information about the university-wide fields available in each placement cycle and the Engineering programmes available to students who selected Pre-Engineering. Stage Two timing, academic inputs, and eligibility thresholds must be verified from official policy documents before configuration.

**Assessment and timetable information:** Workload and scheduling analysis depends on the availability of course timetables, examination schedules, assignment deadlines, and other relevant academic information.

**Institutional approval:** Access to real student records and the use of institutional academic information require appropriate permission and, where applicable, ethical approval.

**Development technologies:** The frontend uses React; the backend uses Python with Django and Django REST Framework; Supabase provides the managed PostgreSQL database; and Python machine-learning libraries support prediction functions.

**Hosting infrastructure:** The planned deployment uses Vercel for the frontend, Render for the backend, and Supabase for the managed database. It depends on service availability, correct environment configuration, network connectivity, applicable usage limits, and any required institutional approval.

**Academic staff participation:** Verification of academic rules and evaluation of system recommendations require input from relevant lecturers, advisors, or departmental representatives.

**Data quality:** Prediction and analytical functions depend on the accuracy, completeness, and consistency of the available records.

### 3.8.3 Handling Unverified Assumptions

An assumption will not automatically be treated as a confirmed institutional fact. Before the final implementation, the project team should verify the availability of historical records, curriculum information, assessment schedules, access permissions, and hosting resources.

If a dependency cannot be satisfied, the team should document the limitation and adjust the affected function rather than generating unsupported results. In particular, if the placement policy or cohort-specific academic inputs cannot be verified, the system may present general field/programme information but must not generate a definitive eligibility result or personalized selection recommendation.

## 3.9 Non-Functional Requirements

Non-functional requirements define the quality attributes and operational conditions of the proposed system. They specify how well the system should perform its functions.

### 3.9.1 Usability

**NFR-01:** The system shall provide a clear and understandable user interface.

**NFR-02:** The system shall provide role-appropriate navigation and dashboards.

**NFR-03:** The system shall use consistent labels, controls, and navigation patterns.

**NFR-04:** The system shall provide understandable messages when users make invalid requests or encounter errors.

**NFR-05:** Academic warnings and recommendations shall include explanations of their underlying reasons where possible.

**NFR-06:** The system shall distinguish official academic records from predictions and system-generated recommendations.

**NFR-07:** The interface shall be responsive and usable on common desktop, tablet, and mobile screen sizes.

### 3.9.2 Performance

**NFR-08:** The system shall process ordinary user requests within a reasonable response time under the expected project workload.

**NFR-09:** The system shall retrieve student academic information without unnecessary database operations.

**NFR-10:** The system shall perform workload calculations and academic rule checks efficiently for supported student records.

**NFR-11:** Prediction requests shall return results within a reasonable period after required input validation and model execution.

**NFR-12:** The system shall provide feedback when a requested operation requires additional processing time.

Specific response-time targets should be established and tested after the expected deployment environment and user load are known.

### 3.9.3 Security

**NFR-13:** The system shall require authentication before granting access to protected functions.

**NFR-14:** The system shall enforce role-based and department-aware authorization.

**NFR-15:** Passwords shall be stored using a secure password-hashing mechanism.

**NFR-16:** Communication between users and the deployed application shall use an encrypted connection.

**NFR-17:** The system shall prevent unauthorized users from accessing or modifying student academic records.

**NFR-18:** The system shall validate user input on the server side.

**NFR-19:** The system shall protect sensitive information from unnecessary exposure in error messages and application logs.

**NFR-20:** Important security and administrative actions shall be recorded in protected audit logs.

### 3.9.4 Reliability

**NFR-21:** The system shall maintain the consistency of stored academic records.

**NFR-22:** The system shall handle invalid or incomplete input without corrupting existing records.

**NFR-23:** The system shall provide clear error messages when an operation fails.

**NFR-24:** Database transactions shall protect important operations against partial updates.

**NFR-25:** The system shall support regular database backup and recovery procedures.

**NFR-26:** The system shall preserve historical academic attempts and prediction records where required.

### 3.9.5 Maintainability

**NFR-27:** The system shall be developed using a modular structure.

**NFR-28:** The system shall separate user-interface logic, business rules, data access, and prediction logic.

**NFR-29:** The source code shall follow consistent naming and documentation practices.

**NFR-30:** Academic rules and curriculum information should be configurable where practical rather than permanently embedded in source code.

**NFR-31:** The system shall support testing of individual modules without requiring the entire application to be executed for every test.

### 3.9.6 Scalability

**NFR-32:** The system design shall support the addition of further students, courses, and academic periods without requiring a complete redesign.

**NFR-33:** The database design shall support the three departments through shared academic entities and department-specific relationships.

**NFR-34:** The architecture shall allow additional analytical functions to be introduced in future versions.

**NFR-35:** The system shall allow individual modules to be optimized or separated if future usage justifies it.

### 3.9.7 Accuracy and Explainability

**NFR-36:** Academic progress calculations shall use verified curriculum and grading rules.

**NFR-37:** Prediction results shall be evaluated using appropriate machine-learning evaluation measures.

**NFR-38:** The system shall clearly identify prediction results as estimates rather than official academic outcomes.

**NFR-39:** Academic recommendations shall be based on verified rules and available student information.

**NFR-40:** The system shall identify when required data are missing or insufficient to produce a reliable result.

**NFR-41:** The system shall record the model version used for each stored prediction.

### 3.9.8 Compatibility and Portability

**NFR-42:** The web application shall support commonly used modern browsers.

**NFR-43:** The system shall be designed so that it can be deployed in an approved university or hosting environment.

**NFR-44:** The application shall use documented configuration settings to separate development, testing, and production environments.

### 3.9.9 Privacy and Ethical Use

**NFR-45:** The system shall collect and process only academic and personal information required for approved functions.

**NFR-46:** Student information shall be accessible only to authorized users.

**NFR-47:** Reports shall avoid exposing identifiable student information when aggregated information is sufficient.

**NFR-48:** Model-generated recommendations shall not be used as the sole basis for high-impact academic decisions.

**NFR-49:** The system shall provide a way for uncertain or exceptional cases to be reviewed by an authorized academic advisor.

**NFR-50:** The project shall follow relevant institutional approval, privacy, and research-ethics requirements when using real academic records.

## 3.10 System Models

System models provide visual representations of the proposed system's structure, behaviour, and interactions. They help developers, supervisors, and other stakeholders understand how the system is expected to operate.

The system models included in this section are:

- Use case model and use case diagram.
- Use case descriptions.
- Sequence diagrams.
- Activity diagrams.
- Class diagram.

### 3.10.1 Use Case Models – Use Case Diagram

A use case diagram represents the interaction between external actors and the functions provided by the proposed system. It identifies the system boundary and the main services available to each actor.

The proposed system has six principal human actors: Student, Lecturer/Instructor, Academic Advisor, Department Head, System Administrator, and Authorized University Placement Personnel. An authorized academic data source may also interact with the system when an approved data-import or integration process is available.

**Figure 3.1: Use case diagram of the proposed system**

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
    usecase "Manage User Accounts and Roles" as UC_Users
    usecase "Manage Courses and Curriculum" as UC_Curriculum
    usecase "Review Audit Information" as UC_Audit
    usecase "Request Stage One University-Wide\nField Guidance" as UC_Field
    usecase "Request Stage Two Pre-Engineering\nProgramme Guidance" as UC_Engineering
    usecase "Manage Placement Cycles and\nApproved Selection Rules" as UC_Placement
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
Student -- UC_Field
Student -- UC_Engineering

Lecturer -- UC_Login
Lecturer -- UC_Results
Lecturer -- UC_Reports

Advisor -- UC_Login
Advisor -- UC_Progress
Advisor -- UC_Advising
Advisor -- UC_Reports

Head -- UC_Login
Head -- UC_Progress
Head -- UC_Reports

Admin -- UC_Login
Admin -- UC_Users
Admin -- UC_Curriculum
Admin -- UC_Audit

Placement -- UC_Login
Placement -- UC_Placement
Placement -- UC_Reports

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

The diagram shows the main use cases. Stage One field guidance is available to all eligible students participating in the university-wide selection process. Stage Two programme guidance is available only to students who selected Pre-Engineering and are required to choose an Engineering programme. Authorized placement personnel maintain verified policy data. Other functions are restricted by department and role. For example, the performance prediction and personalized study planning functions are primarily available to eligible CS students in the initial implementation. IT and IS students receive only the limited functions defined in the project scope.

### 3.10.2 Use Case Descriptions

Use case descriptions provide detailed information about the interaction between actors and the system. Each description identifies the use case, participating actor, preconditions, main flow, alternative flows, and expected outcome.

#### Use Case 1: User Login

| Item | Description |
|---|---|
| Use Case ID | UC-01 |
| Use Case Name | User Login |
| Primary Actor | Student, Lecturer, Academic Advisor, Department Head, System Administrator |
| Description | Allows a registered user to authenticate and access permitted system functions. |
| Preconditions | The user has an existing account and the system is available. |
| Postconditions | The user is authenticated and redirected to the appropriate dashboard. |

**Main Flow:**

1. The user opens the system login page.
2. The system displays the login form.
3. The user enters the required username and password.
4. The user submits the login form.
5. The system validates the submitted information.
6. The system verifies the user's credentials.
7. The system retrieves the user's role and department information.
8. The system grants access and displays the appropriate dashboard.

**Alternative Flow:**

- If the username or password is incorrect, the system displays a generic authentication error.
- If the account is suspended or deactivated, the system denies access.
- If required fields are empty, the system requests valid input.
- If the authentication service is unavailable, the system displays an appropriate error message.

#### Use Case 2: View Academic Records

| Item | Description |
|---|---|
| Use Case ID | UC-02 |
| Use Case Name | View Academic Records |
| Primary Actor | Student |
| Supporting Actor | Academic Advisor, where authorized |
| Description | Allows a student to view personal academic information and recorded results. |
| Preconditions | The user is authenticated and has permission to access the requested records. |
| Postconditions | The authorized academic information is displayed. |

**Main Flow:**

1. The student logs into the system.
2. The student selects the academic records option.
3. The system identifies the student's account and department.
4. The system retrieves the student's academic history.
5. The system organizes the information by academic period and course.
6. The system displays course registrations, recorded results, and relevant academic summaries.

**Alternative Flow:**

- If no academic records are available, the system displays an appropriate message.
- If the requested record is incomplete, the system identifies the unavailable information.
- If the user attempts to access another student's record without permission, the system denies the request.

#### Use Case 3: Monitor Academic Progress

| Item | Description |
|---|---|
| Use Case ID | UC-03 |
| Use Case Name | Monitor Academic Progress |
| Primary Actor | Student |
| Supporting Actor | Academic Advisor |
| Description | Allows students and authorized advisors to review completed courses, outstanding requirements, and academic progress. |
| Preconditions | The student has an academic profile and the applicable curriculum information is available. |
| Postconditions | A progress summary is displayed. |

**Main Flow:**

1. The student selects the academic progress option.
2. The system identifies the student's programme and curriculum version.
3. The system retrieves completed courses and current registrations.
4. The system compares the student's records with programme requirements.
5. The system identifies completed and outstanding requirements.
6. The system calculates applicable progress indicators.
7. The system displays the progress summary and relevant warnings.

**Alternative Flow:**

- If the curriculum version is unavailable, the system informs the user that progress cannot be fully calculated.
- If academic results are missing, the system identifies the missing information.
- If a programme rule requires human interpretation, the system refers the case to an authorized advisor.

#### Use Case 4: Request Academic Performance Prediction

| Item | Description |
|---|---|
| Use Case ID | UC-04 |
| Use Case Name | Request Academic Performance Prediction |
| Primary Actor | Eligible CS Student |
| Supporting Actor | Academic Advisor, where authorized |
| Description | Allows an eligible student or authorized staff member to request an estimate of academic performance. |
| Preconditions | The user is authenticated, the student is within the enabled prediction scope, required data are available, and an approved model exists. |
| Postconditions | A prediction result or an explanation of why prediction is unavailable is displayed. |

**Main Flow:**

1. The student opens the performance prediction section.
2. The system verifies the student's department and access permissions.
3. The system retrieves the required academic information.
4. The system validates the completeness and suitability of the input data.
5. The system prepares the data using the approved preprocessing procedure.
6. The prediction service processes the input using the approved model.
7. The system receives the predicted outcome and available explanation information.
8. The system records the prediction, generation date, and model version.
9. The system displays the result with a clear explanation that it is an estimate.

**Alternative Flow:**

- If the student belongs to a department outside the initial prediction scope, the system informs the user that prediction is not enabled for that department.
- If required academic data are missing, the system requests that the records be verified or updated by an authorized person.
- If the model service is unavailable, the system displays a temporary service message.
- If the model cannot produce a valid result, the system reports that prediction is unavailable rather than displaying an unsupported estimate.

#### Use Case 5: Analyze Academic Workload

| Item | Description |
|---|---|
| Use Case ID | UC-05 |
| Use Case Name | Analyze Academic Workload |
| Primary Actor | Student |
| Supporting Actor | Academic Advisor |
| Description | Allows an eligible student to review workload indicators and possible schedule conflicts. |
| Preconditions | The student is authenticated and relevant registration, timetable, and assessment information is available. |
| Postconditions | Workload indicators and detected conflicts are displayed. |

**Main Flow:**

1. The student selects the workload analysis option.
2. The system retrieves the student's current course registrations.
3. The system retrieves relevant credit-hour information.
4. The system retrieves available class timetables and assessment schedules.
5. The system checks for timetable and examination overlaps.
6. The system evaluates assessment deadline concentration and other supported workload indicators.
7. The system organizes detected issues by type and severity.
8. The system displays the results and relevant explanations.

**Alternative Flow:**

- If timetable information is unavailable, the system displays only the workload indicators that can be calculated.
- If assessment deadlines are missing, the system informs the user that deadline analysis is incomplete.
- If no conflicts are detected, the system displays that no supported conflict was identified in the available data.

#### Use Case 6: Request Academic Advising

| Item | Description |
|---|---|
| Use Case ID | UC-06 |
| Use Case Name | Request Academic Advising |
| Primary Actor | Student |
| Supporting Actor | Academic Advisor |
| Description | Provides academic guidance based on the student's authorized records and verified programme requirements. |
| Preconditions | The student is authenticated and relevant curriculum and academic information is available. |
| Postconditions | A recommendation, explanation, or referral to a human advisor is provided. |

**Main Flow:**

1. The student opens the academic advising section.
2. The student submits an academic question or selects an advising topic.
3. The system identifies the student's department and programme.
4. The system retrieves relevant academic records and curriculum information.
5. The system evaluates applicable prerequisites and programme requirements.
6. The advising service prepares a response based on the verified information.
7. The system presents the recommendation and its supporting explanation.
8. The student reviews the recommendation.

**Alternative Flow:**

- If the question is outside the supported advising scope, the system informs the student.
- If required academic information is missing, the system identifies the missing information.
- If the question requires an exception or human academic judgment, the system refers the student to an authorized advisor.
- If a rule has not been verified, the system does not generate a definitive recommendation based on that rule.

#### Use Case 7: Create Personalized Study Plan

| Item | Description |
|---|---|
| Use Case ID | UC-07 |
| Use Case Name | Create Personalized Study Plan |
| Primary Actor | Eligible CS Student |
| Description | Allows a CS student to organize academic tasks and create a suggested study schedule. |
| Preconditions | The student is authenticated and the study-planning function is enabled. |
| Postconditions | A study plan is saved and displayed. |

**Main Flow:**

1. The student opens the study planner.
2. The student creates a new study plan.
3. The student enters study tasks, course associations, deadlines, and estimated durations.
4. The student specifies available study periods.
5. The system checks the task information and available time.
6. The system generates a suggested schedule.
7. The system identifies overloaded periods or tasks that cannot fit before their deadlines.
8. The student reviews and modifies the suggested plan.
9. The system saves the final plan.

**Alternative Flow:**

- If the student enters incomplete task information, the system requests the missing details.
- If the available study time is insufficient, the system identifies the scheduling problem.
- If the student changes the plan, the system recalculates the schedule.
- If the function is not enabled for the student's department, the system informs the user.

#### Use Case 8: Manage Academic Information

| Item | Description |
|---|---|
| Use Case ID | UC-08 |
| Use Case Name | Manage Academic Information |
| Primary Actor | Authorized Administrator or Academic Staff |
| Supporting Actor | Lecturer, where permitted |
| Description | Allows authorized users to manage approved student, course, curriculum, registration, and assessment information. |
| Preconditions | The user is authenticated and has permission to perform the requested operation. |
| Postconditions | The information is saved, updated, or rejected after validation. |

**Main Flow:**

1. The authorized user opens the relevant management section.
2. The system displays the available records.
3. The user selects the record to create or update.
4. The user enters the required information.
5. The system validates the submitted data.
6. The system checks relevant relationships and constraints.
7. The system saves the valid information.
8. The system records the operation in the audit log.
9. The system displays a confirmation message.

**Alternative Flow:**

- If required fields are missing, the system requests correction.
- If a duplicate record violates a uniqueness rule, the system rejects the operation.
- If the user lacks permission, the system denies access.
- If the database operation fails, the system reports the error without presenting the operation as successful.

#### Use Case 9: Generate Academic Reports

| Item | Description |
|---|---|
| Use Case ID | UC-09 |
| Use Case Name | Generate Academic Reports |
| Primary Actor | Academic Advisor or Department Head |
| Supporting Actor | System Administrator, where authorized |
| Description | Allows authorized staff to generate academic summaries and reports within their access permissions. |
| Preconditions | The user is authenticated and has permission to access the selected report information. |
| Postconditions | The report is displayed or exported according to the user's permissions. |

**Main Flow:**

1. The user opens the reporting section.
2. The system displays available report categories.
3. The user selects a report type.
4. The user specifies relevant filters, such as academic period, department, or programme.
5. The system validates the requested filters and permissions.
6. The system retrieves and processes the relevant information.
7. The system generates the report.
8. The system displays the report and provides permitted export options.

**Alternative Flow:**

- If no records match the selected filters, the system displays an empty-result message.
- If the user requests information outside their permissions, the system denies the request.
- If the report contains sensitive information, the system applies the required access restrictions.

#### Use Case 10: Request Staged Field or Programme Selection Guidance

| Item | Description |
|---|---|
| Use Case ID | UC-10 |
| Use Case Name | Request Staged Field or Programme Selection Guidance |
| Primary Actor | Eligible Student |
| Supporting Actor | Authorized University Placement Personnel |
| Description | Provides Stage One university-wide field-selection guidance to all eligible participants and Stage Two Engineering programme guidance only to students who selected Pre-Engineering. |
| Preconditions | The student is authenticated; the relevant placement cycle, official policy version, and field/programme catalogue are available and verified. |
| Postconditions | An advisory comparison or recommendation is displayed with its criteria and policy version; no official placement decision is made by the system. |

**Main Flow:**

1. The student opens the field and programme selection guidance section.
2. The system identifies the student's placement cycle and current selection stage.
3. For Stage One, the system confirms that the student is eligible to participate in the university-wide field-selection process.
4. The system displays all fields approved for that placement cycle and collects or retrieves the student's stated preferences and interests.
5. The system evaluates the student's information against the verified Stage One criteria.
6. The system displays field descriptions, comparisons, eligibility information, and advisory recommendations with explanations.
7. If the student has selected Pre-Engineering and is eligible for the subsequent programme-selection stage, the system enables Stage Two.
8. The system displays only the Engineering programmes officially available for that cohort and applies the verified Stage Two criteria.
9. The system presents the comparison and its policy basis, clearly labelling it as advisory.
10. The student follows the official university placement procedure separately.

**Alternative Flow:**

- If the student is not eligible for Stage One, the system explains that no guidance can be generated for the current placement cycle.
- If the student has not selected Pre-Engineering, Stage Two remains unavailable.
- If the placement policy, timing, programme catalogue, or required academic results are missing or unverified, the system does not produce a definitive eligibility result.
- If a rule requires interpretation or an exception, the system refers the case to authorized placement personnel.
- If an official placement decision is entered by an authorized user, it is stored separately from the system recommendation.

### 3.10.3 Sequence Diagrams

Sequence diagrams illustrate how actors and system components communicate over time to complete particular operations.

#### 3.10.3.1 Staged Selection Guidance Sequence Diagram

**Figure 3.2: Staged selection guidance sequence diagram**

The sequence illustrates the policy-controlled flow for Stage One and the conditional activation of Stage Two. Stage Two is not available unless the student has selected Pre-Engineering and the relevant official policy data have been verified.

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

#### 3.10.3.2 Student Login Sequence Diagram

This diagram describes the interaction between a user, the login interface, the authentication service, and the user database.

**Figure 3.3: Student login sequence diagram**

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

#### 3.10.3.3 Academic Performance Prediction Sequence Diagram

This diagram describes how an eligible student requests a prediction and how the system retrieves, validates, and processes the required academic data.

**Figure 3.4: Academic performance prediction sequence diagram**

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

#### 3.10.3.4 Academic Advising Sequence Diagram

This diagram describes how a student requests academic guidance and how the system uses academic records and verified curriculum rules to generate a recommendation.

**Figure 3.5: Academic advising sequence diagram**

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

#### 3.10.3.5 Workload Analysis Sequence Diagram

This diagram illustrates how the system retrieves course and schedule information to identify possible workload concerns.

**Figure 3.6: Workload analysis sequence diagram**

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

### 3.10.4 Activity Diagrams

Activity diagrams represent the workflow of a process, including its activities, decisions, and possible alternative paths.

#### 3.10.4.1 Staged Selection Guidance Activity Diagram

The activity illustrates the university-wide Stage One process and the conditional Pre-Engineering Stage Two process. It also shows that guidance is withheld when policy information is not verified.

**Figure 3.7: Staged field and programme selection activity diagram**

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

#### 3.10.4.2 Student Login Activity Diagram

The login process begins when a user opens the system and submits authentication credentials. The system verifies the credentials and account status before granting access.

**Figure 3.8: Student login activity diagram**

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

#### 3.10.4.3 Academic Performance Prediction Activity Diagram

This activity describes the steps required to generate an academic performance prediction.

**Figure 3.9: Academic performance prediction activity diagram**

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

#### 3.10.4.4 Academic Advising Activity Diagram

This activity describes how the system responds to a student's academic question.

**Figure 3.10: Academic advising activity diagram**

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

#### 3.10.4.5 Personalized Study Planning Activity Diagram

This activity describes the process of creating and reviewing a personalized study plan.

**Figure 3.11: Personalized study planning activity diagram**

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

### 3.10.5 Class Diagram

A class diagram describes the static structure of the proposed system. It identifies the principal classes, their attributes, operations, and relationships.

The proposed system includes classes for users, roles, departments, programmes, students, academic periods, courses, curriculum relationships, course offerings, registrations, assessments, results, separate placement-cycle and policy records, student preferences, eligibility evaluations, advisory recommendations, official placement decisions, predictions, study plans, study tasks, timetable events, advising records, notifications, and audit logs.

**Figure 3.12: Proposed system class diagram**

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

    class AcademicPeriod {
        +int periodId
        +string academicYear
        +string semester
        +date startDate
        +date endDate
    }

    class Course {
        +int courseId
        +string courseCode
        +string courseTitle
        +int creditHours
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

    class Result {
        +int resultId
        +float score
        +string grade
        +datetime recordedAt
    }

    class PlacementCycle {
        +int placementCycleId
        +string academicYear
        +string status
        +date stageOneStart
        +date stageOneEnd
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

    class Prediction {
        +int predictionId
        +string predictedOutcome
        +float probability
        +string modelVersion
        +datetime generatedAt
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

    PlacementCycle "1" -- "*" AcademicField : makes available
    AcademicField "1" -- "*" StudentPreference : selected as field preference
    EngineeringProgrammeOption "1" -- "*" StudentPreference : selected as programme preference
    PlacementCycle "1" -- "*" EngineeringProgrammeOption : makes available
    PlacementCycle "1" -- "*" PlacementPolicyVersion : governed by
    Student "1" -- "*" StudentPreference : records
    Student "1" -- "*" EligibilityEvaluation : evaluated for
    PlacementPolicyVersion "1" -- "*" EligibilityEvaluation : applies
    Student "1" -- "*" PlacementRecommendation : receives
    EligibilityEvaluation "1" -- "*" PlacementRecommendation : supports
    Student "1" -- "*" OfficialPlacementDecision : may receive
    PlacementCycle "1" -- "*" OfficialPlacementDecision : belongs to
    User "*" -- "*" Role : has
    User "1" -- "*" OfficialPlacementDecision : records (authorized placement role)
    Department "1" -- "*" Programme : administers
    Programme "1" -- "*" Student : includes
    Programme "1" -- "*" CurriculumVersion : maintains
    CurriculumVersion "1" -- "*" CurriculumCourse : contains
    Course "1" -- "*" CurriculumCourse : referenced by
    Course "1" -- "*" CourseOffering : delivered as
    Department "1" -- "*" CourseOffering : offers
    AcademicPeriod "1" -- "*" CourseOffering : contains
    Student "1" -- "*" Registration : makes
    CourseOffering "1" -- "*" Registration : receives
    CourseOffering "1" -- "*" Assessment : has
    Registration "1" -- "*" Result : receives
    Student "1" -- "*" Prediction : has
    CourseOffering "1" -- "*" Prediction : target
    Student "1" -- "*" StudyPlan : owns
    StudyPlan "1" -- "*" StudyTask : contains
    CourseOffering "1" -- "*" TimetableEvent : schedules
    Student "1" -- "*" AdvisoryRecord : receives
    User "1" -- "*" AdvisoryRecord : creates
    User "1" -- "*" Notification : receives
    User "1" -- "*" AuditLog : performs
```

The class diagram is a logical representation of the proposed system. The final implementation may introduce additional classes or modify attributes and relationships according to the selected development framework and the verified institutional data structure.
