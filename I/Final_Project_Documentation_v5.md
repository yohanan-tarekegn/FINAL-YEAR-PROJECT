**HAWASSA UNIVERSITY**

**INSTITUTE OF TECHNOLOGY**

**FACULTY OF INFORMATICS**

**DEPARTMENT OF COMPUTER SCIENCE**

**AI-POWERED ACADEMIC INTELLIGENCE & STUDENT PERFORMANCE PREDICTION SYSTEM**

A Final Project Documentation Submitted to the Department of Computer Science in Partial Fulfillment of the Requirements for the Degree of Bachelor of Science in Computer Science

**Prepared by**

| No. | Name | ID Number |
|---|---|---|
| 1 | [Student name 1] | [ID number] |
| 2 | [Student name 2] | [ID number] |
| 3 | [Student name 3] | [ID number] |
| 4 | [Student name 4] | [ID number] |
| 5 | [Student name 5] | [ID number] |

**Advisor: [Advisor name and title]**

**December 2026**

**Hawassa, Ethiopia**

---

# DECLARATION

We, the undersigned, declare that this final project documentation, entitled “AI-Powered Academic Intelligence & Student Performance Prediction System”, is our original work and has not been presented for a degree in this or any other university. All sources of material used in this document have been duly acknowledged.

| No. | Name | ID Number | Signature | Date |
|---|---|---|---|---|
| 1 | [Student name 1] | [ID number] |  |  |
| 2 | [Student name 2] | [ID number] |  |  |
| 3 | [Student name 3] | [ID number] |  |  |
| 4 | [Student name 4] | [ID number] |  |  |
| 5 | [Student name 5] | [ID number] |  |  |

# APPROVAL SHEET

This is to certify that the final project documentation entitled “AI-Powered Academic Intelligence & Student Performance Prediction System”, prepared by the students named in the Declaration, has been submitted in partial fulfillment of the requirements for the Degree of Bachelor of Science in Computer Science at Hawassa University.

| Role | Name | Signature | Date |
|---|---|---|---|
| Advisor | [Advisor name] |  |  |
| Examiner 1 | [Examiner name] |  |  |
| Examiner 2 | [Examiner name] |  |  |
| Project Coordinator | [Coordinator name] |  |  |
| Department Head | [Department head name] |  |  |

# ACKNOWLEDGEMENTS

We express our sincere gratitude to our advisor, [Advisor name], for guidance and constructive feedback throughout this project.

We thank the Department of Computer Science, Faculty of Informatics, Institute of Technology, Hawassa University, and the final project coordinator for the documentation guideline and academic support.

We are also grateful to the students who took part in the preliminary questionnaire, whose responses helped us identify the initial needs addressed by the proposed system.

Finally, we thank our families and friends for their encouragement and support.

# ABSTRACT

Students at Hawassa University make decisions about fields of study, course loads, and responses to academic difficulty using information that may be held in separate records and offices. Final grades describe completed outcomes and may not reveal emerging difficulties early enough for support. This project presents the analysis and design of the AI-Powered Academic Intelligence & Student Performance Prediction System, a web-based platform that combines verified academic information, rule-based academic checks, performance prediction, workload analysis, advising support, study planning, and staged field-selection guidance.

The project follows an iterative and incremental process model with object-oriented analysis and design. Requirements were informed by a review of related research, published university sources, and a preliminary online questionnaire conducted from 11 to 13 December 2026 with 14 usable responses; interviews, observation, and authorized document analysis remain to be carried out. The analysis produced 105 functional and 50 non-functional requirements, together with use case, sequence, activity, and class models. The design specifies a modular three-tier architecture using React, Django REST Framework, and Supabase managed PostgreSQL, with planned hosting on Vercel and Render, and includes security controls, a class model, a normalized relational database, a data dictionary, and role-based interface designs.

Foundational services cover Computer Science, Information Technology, and Information Systems, while advanced prediction, workload analysis, and study planning initially focus on Computer Science. Course-level and semester-level prediction are defined as separate tasks and depend on authorized historical data; no model performance is claimed. Stage One guidance supports all eligible students in university-wide field selection, and Stage Two supports only students who selected Pre-Engineering. All predictions and recommendations are advisory, and official academic and placement decisions remain with the university.

**Keywords:** academic advising, academic intelligence, educational data mining, early warning, student performance prediction, field-selection guidance, web-based system

# TABLE OF CONTENTS

- [DECLARATION](#declaration)
- [APPROVAL SHEET](#approval-sheet)
- [ACKNOWLEDGEMENTS](#acknowledgements)
- [ABSTRACT](#abstract)
- [TABLE OF CONTENTS](#table-of-contents)
- [LIST OF TABLES](#list-of-tables)
- [LIST OF FIGURES](#list-of-figures)
- [LIST OF ABBREVIATIONS AND ACRONYMS](#list-of-abbreviations-and-acronyms)
- [CHAPTER ONE: INTRODUCTION](#chapter-one-introduction)
  - [1.1 Background of the Study](#11-background-of-the-study)
  - [1.2 Problem Statement](#12-problem-statement)
  - [1.3 Objectives of the Project](#13-objectives-of-the-project)
    - [1.3.1 General Objective](#131-general-objective)
    - [1.3.2 Specific Objectives](#132-specific-objectives)
  - [1.4 Scope and Limitations](#14-scope-and-limitations)
    - [1.4.1 Scope](#141-scope)
    - [1.4.2 Limitations](#142-limitations)
  - [1.5 Significance of the Project](#15-significance-of-the-project)
  - [1.6 Feasibility of the Project](#16-feasibility-of-the-project)
  - [1.7 Methodology and Work Plan](#17-methodology-and-work-plan)
- [CHAPTER TWO: DESCRIPTION OF THE EXISTING SYSTEM](#chapter-two-description-of-the-existing-system)
  - [2.1 Introduction](#21-introduction)
  - [2.2 Functions of the Existing System](#22-functions-of-the-existing-system)
  - [2.3 Players of the Existing System](#23-players-of-the-existing-system)
  - [2.4 Report Generating in the Existing System](#24-report-generating-in-the-existing-system)
  - [2.5 Weakness of the Existing System](#25-weakness-of-the-existing-system)
  - [2.6 Strength of the Existing System](#26-strength-of-the-existing-system)
  - [2.7 Description of the Proposed System](#27-description-of-the-proposed-system)
- [CHAPTER THREE: SYSTEM ANALYSIS AND REQUIREMENTS ENGINEERING](#chapter-three-system-analysis-and-requirements-engineering)
  - [3.1 Introduction](#31-introduction)
    - [3.1.1 Purpose](#311-purpose)
  - [3.2 Functional Requirements](#32-functional-requirements)
  - [3.3 Product Functions](#33-product-functions)
  - [3.4 Principal Actors](#34-principal-actors)
  - [3.5 General Constraints](#35-general-constraints)
  - [3.6 Assumptions and Dependencies](#36-assumptions-and-dependencies)
  - [3.7 Non-Functional Requirements](#37-non-functional-requirements)
  - [3.8 System Models](#38-system-models)
    - [3.8.1 Use Case Models – Use Case Diagram](#381-use-case-models--use-case-diagram)
    - [3.8.2 Use Case Descriptions](#382-use-case-descriptions)
    - [3.8.3 Sequence Diagrams](#383-sequence-diagrams)
    - [3.8.4 Activity Diagrams](#384-activity-diagrams)
    - [3.8.5 Class Diagram](#385-class-diagram)
- [CHAPTER FOUR: SYSTEM ARCHITECTURE AND DESIGN](#chapter-four-system-architecture-and-design)
  - [4.1 High-Level System Architecture](#41-high-level-system-architecture)
  - [4.2 Security Architecture and Deployment Plan](#42-security-architecture-and-deployment-plan)
  - [4.3 Class Modeling (Object-Oriented Design)](#43-class-modeling-object-oriented-design)
  - [4.4 Database Design / Persistent Storage Design](#44-database-design--persistent-storage-design)
    - [4.4.1 Entity-Relationship Diagram (ERD)](#441-entity-relationship-diagram-erd)
    - [4.4.2 Relational Data Dictionary / Data Schema](#442-relational-data-dictionary--data-schema)
    - [4.4.3 Database Normalization](#443-database-normalization)
  - [4.5 User Interface and Storyboard Design](#45-user-interface-and-storyboard-design)
- [CHAPTER FIVE: CONCLUSION AND RECOMMENDATIONS](#chapter-five-conclusion-and-recommendations)
  - [5.1 Conclusion](#51-conclusion)
  - [5.2 Recommendations](#52-recommendations)
- [REFERENCES](#references)
- [APPENDIX](#appendix)

# LIST OF TABLES

- Table 1.1: Preliminary cost categories
- Table 1.2: Summary of preliminary questionnaire findings
- Table 1.3: Tools and technologies
- Table 1.4: Project schedule (Gantt chart)
- Table 1.5: Project milestones
- Table 2.1: Players of the existing system
- Table 3.1: Product functions and main capabilities
- Table 3.2: Feature availability by department
- Table 3.3: Use case description: Log in / Log out
- Table 3.4: Use case description: View Academic Records
- Table 3.5: Use case description: Monitor Academic Progress
- Table 3.6: Use case description: Request Performance Prediction
- Table 3.7: Use case description: Analyze Academic Workload
- Table 3.8: Use case description: Request Academic Advising
- Table 3.9: Use case description: Create and Manage Study Plan
- Table 3.10: Use case description: Manage Academic Information
- Table 3.11: Use case description: Generate Academic Reports
- Table 3.12: Use case description: Request Selection Guidance
- Table 3.13: Use case description: Manage Placement Cycles and Rules
- Table 3.14: Use case description: Manage User Accounts and Roles
- Table 3.15: Use case description: Manage Courses and Curriculum
- Table 3.16: Use case description: Review Audit Information
- Table 3.17: Use case description: Import Academic Data
- Table 3.18: Use case description: View Notifications
- Table 3.19: Use case description: View Courses and Prerequisites
- Table 4.1: User roles and permitted operations
- Table 4.2: Data dictionary: identity and access
- Table 4.3: Data dictionary: academic structure
- Table 4.4: Data dictionary: academic records
- Table 4.5: Data dictionary: prediction
- Table 4.6: Data dictionary: workload and study planning
- Table 4.7: Data dictionary: advising
- Table 4.8: Data dictionary: selection guidance
- Table 4.9: Data dictionary: administration

# LIST OF FIGURES

- Figure 3.1: Use case diagram of the proposed system
- Figure 3.2: Staged selection guidance sequence diagram
- Figure 3.3: Student login sequence diagram
- Figure 3.4: Academic performance prediction sequence diagram
- Figure 3.5: Academic advising sequence diagram
- Figure 3.6: Workload analysis sequence diagram
- Figure 3.7: Staged field and programme selection activity diagram
- Figure 3.8: Student login activity diagram
- Figure 3.9: Academic performance prediction activity diagram
- Figure 3.10: Academic advising activity diagram
- Figure 3.11: Personalized study planning activity diagram
- Figure 3.12: Proposed system class diagram (Part 1 of 6: users, academic organization, and curriculum)
- Figure 3.12: Proposed system class diagram (Part 2 of 6: course offerings, registrations, and results)
- Figure 3.12: Proposed system class diagram (Part 3 of 6: prediction and study planning)
- Figure 3.12: Proposed system class diagram (Part 4 of 6: advisory records, notifications, and audit)
- Figure 3.12: Proposed system class diagram (Part 5 of 6: placement cycles, options, policies, and preferences)
- Figure 3.12: Proposed system class diagram (Part 6 of 6: eligibility evaluation, recommendation, and decision)
- Figure 4.1: High-level system architecture
- Figure 4.2: Course registration record lifecycle
- Figure 4.3: Prediction request lifecycle
- Figure 4.4: Study-plan item lifecycle
- Figure 4.5: Placement evaluation and official decision lifecycle
- Figure 4.6: Planned deployment architecture
- Figure 4.7: Main object-oriented class model (Part 1 of 12: accounts and roles)
- Figure 4.7: Main object-oriented class model (Part 2 of 12: departments, programmes, and curriculum)
- Figure 4.7: Main object-oriented class model (Part 3 of 12: courses and offerings)
- Figure 4.7: Main object-oriented class model (Part 4 of 12: academic records)
- Figure 4.7: Main object-oriented class model (Part 5 of 12: prediction)
- Figure 4.7: Main object-oriented class model (Part 6 of 12: workload and study planning)
- Figure 4.7: Main object-oriented class model (Part 7 of 12: advising)
- Figure 4.7: Main object-oriented class model (Part 8 of 12: administration)
- Figure 4.7: Main object-oriented class model (Part 9 of 12: placement cycles, options, and policies)
- Figure 4.7: Main object-oriented class model (Part 10 of 12: student field selections and preferences)
- Figure 4.7: Main object-oriented class model (Part 11 of 12: eligibility evaluation and recommendation)
- Figure 4.7: Main object-oriented class model (Part 12 of 12: official placement decision)
- Figure 4.8: Conceptual entity relationship diagram (Part 1 of 12: accounts and roles)
- Figure 4.8: Conceptual entity relationship diagram (Part 2 of 12: departments, programmes, and curriculum)
- Figure 4.8: Conceptual entity relationship diagram (Part 3 of 12: courses and offerings)
- Figure 4.8: Conceptual entity relationship diagram (Part 4 of 12: academic records)
- Figure 4.8: Conceptual entity relationship diagram (Part 5 of 12: prediction)
- Figure 4.8: Conceptual entity relationship diagram (Part 6 of 12: workload and study planning)
- Figure 4.8: Conceptual entity relationship diagram (Part 7 of 12: advising)
- Figure 4.8: Conceptual entity relationship diagram (Part 8 of 12: administration)
- Figure 4.8: Conceptual entity relationship diagram (Part 9 of 12: placement cycles, options, and policies)
- Figure 4.8: Conceptual entity relationship diagram (Part 10 of 12: student field selections and preferences)
- Figure 4.8: Conceptual entity relationship diagram (Part 11 of 12: eligibility evaluation and recommendation)
- Figure 4.8: Conceptual entity relationship diagram (Part 12 of 12: official placement decision)
- Figure 4.9: Landing page
- Figure 4.10: Student dashboard
- Figure 4.11: Administrator control panel
- Figure 4.12: Role-based application navigation flow
- Figure 4.13: Selection guidance navigation flow

# LIST OF ABBREVIATIONS AND ACRONYMS

| Abbreviation | Meaning |
|---|---|
| AI | Artificial Intelligence |
| API | Application Programming Interface |
| CGPA | Cumulative Grade Point Average |
| CD | Continuous Deployment |
| CI | Continuous Integration |
| CPU | Central Processing Unit |
| CS | Computer Science |
| CSRF | Cross-Site Request Forgery |
| CSS | Cascading Style Sheets |
| EDM | Educational Data Mining |
| ERD | Entity-Relationship Diagram |
| ETB | Ethiopian Birr |
| FK | Foreign Key |
| FR | Functional Requirement |
| GPA | Grade Point Average |
| GPU | Graphics Processing Unit |
| HTML | HyperText Markup Language |
| HTTPS | HyperText Transfer Protocol Secure |
| IDE | Integrated Development Environment |
| IS | Information Systems |
| IT | Information Technology |
| JSONB | Binary JSON data type in PostgreSQL |
| NFR | Non-Functional Requirement |
| ORM | Object-Relational Mapping |
| PK | Primary Key |
| REST | Representational State Transfer |
| SQL | Structured Query Language |
| SUC | System Use Case |
| TLS | Transport Layer Security |
| UK | Unique Key |
| UML | Unified Modeling Language |
| UUID | Universally Unique Identifier |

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

# CHAPTER TWO: DESCRIPTION OF THE EXISTING SYSTEM

## 2.1 Introduction

Academic advising and performance monitoring help students understand their progress, respond to difficulties, and make informed decisions. Advisors and instructors also rely on academic records and institutional rules when supporting students.

This chapter examines three elements of the existing academic-support context: academic information and record handling, guidance provided through interaction with university personnel, and the university-wide field selection and Pre-Engineering programme selection process. It does not assume the use or absence of a particular digital platform. Specific systems, procedures, and reporting practices will be described only when confirmed through authorized institutional investigation.

## 2.2 Functions of the Existing System

**Academic information and record handling.** Universities maintain student details, programme and curriculum information, course registrations, assessment results, semester grades, and academic-standing records. These support student-record maintenance, course administration, registration and result processing, progress review, and administrative reporting. The responsible offices, systems, and degree of automation at Hawassa University will be confirmed during requirements investigation.

Published information from Hawassa University describes the following arrangements. The Office of the University Registrar is responsible for the academic calendar, registration, enrolment and degree verification, final grades, and transcript requests (Hawassa University, n.d.-c). Students with questions about registration and academic issues are directed to the registrar office of their own college or institute (Hawassa University, n.d.-d).

The published registration rules state that registration is done every semester, although some programmes register once a year. A student must take the prerequisite before registering for an advanced course, completes a registration form in triplicate, and submits the slips to the registrar office to receive a "REGISTERED" stamp. No credit is given for courses in which the student is not registered, and courses may be added or dropped during the normal registration period (Hawassa University, n.d.-a). The published grading rules describe letter grades and grade points; an incomplete ("I") grade that becomes "F" if it is not removed within a year; a supplementary examination for an "Fx" grade and course repetition for an "F"; and the exclusion of an earlier attempt of a repeated course from the semester grade point calculation (Hawassa University, n.d.-b).

These procedures refer to paper registration forms and stamped slips. The sources reviewed do not state the current degree of automation or which software, if any, supports registration and result processing at Hawassa University.

**Face-to-face academic advising.** Students may consult academic advisors to discuss progress, course choices, programme requirements, failed or repeated courses, study difficulties, and possible actions. Advisors apply professional judgment and relevant university rules. The frequency of consultations, records maintained, and follow-up procedures will be established through stakeholder consultation.

For Ethiopian public universities, Tsegab (2017) describes academic advisors as helping students with registration, academic warning, probation, and personal matters, and notes a trend toward adopting electronic technologies because resources are limited while student numbers grow. No published description of the advising procedure at Hawassa University was found in the sources reviewed.

**University-wide field selection and Pre-Engineering programme selection.** Eligible students take part in a university-wide field-selection process (Stage One). Students who select Pre-Engineering must later choose a specific Engineering programme (Stage Two). The applicable fields, programme options, eligibility rules, and timing must be verified against current university policy. Published information from other Ethiopian universities shows similar arrangements: Dambi Dollo University places students in programmes after a one-year freshman course according to their examination results (Dambi Dollo University, n.d.), and Wollo University coordinates first-year pre-engineering students until their placement in departments (Wollo University, n.d.). These are examples only; the actual procedure at Hawassa University must be taken from current university policy.

These descriptions are drawn from published sources and have not yet been verified through interviews or observation.

## 2.3 Players of the Existing System

The main participants in the academic-support activities are summarized below. Their actual responsibilities and permissions will be verified against university procedures.

**Table 2.1: Players of the existing system**

| Actor | Relevant responsibilities |
|---|---|
| Student | Reviews available academic information, raises concerns, consults advisors, and makes decisions under university rules. |
| Academic Advisor | Reviews progress, explains requirements, and supports students in considering academic options. |
| Instructor/Lecturer | Delivers courses and conducts or records assessment according to institutional procedures. |
| Department Head / Authorized Department Personnel | Oversees assigned departmental academic activities and reviews relevant information. |
| Registrar / Academic Records Personnel | Maintains or administers official student, registration, and result records. |
| Placement Personnel | Maintain placement cycles, policies, evaluations, and official placement decisions (role to be verified). |
| College / Institute Associate Registrar | Handles registration and academic questions of the students of the college or institute (Hawassa University, n.d.-d). |
| Vice President for Academic Affairs | Manages the teaching-learning cycle from student registration through graduation (Hawassa University, n.d.-e). |

## 2.4 Report Generating in the Existing System

Academic information used for monitoring and administration may include student profiles, registrations, course completion, assessment results, semester grades, CGPA, failed or repeated courses, academic standing, and outstanding programme requirements. Such information may be available through official records, reports prepared by responsible offices, or advising consultations.

Hawassa University's published pages show that the Registrar provides final grades, official transcripts, enrolment and degree verification, a clearance form for graduating students, and a medium-of-instruction letter for its graduates (Hawassa University, n.d.-b, n.d.-c, n.d.-f). The sources reviewed do not describe how often these reports are produced or their format, so report formats and access permissions will be verified using authorized sample reports and interviews.

## 2.5 Weakness of the Existing System

No published evaluation of the weaknesses of academic record handling, advising, or field selection at Hawassa University was found. The following points come from published sources or are areas the project will examine; they are not presented as confirmed weaknesses of the university.

- **Paper-based processing:** Hawassa University's published registration procedure uses paper registration forms and stamped slips (Hawassa University, n.d.-a).
- **Limited advising capacity:** Tsegab (2017) notes that advising resources are limited while student numbers grow. A study at the University of Gezira reports a shortage of faculty members, inadequate advisor training, and difficulty in coordinating meetings (Mohamad et al., 2024).
- **Information fragmentation:** Relevant records may require users to consult more than one source or office.
- **Late identification of difficulties:** Final grades may not reveal emerging difficulties during a semester.
- **Unseen combined workload:** Credit totals alone may not show overlapping assessments, repeated courses, or timetable conflicts.
- **Rule checking:** Prerequisites must be taken before advanced courses (Hawassa University, n.d.-a); how this is verified, and how much effort it requires, is not stated.
- **Limited integrated decision support:** Records, workload information, and advising may be accessed separately.

## 2.6 Strength of the Existing System

The proposed system should preserve and complement the strengths of current academic processes, as far as they can be identified from published sources:

- **Authoritative records:** The Office of the University Registrar is responsible for registration, enrolment and degree verification, final grades, and transcripts (Hawassa University, n.d.-c), so official records have a defined responsible office.
- **Formal rules:** Published registration and grading rules define prerequisites, add and drop, and the treatment of incomplete, supplementary, and repeated courses (Hawassa University, n.d.-a, n.d.-b). These provide formal decision rules that the proposed system must follow.
- **Support close to students:** Students with registration or academic questions are directed to the registrar office of their own college or institute (Hawassa University, n.d.-d).
- **Human guidance:** Advisors assist students with registration, academic warning, probation, and personal matters (Tsegab, 2017), and direct consultation allows students to explain concerns and ask follow-up questions. At the University of Gezira, an advisor's report is part of registration for students with academic difficulties, which shows how advising can be linked to formal processes.
- **Accountability:** Registration slips are submitted to and stamped by the registrar office (Hawassa University, n.d.-a), which provides a recorded approval step.

## 2.7 Description of the Proposed System

The **AI-Powered Academic Intelligence & Student Performance Prediction System** is a web-based platform intended to help students monitor progress, identify possible difficulties, plan studies, and make informed academic decisions. Authorized instructors and advisors will receive relevant information to support students.

Related work shows that the individual components are feasible. Student performance has been predicted from academic records in Ethiopia (Nemomsa et al., 2020; Getachew, 2020; Mohammed et al., 2023) and Ghana (Diekuu et al., 2025); a dialogue system has been developed for advising Ethiopian university students (Tsegab, 2017); case-based recommendation has been applied to field-of-study selection (Getnet, 2013); AI-based advising has been reviewed by Alloug et al. (2026); and constraint checking has been used to detect timetable conflicts (Handabile & Ngoma, 2026). These studies use different populations and targets, so their results cannot be assumed to transfer to Hawassa University. The proposed system combines these functions in one platform and answers the issues in Section 2.5 as follows:

- **Student performance prediction:** Separate course-level and semester-level estimates for Computer Science students, where suitable authorized data exist, with advisory early-warning indicators.
- **Rule-based academic advising:** Prerequisites, credit limits, and programme requirements are checked using verified rules, and the reasons are explained to the student.
- **Workload intelligence:** Registered courses, credit hours, assessment dates, examinations, and timetable information are summarized, and verifiable conflicts are identified.
- **Personalized study planning:** Computer Science students organize study activities around deadlines and available time and can edit the suggested plan.
- **Academic progress monitoring:** Students and authorized advisors review completed, failed, repeated, and outstanding courses.
- **Staged selection guidance:** Stage One supports all eligible students in university-wide field selection; Stage Two supports only students who selected Pre-Engineering and must choose an Engineering programme.

The academic services cover Computer Science, Information Technology, and Information Systems, with advanced prediction, workload analysis, and study planning initially focused on Computer Science. Students, lecturers, advisors, department heads, system administrators, and authorized placement personnel each use the functions permitted by their role. Predictions and recommendations are advisory; official academic and placement decisions remain with authorized university personnel.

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

# CHAPTER FOUR: SYSTEM ARCHITECTURE AND DESIGN

This chapter presents the proposed system architecture, security and deployment design, object-oriented model, database structure, and user-interface design. The design translates the requirements in Chapter Three into a coherent technical specification for the Hawassa University academic intelligence platform.

## 4.1 High-Level System Architecture

**Architectural pattern.** The system will use a **modular three-tier web architecture**: React provides the presentation tier; Django and Django REST Framework implement application logic and APIs; and Supabase provides managed PostgreSQL storage. The initial backend will be a modular monolith rather than independently deployed microservices, reducing deployment complexity while keeping functional modules separated. Prediction functions will initially run as a controlled backend module.

**Subsystem and block diagram.** Figure 4.1 shows the interaction between the presentation layer, application layer, database layer, and approved external data sources.

```mermaid
flowchart LR
    U[Students and Authorized Staff] --> B[Web Browser]
    B --> V[React Frontend<br/>Vercel]
    V -->|HTTPS REST API requests| API[Django REST Framework API<br/>Render]
    API --> AUTH[Authentication and<br/>Authorization]
    API --> SVC[Application Services]
    SVC --> AC[Academic Records<br/>and Curriculum]
    SVC --> SEL[Selection Guidance<br/>and Policy Rules]
    SVC --> ADV[Advising, Workload<br/>and Study Planning]
    SVC --> REP[Reporting and<br/>Notifications]
    SVC --> ML[Prediction Module<br/>Python / scikit-learn]
    AC --> DB[(Supabase<br/>PostgreSQL)]
    SEL --> DB
    ADV --> DB
    REP --> DB
    ML --> DB
    IMP[Authorized Data Files<br/>and Approved Sources] -->|Validated import| API
    DB -->|Query results| SVC
    SVC --> API
    API -->|JSON responses| V
    V --> B
```

**Figure 4.1: High-level system architecture**

- **Presentation layer:** The React application provides role-specific screens, collects input, and presents charts with Chart.js. It communicates with the backend over HTTPS and never connects directly to the database.
- **Application layer:** Django and Django REST Framework expose the APIs and enforce the business rules. The modules are authentication and access, academic structure, academic records, prediction, workload and planning, advising and selection guidance, and reporting and administration.
- **Prediction module:** Python, pandas, NumPy, and scikit-learn support separate course-level and semester-level tasks. Each prediction stores its model version and context separately from official grades, and a result that meets the approved early-warning rule notifies the student and advisor.
- **Database layer:** Supabase provides managed PostgreSQL storage for accounts, academic records, predictions, plans, placement policies, and audit records.
- **External sources:** Approved data files are imported through the API after validation. No live integration with university systems is assumed.

**State chart diagrams.** The state charts describe the lifecycle of the core system entities.

Figure 4.2 shows a course registration. Authorized users enter or import registrations; students cannot create or change them.

```mermaid
stateDiagram-v2
    [*] --> Recorded: Authorized user records or imports registration
    Recorded --> Registered: Structural validation succeeds
    Recorded --> Rejected: Invalid or duplicate data
    Rejected --> Recorded: Corrected data re-entered by authorized user
    Registered --> Withdrawn: Approved withdrawal or drop recorded
    Registered --> Completed: Academic period closes and final result is recorded
    Withdrawn --> [*]
    Completed --> [*]
```

**Figure 4.2: Course registration record lifecycle**

Figure 4.3 shows a prediction request. A failed or rejected request does not create an official academic result.

```mermaid
stateDiagram-v2
    [*] --> Requested
    Requested --> Validating: Prediction service receives request
    Validating --> Rejected: Missing or invalid input
    Validating --> Queued: Inputs and task definition are valid
    Queued --> Running: Model execution begins
    Running --> Completed: Output and metadata stored
    Running --> Failed: Execution or model error
    Queued --> Cancelled: Request cancelled where supported
    Completed --> [*]
    Rejected --> [*]
    Failed --> [*]
    Cancelled --> [*]
```

**Figure 4.3: Prediction request lifecycle**

Figure 4.4 shows a study-plan item, which is owned and edited by the student.

```mermaid
stateDiagram-v2
    [*] --> NotStarted
    NotStarted --> InProgress: Student begins task
    InProgress --> Completed: Student marks task complete
    InProgress --> Deferred: Student changes planned date
    Deferred --> NotStarted: New date is set
    Deferred --> InProgress: Student resumes task
    NotStarted --> Cancelled: Student removes task
    InProgress --> Cancelled: Student cancels task
    Completed --> [*]
    Cancelled --> [*]
```

**Figure 4.4: Study-plan item lifecycle**

Figure 4.5 shows placement evaluation. An advisory recommendation is separate from the official decision, which only authorized personnel may record.

```mermaid
stateDiagram-v2
    [*] --> AwaitingVerifiedPolicy
    AwaitingVerifiedPolicy --> ReadyForEvaluation: Applicable policy is verified
    AwaitingVerifiedPolicy --> Blocked: Policy or required data unavailable
    Blocked --> AwaitingVerifiedPolicy: Missing information supplied
    ReadyForEvaluation --> Evaluating: Eligibility rules are applied
    Evaluating --> EvaluationComplete: Evaluation succeeds
    Evaluating --> Blocked: Required information becomes unavailable
    EvaluationComplete --> RecommendationAvailable: Advisory output generated
    RecommendationAvailable --> AwaitingOfficialDecision: Sent for authorized review
    AwaitingOfficialDecision --> OfficiallyApproved: Authorized decision recorded
    AwaitingOfficialDecision --> OfficiallyNotApproved: Authorized decision recorded
    AwaitingOfficialDecision --> DeferredForReview: Further review required
    DeferredForReview --> AwaitingOfficialDecision: Review completed
    OfficiallyApproved --> [*]
    OfficiallyNotApproved --> [*]
```

**Figure 4.5: Placement evaluation and official decision lifecycle**

## 4.2 Security Architecture and Deployment Plan

**Security controls.** The system applies the following controls:

- **Authentication:** Django session authentication is used with Secure and HttpOnly cookies and CSRF protection. Passwords are stored only as salted hashes, login attempts are rate-limited, and password reset uses Django's time-limited tokens or an administrator-initiated reset.
- **Authorization:** Role-based and department-aware permissions are checked by the backend for every API request and every requested record, as shown in the table below.
- **Input sanitization:** All input is validated on the server for required fields, data types, allowed values, and relationships, and error messages do not expose internal details.
- **Encryption:** HTTPS protects traffic between the browser, frontend, and backend, and the database connection uses TLS. Secrets are kept in server-side environment variables.
- **Query parameterization:** Database access uses the Django ORM, which parameterizes queries dynamically; SQL statements are not built from user input.
- **Audit logging:** Important actions such as login, role changes, record changes, and placement decisions are recorded in protected audit logs.

**Table 4.1: User roles and permitted operations**

| Role | Main permitted operations |
|---|---|
| Student | View own profile and academic records; request available predictions and guidance; manage own study plan; view own reports and notifications |
| Lecturer / Instructor | Access authorized teaching-related course and student information; enter or manage permitted assessment information where approved; view permitted reports |
| Academic Advisor | View permitted advisee information, including predictions, workload, and reports; record advising interactions; provide academic guidance |
| Department Head | Access authorized department-level summaries and reports; oversee permitted departmental academic information |
| System Administrator | Manage user accounts, roles, academic-structure data, approved imports, system configuration, and technical audit information; should not automatically receive unrestricted authority to alter academic decisions |
| Authorized Placement Personnel | Maintain approved placement cycles, fields, programme options, policy versions, eligibility criteria, and official placement decisions |

**Deployment strategy.** Figure 4.6 shows the planned deployment.

```mermaid
flowchart TB
    subgraph CLIENT["User Environment"]
        USER[Student or Staff]
        BROWSER[Web Browser]
        USER --> BROWSER
    end
    subgraph VERCEL["Vercel"]
        FRONT[React Web Application]
    end
    subgraph RENDER["Render"]
        BACK[Django REST API]
        AUTHZ[Authentication and Permissions]
        LOGIC[Academic and Selection Services]
        PRED[Prediction Module]
        BACK --> AUTHZ
        BACK --> LOGIC
        LOGIC --> PRED
    end
    subgraph SUPABASE["Supabase"]
        PG[(Managed PostgreSQL)]
    end
    BROWSER -->|HTTPS| FRONT
    FRONT -->|HTTPS API| BACK
    LOGIC -->|TLS database connection| PG
    PRED --> PG
```

**Figure 4.6: Planned deployment architecture**

- **Hosting platform:** The React frontend is hosted on Vercel, the Django API on Render, and the PostgreSQL database on Supabase. Development, testing, and production use separate configurations.
- **Containerization:** Docker is not part of the initial plan because the hosting platforms provide native build and runtime services.
- **CI/CD pipeline:** Source code is kept on GitHub. Changes are reviewed through pull requests, tests run before merging, and Vercel and Render deploy from the configured branches. A failed release is rolled back to the last working version.
- **Web server configuration:** HTTPS termination and public web serving are provided by the hosting platforms, so a self-managed Nginx or Apache server is not required.
- **Backup and recovery:** Database backup uses the facilities available under the selected Supabase plan, and restoration will be tested where the plan permits.

## 4.3 Class Modeling (Object-Oriented Design)

The class model shows the domain and system classes, their attributes, methods, visibility, and relationships. Private members (-) hold sensitive or immutable data, protected members (#) hold status values changed only through class methods, and public members (+) are other attributes and operations. Student and Staff inherit from User; compositions, aggregations, and associations are shown with their multiplicities.

The design refines the analysis classes of Chapter Three. Prediction becomes PredictionRun and PredictionResult, PredictionModelVersion becomes ModelVersion, AssessmentScore becomes AssessmentResult, Result becomes CourseResult, CoursePrerequisite becomes Prerequisite, StudyTask becomes StudyPlanItem, AdvisoryRecord becomes AdvisingSession and AdvisingRecommendation, PlacementPolicyVersion becomes EligibilityPolicy and PolicyVersion, and OfficialPlacementDecision becomes PlacementDecision. The design also adds classes needed for implementation: UserRole, Staff, SemesterSummary, PredictionModel, WorkloadRecord, StudyAvailability, AdvisorAssignment, StudentFieldSelection, and SystemConfiguration. The integer identifiers of the logical model are implemented as UUIDs, and the student name (fullName) is held in User so that staff names are stored in the same way. Figure 4.7 is presented in parts for readability; a class shown without attributes is defined in another part.

```mermaid
classDiagram
class User {
      -UUID userId
      -string passwordHash
      +string username
      +string fullName
      +string email
      +string accountStatus
      +authenticate(password) bool
      +changePassword(oldPassword,newPassword) bool
      +hasPermission(permission) bool
    }
class Role {
      +UUID roleId
      +string roleName
      +string description
      +isAllowed(permission) bool
    }
class UserRole {
      +UUID userRoleId
      +datetime assignedAt
      +assign(user,role) void
      +revoke() void
    }
class Student {
      +UUID studentId
      +string studentNumber
      +int admissionYear
      #string academicStatus
      +getAcademicSummary(period) Summary
      +requestPrediction(task) PredictionRun
      +updateStudyPlan(plan) void
    }
class Staff {
      +UUID staffId
      +string staffNumber
      +string staffType
      +accessPermittedRecords() List
    }
User <|-- Student
User <|-- Staff
User "1" *-- "0..*" UserRole : role assignments
Role "1" -- "0..*" UserRole : assigned role
```

**Figure 4.7: Main object-oriented class model (Part 1 of 12: accounts and roles)**

```mermaid
classDiagram
class Department {
      +UUID departmentId
      +string departmentCode
      +string departmentName
      +listProgrammes() List
    }
class Programme {
      +UUID programmeId
      +string programmeCode
      +string programmeName
      +getCurrentCurriculum() CurriculumVersion
    }
class CurriculumVersion {
      +UUID curriculumVersionId
      +string versionName
      +date effectiveFrom
      +isApplicable(student) bool
    }
class CurriculumCourse {
      +UUID curriculumCourseId
      +string requirementType
    }
Department "1" o-- "0..*" Programme : contains
Department "0..1" o-- "0..*" Staff : employs
Programme "1" -- "0..*" Student : enrols
Programme "1" *-- "0..*" CurriculumVersion : versions
CurriculumVersion "0..1" -- "0..*" Student : followed by
CurriculumVersion "1" *-- "0..*" CurriculumCourse : requirements
class Student
class Staff
```

**Figure 4.7: Main object-oriented class model (Part 2 of 12: departments, programmes, and curriculum)**

```mermaid
classDiagram
class Course {
      +UUID courseId
      +string courseCode
      +string courseTitle
      +decimal creditHours
      +checkPrerequisites(student) bool
    }
class Prerequisite {
      +UUID prerequisiteId
      +string prerequisiteType
      +bool isVerified
    }
class CourseOffering {
      +UUID offeringId
      +string section
      +listAssessments() List
    }
class AcademicPeriod {
      +UUID academicPeriodId
      +string academicYear
      +string semester
      +isOpen(date) bool
    }
Course "1" -- "0..*" CurriculumCourse : curriculum entry
Course "1" -- "0..*" Prerequisite : requires
Course "1" -- "0..*" Prerequisite : required by
AcademicPeriod "1" -- "0..*" CourseOffering : period
Course "1" -- "0..*" CourseOffering : offered course
Staff "0..1" -- "0..*" CourseOffering : teaches
class CurriculumCourse
class Staff
```

**Figure 4.7: Main object-oriented class model (Part 3 of 12: courses and offerings)**

```mermaid
classDiagram
class Registration {
      +UUID registrationId
      #string status
      +validateRecord() bool
      +recordWithdrawal(reason) void
    }
class Assessment {
      +UUID assessmentId
      +string title
      +decimal weight
      +validateWeight() bool
    }
class AssessmentResult {
      +UUID assessmentResultId
      +decimal score
      +recordScore(score,staff) void
      +validateScore() bool
    }
class CourseResult {
      +UUID courseResultId
      +decimal totalScore
      +string letterGrade
      +decimal gradePoints
      #string resultStatus
      +finalize(staff) void
    }
class SemesterSummary {
      +UUID semesterSummaryId
      +decimal semesterGpa
      +decimal cumulativeGpa
      +string source
      +calculate() void
    }
Student "1" -- "0..*" Registration : registrations
CourseOffering "1" -- "0..*" Registration : receives
CourseOffering "1" *-- "0..*" Assessment : defines
Registration "1" -- "0..*" AssessmentResult : earns
Assessment "1" -- "0..*" AssessmentResult : assesses
Staff "0..1" -- "0..*" AssessmentResult : records
Registration "1" -- "0..1" CourseResult : finalized as
Staff "0..1" -- "0..*" CourseResult : finalizes
Student "1" -- "0..*" SemesterSummary : summarized in
AcademicPeriod "1" -- "0..*" SemesterSummary : period
class AcademicPeriod
class Staff
class Student
class CourseOffering
```

**Figure 4.7: Main object-oriented class model (Part 4 of 12: academic records)**

```mermaid
classDiagram
class PredictionModel {
      +UUID predictionModelId
      +string taskType
      +string targetDefinition
      +selectActiveVersion() ModelVersion
    }
class ModelVersion {
      +UUID modelVersionId
      +string versionLabel
      +string evaluationSummary
      +bool isApproved
      +isApprovedForUse() bool
    }
class PredictionRun {
      +UUID predictionRunId
      +datetime predictionTime
      #string status
      +validateInputs() bool
      +execute() PredictionResult
    }
class PredictionResult {
      +UUID predictionResultId
      +string predictedCategory
      +decimal predictedValue
      +bool isEarlyWarning
      +string explanationSummary
    }
PredictionModel "1" *-- "0..*" ModelVersion : versions
ModelVersion "1" -- "0..*" PredictionRun : executes
Student "1" -- "0..*" PredictionRun : requests
AcademicPeriod "1" -- "0..*" PredictionRun : period
Registration "0..1" -- "0..*" PredictionRun : course-level target
PredictionRun "1" *-- "0..*" PredictionResult : produces
class AcademicPeriod
class Student
class Registration
```

**Figure 4.7: Main object-oriented class model (Part 5 of 12: prediction)**

```mermaid
classDiagram
class WorkloadRecord {
      +UUID workloadRecordId
      +decimal totalCredits
      +decimal scheduledHours
      +calculateWorkload(student,period) WorkloadRecord
    }
class TimetableEvent {
      +UUID timetableEventId
      +string eventType
      +datetime startDatetime
      +datetime endDatetime
      +overlaps(other) bool
    }
class StudyPlan {
      +UUID studyPlanId
      +string title
      +string status
      +addItem(item) void
      +updateStatus(status) void
    }
class StudyPlanItem {
      +UUID studyPlanItemId
      +string title
      +date plannedStart
      +date plannedEnd
      +date dueDate
      +int estimatedMinutes
      +markCompleted() void
      +defer(newDate) void
    }
class StudyAvailability {
      +UUID availabilityId
      +int dayOfWeek
      +time startTime
      +time endTime
    }
Student "1" -- "0..*" WorkloadRecord : has
AcademicPeriod "1" -- "0..*" WorkloadRecord : period
CourseOffering "1" -- "0..*" TimetableEvent : schedules
Student "1" *-- "0..*" StudyPlan : owns
AcademicPeriod "1" -- "0..*" StudyPlan : covers
StudyPlan "1" *-- "1..*" StudyPlanItem : contains
StudyPlan "1" *-- "0..*" StudyAvailability : defines
CourseOffering "0..1" -- "0..*" StudyPlanItem : related to
class AcademicPeriod
class Student
class CourseOffering
```

**Figure 4.7: Main object-oriented class model (Part 6 of 12: workload and study planning)**

```mermaid
classDiagram
class AdvisorAssignment {
      +UUID advisorAssignmentId
      +date assignedFrom
      +date assignedTo
      +isActive(date) bool
    }
class AdvisingSession {
      +UUID advisingSessionId
      +datetime sessionDatetime
      +string summary
      +recordOutcome(summary) void
    }
class AdvisingRecommendation {
      +UUID advisingRecommendationId
      +string recommendationText
      +string recommendationType
    }
Student "1" -- "0..*" AdvisorAssignment : assigned
Staff "1" -- "0..*" AdvisorAssignment : advises
Student "1" -- "0..*" AdvisingSession : attends
Staff "1" -- "0..*" AdvisingSession : conducts
AdvisingSession "0..1" o-- "0..*" AdvisingRecommendation : records
Student "1" -- "0..*" AdvisingRecommendation : receives
class Student
class Staff
```

**Figure 4.7: Main object-oriented class model (Part 7 of 12: advising)**

```mermaid
classDiagram
class Notification {
      +UUID notificationId
      +string title
      +datetime createdAt
      +markRead() void
    }
class AuditLog {
      -UUID auditLogId
      -string action
      -datetime occurredAt
      +recordEvent(actor,action) void
    }
class SystemConfiguration {
      +UUID configurationId
      +string configurationKey
      +string configurationValue
    }
User "1" -- "0..*" Notification : receives
User "0..1" -- "0..*" AuditLog : actor
User "0..1" -- "0..*" SystemConfiguration : updates
class User
```

**Figure 4.7: Main object-oriented class model (Part 8 of 12: administration)**

```mermaid
classDiagram
class PlacementCycle {
      +UUID placementCycleId
      +string cycleName
      +string status
      +getApplicablePolicy(stage) PolicyVersion
    }
class AcademicField {
      +UUID fieldId
      +string fieldCode
      +string fieldName
      +bool isPreEngineering
    }
class EngineeringProgrammeOption {
      +UUID engineeringOptionId
      +string programmeCode
      +string programmeName
    }
class EligibilityPolicy {
      +UUID eligibilityPolicyId
      +string policyName
      +string stage
    }
class PolicyVersion {
      +UUID policyVersionId
      +int versionNumber
      #string verificationStatus
      +isVerifiedFor(cycle) bool
    }
PlacementCycle "1" o-- "0..*" AcademicField : offers
PlacementCycle "1" o-- "0..*" EngineeringProgrammeOption : offers
EligibilityPolicy "1" *-- "1..*" PolicyVersion : versions
PlacementCycle "1" -- "0..*" PolicyVersion : applies
```

**Figure 4.7: Main object-oriented class model (Part 9 of 12: placement cycles, options, and policies)**

```mermaid
classDiagram
class StudentFieldSelection {
      +UUID fieldSelectionId
      +string sourceReference
      +datetime recordedAt
      +isPreEngineering() bool
    }
class StudentPreference {
      +UUID preferenceId
      +int preferenceRank
      +string interestNotes
      +submit() void
    }
Student "1" -- "0..*" StudentFieldSelection : selection recorded
PlacementCycle "1" -- "0..*" StudentFieldSelection : within
AcademicField "1" -- "0..*" StudentFieldSelection : selected
User "0..1" -- "0..*" StudentFieldSelection : enters
Student "1" -- "0..*" StudentPreference : submits
PlacementCycle "1" -- "0..*" StudentPreference : receives
AcademicField "0..1" -- "0..*" StudentPreference : field preference
EngineeringProgrammeOption "0..1" -- "0..*" StudentPreference : programme preference
class User
class EngineeringProgrammeOption
class PlacementCycle
class AcademicField
class Student
```

**Figure 4.7: Main object-oriented class model (Part 10 of 12: student field selections and preferences)**

```mermaid
classDiagram
class EligibilityEvaluation {
      +UUID evaluationId
      #string evaluationStatus
      +string outcome
      +evaluate(policy,student) EligibilityEvaluation
    }
class PlacementRecommendation {
      +UUID recommendationId
      +string explanation
      +generateFrom(evaluation) void
    }
PolicyVersion "1" -- "0..*" EligibilityEvaluation : governs
Student "1" -- "0..*" EligibilityEvaluation : evaluated
PlacementCycle "1" -- "0..*" EligibilityEvaluation : within cycle
EligibilityEvaluation "1" *-- "0..*" PlacementRecommendation : generates
AcademicField "0..1" -- "0..*" PlacementRecommendation : recommended field
EngineeringProgrammeOption "0..1" -- "0..*" PlacementRecommendation : recommended programme
class EngineeringProgrammeOption
class PlacementCycle
class PolicyVersion
class AcademicField
class Student
```

**Figure 4.7: Main object-oriented class model (Part 11 of 12: eligibility evaluation and recommendation)**

```mermaid
classDiagram
class PlacementDecision {
      +UUID decisionId
      +string decisionStatus
      +recordOfficialDecision(actor) void
    }
EligibilityEvaluation "1" --> "0..1" PlacementDecision : may lead to
User "1" -- "0..*" PlacementDecision : records
AcademicField "0..1" -- "0..*" PlacementDecision : decided field
EngineeringProgrammeOption "0..1" -- "0..*" PlacementDecision : decided programme
class User
class EngineeringProgrammeOption
class AcademicField
class EligibilityEvaluation
```

**Figure 4.7: Main object-oriented class model (Part 12 of 12: official placement decision)**

## 4.4 Database Design / Persistent Storage Design

The system will use **Supabase managed PostgreSQL** as its persistent relational database. The logical design is relational and follows normalization principles. Tables are organized around distinct entities, with primary keys identifying records and foreign keys enforcing relationships. Repeated or multi-valued information is represented through related tables rather than duplicated in a single field.

The logical entity User is implemented in PostgreSQL under a non-reserved table name (for example app_user), because user is a reserved word; if Django's custom user model is used, its table name is set explicitly. Logical names are used throughout this chapter.

### 4.4.1 Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
USER {
      uuid user_id PK
      varchar username UK
      varchar full_name
      varchar email UK
      varchar password_hash
      varchar account_status
    }
ROLE {
      uuid role_id PK
      varchar role_name UK
      varchar description
    }
USER_ROLE {
      uuid user_role_id PK
      uuid user_id FK
      uuid role_id FK
      uuid assigned_by FK
      timestamptz assigned_at
    }
STUDENT {
      uuid student_id PK
      uuid user_id FK
      uuid programme_id FK
      uuid curriculum_version_id FK
      varchar student_number UK
      int admission_year
      varchar academic_status
    }
STAFF {
      uuid staff_id PK
      uuid user_id FK
      uuid department_id FK
      varchar staff_number UK
      varchar staff_type
    }
USER ||--o| STUDENT : profile
USER ||--o| STAFF : profile
USER ||--o{ USER_ROLE : assigned
USER o|--o{ USER_ROLE : assigns
ROLE ||--o{ USER_ROLE : grants
```

**Figure 4.8: Conceptual entity relationship diagram (Part 1 of 12: accounts and roles)**

```mermaid
erDiagram
DEPARTMENT {
      uuid department_id PK
      varchar department_code UK
      varchar department_name
    }
PROGRAMME {
      uuid programme_id PK
      uuid department_id FK
      varchar programme_code
      varchar programme_name
    }
CURRICULUM_VERSION {
      uuid curriculum_version_id PK
      uuid programme_id FK
      varchar version_name
      date effective_from
      date effective_to
    }
CURRICULUM_COURSE {
      uuid curriculum_course_id PK
      uuid curriculum_version_id FK
      uuid course_id FK
      varchar requirement_type
    }
DEPARTMENT o|--o{ STAFF : employs
DEPARTMENT ||--o{ PROGRAMME : contains
PROGRAMME ||--o{ STUDENT : enrols
PROGRAMME ||--o{ CURRICULUM_VERSION : defines
CURRICULUM_VERSION o|--o{ STUDENT : followed_by
CURRICULUM_VERSION ||--o{ CURRICULUM_COURSE : includes
```

**Figure 4.8: Conceptual entity relationship diagram (Part 2 of 12: departments, programmes, and curriculum)**

```mermaid
erDiagram
COURSE {
      uuid course_id PK
      varchar course_code
      varchar course_title
      numeric credit_hours
      varchar status
    }
PREREQUISITE {
      uuid prerequisite_id PK
      uuid course_id FK
      uuid prerequisite_course_id FK
      varchar prerequisite_type
      boolean is_verified
    }
COURSE_OFFERING {
      uuid offering_id PK
      uuid course_id FK
      uuid academic_period_id FK
      uuid instructor_staff_id FK
      varchar section
    }
ACADEMIC_PERIOD {
      uuid academic_period_id PK
      varchar academic_year
      varchar semester
      date start_date
      date end_date
    }
COURSE ||--o{ CURRICULUM_COURSE : appears_in
COURSE ||--o{ PREREQUISITE : requires
COURSE ||--o{ PREREQUISITE : required_by
ACADEMIC_PERIOD ||--o{ COURSE_OFFERING : schedules
COURSE ||--o{ COURSE_OFFERING : offered_as
STAFF o|--o{ COURSE_OFFERING : teaches
```

**Figure 4.8: Conceptual entity relationship diagram (Part 3 of 12: courses and offerings)**

```mermaid
erDiagram
REGISTRATION {
      uuid registration_id PK
      uuid student_id FK
      uuid offering_id FK
      varchar registration_status
      int attempt_number
    }
ASSESSMENT {
      uuid assessment_id PK
      uuid offering_id FK
      varchar title
      numeric weight
      date due_date
    }
ASSESSMENT_RESULT {
      uuid assessment_result_id PK
      uuid assessment_id FK
      uuid registration_id FK
      numeric score
      uuid recorded_by FK
    }
COURSE_RESULT {
      uuid course_result_id PK
      uuid registration_id FK
      numeric total_score
      varchar letter_grade
      numeric grade_points
      varchar result_status
      uuid finalized_by FK
      timestamptz finalized_at
    }
SEMESTER_SUMMARY {
      uuid semester_summary_id PK
      uuid student_id FK
      uuid academic_period_id FK
      numeric semester_gpa
      numeric cumulative_gpa
      varchar source
    }
STUDENT ||--o{ REGISTRATION : makes
COURSE_OFFERING ||--o{ REGISTRATION : receives
COURSE_OFFERING ||--o{ ASSESSMENT : defines
REGISTRATION ||--o{ ASSESSMENT_RESULT : earns
ASSESSMENT ||--o{ ASSESSMENT_RESULT : records
STAFF o|--o{ ASSESSMENT_RESULT : records_score
REGISTRATION ||--o| COURSE_RESULT : finalized_as
STAFF o|--o{ COURSE_RESULT : finalizes
STUDENT ||--o{ SEMESTER_SUMMARY : has
ACADEMIC_PERIOD ||--o{ SEMESTER_SUMMARY : summarizes_period
```

**Figure 4.8: Conceptual entity relationship diagram (Part 4 of 12: academic records)**

```mermaid
erDiagram
PREDICTION_MODEL {
      uuid prediction_model_id PK
      varchar task_type
      varchar target_definition
      varchar status
    }
MODEL_VERSION {
      uuid model_version_id PK
      uuid prediction_model_id FK
      varchar version_label
      jsonb evaluation_summary
      boolean is_approved
    }
PREDICTION_RUN {
      uuid prediction_run_id PK
      uuid model_version_id FK
      uuid student_id FK
      uuid academic_period_id FK
      uuid registration_id FK
      timestamptz prediction_time
      varchar status
    }
PREDICTION_RESULT {
      uuid prediction_result_id PK
      uuid prediction_run_id FK
      numeric predicted_value
      varchar predicted_category
      numeric confidence_or_probability
      boolean is_early_warning
      text explanation_summary
    }
PREDICTION_MODEL ||--o{ MODEL_VERSION : versions
MODEL_VERSION ||--o{ PREDICTION_RUN : executes
STUDENT ||--o{ PREDICTION_RUN : requests
ACADEMIC_PERIOD ||--o{ PREDICTION_RUN : targets_period
REGISTRATION o|--o{ PREDICTION_RUN : targets_course
PREDICTION_RUN ||--o{ PREDICTION_RESULT : produces
```

**Figure 4.8: Conceptual entity relationship diagram (Part 5 of 12: prediction)**

```mermaid
erDiagram
WORKLOAD_RECORD {
      uuid workload_record_id PK
      uuid student_id FK
      uuid academic_period_id FK
      numeric total_credits
      numeric scheduled_hours
    }
TIMETABLE_EVENT {
      uuid timetable_event_id PK
      uuid offering_id FK
      varchar event_type
      timestamptz start_datetime
      timestamptz end_datetime
    }
STUDY_PLAN {
      uuid study_plan_id PK
      uuid student_id FK
      uuid academic_period_id FK
      varchar title
      varchar status
    }
STUDY_PLAN_ITEM {
      uuid study_plan_item_id PK
      uuid study_plan_id FK
      uuid offering_id FK
      varchar title
      date planned_start
      date planned_end
      date due_date
      int estimated_minutes
      varchar completion_status
    }
STUDY_AVAILABILITY {
      uuid availability_id PK
      uuid study_plan_id FK
      smallint day_of_week
      time start_time
      time end_time
    }
STUDENT ||--o{ WORKLOAD_RECORD : has
ACADEMIC_PERIOD ||--o{ WORKLOAD_RECORD : summarizes
COURSE_OFFERING ||--o{ TIMETABLE_EVENT : schedules
STUDENT ||--o{ STUDY_PLAN : owns
ACADEMIC_PERIOD ||--o{ STUDY_PLAN : covers
STUDY_PLAN ||--|{ STUDY_PLAN_ITEM : contains
STUDY_PLAN ||--o{ STUDY_AVAILABILITY : defines
COURSE_OFFERING o|--o{ STUDY_PLAN_ITEM : related_to
```

**Figure 4.8: Conceptual entity relationship diagram (Part 6 of 12: workload and study planning)**

```mermaid
erDiagram
ADVISOR_ASSIGNMENT {
      uuid advisor_assignment_id PK
      uuid student_id FK
      uuid advisor_staff_id FK
      date assigned_from
      date assigned_to
    }
ADVISING_SESSION {
      uuid advising_session_id PK
      uuid student_id FK
      uuid advisor_staff_id FK
      timestamptz session_datetime
    }
ADVISING_RECOMMENDATION {
      uuid advising_recommendation_id PK
      uuid advising_session_id FK
      uuid student_id FK
      text recommendation_text
      varchar recommendation_type
    }
STUDENT ||--o{ ADVISOR_ASSIGNMENT : assigned
STAFF ||--o{ ADVISOR_ASSIGNMENT : advises
STUDENT ||--o{ ADVISING_SESSION : attends
STAFF ||--o{ ADVISING_SESSION : conducts
ADVISING_SESSION o|--o{ ADVISING_RECOMMENDATION : records
STUDENT ||--o{ ADVISING_RECOMMENDATION : receives
```

**Figure 4.8: Conceptual entity relationship diagram (Part 7 of 12: advising)**

```mermaid
erDiagram
NOTIFICATION {
      uuid notification_id PK
      uuid user_id FK
      varchar title
      timestamptz created_at
      timestamptz read_at
    }
AUDIT_LOG {
      uuid audit_log_id PK
      uuid actor_user_id FK
      varchar action
      varchar resource_type
      timestamptz occurred_at
    }
SYSTEM_CONFIGURATION {
      uuid configuration_id PK
      varchar configuration_key UK
      text configuration_value
      uuid updated_by FK
    }
USER ||--o{ NOTIFICATION : receives
USER o|--o{ AUDIT_LOG : performs
USER o|--o{ SYSTEM_CONFIGURATION : updates
```

**Figure 4.8: Conceptual entity relationship diagram (Part 8 of 12: administration)**

```mermaid
erDiagram
PLACEMENT_CYCLE {
      uuid placement_cycle_id PK
      varchar cycle_name
      varchar academic_year
      varchar status
    }
ACADEMIC_FIELD {
      uuid field_id PK
      uuid placement_cycle_id FK
      varchar field_code
      varchar field_name
      boolean is_pre_engineering
    }
ENGINEERING_PROGRAMME_OPTION {
      uuid engineering_option_id PK
      uuid placement_cycle_id FK
      varchar programme_code
      varchar programme_name
    }
ELIGIBILITY_POLICY {
      uuid eligibility_policy_id PK
      varchar policy_name
      varchar stage
    }
POLICY_VERSION {
      uuid policy_version_id PK
      uuid eligibility_policy_id FK
      uuid placement_cycle_id FK
      int version_number
      varchar verification_status
    }
PLACEMENT_CYCLE ||--o{ ACADEMIC_FIELD : offers
PLACEMENT_CYCLE ||--o{ ENGINEERING_PROGRAMME_OPTION : offers
ELIGIBILITY_POLICY ||--|{ POLICY_VERSION : versions
PLACEMENT_CYCLE ||--o{ POLICY_VERSION : applies
```

**Figure 4.8: Conceptual entity relationship diagram (Part 9 of 12: placement cycles, options, and policies)**

```mermaid
erDiagram
STUDENT_FIELD_SELECTION {
      uuid field_selection_id PK
      uuid student_id FK
      uuid placement_cycle_id FK
      uuid field_id FK
      uuid recorded_by FK
      timestamptz recorded_at
    }
STUDENT_PREFERENCE {
      uuid preference_id PK
      uuid student_id FK
      uuid placement_cycle_id FK
      uuid field_id FK
      uuid engineering_option_id FK
      varchar stage
      int preference_rank
      text interest_notes
    }
STUDENT ||--o{ STUDENT_FIELD_SELECTION : recorded_for
PLACEMENT_CYCLE ||--o{ STUDENT_FIELD_SELECTION : within
ACADEMIC_FIELD ||--o{ STUDENT_FIELD_SELECTION : selected
USER o|--o{ STUDENT_FIELD_SELECTION : enters
STUDENT ||--o{ STUDENT_PREFERENCE : submits
PLACEMENT_CYCLE ||--o{ STUDENT_PREFERENCE : receives
ACADEMIC_FIELD o|--o{ STUDENT_PREFERENCE : selected_field
ENGINEERING_PROGRAMME_OPTION o|--o{ STUDENT_PREFERENCE : selected_programme
```

**Figure 4.8: Conceptual entity relationship diagram (Part 10 of 12: student field selections and preferences)**

```mermaid
erDiagram
ELIGIBILITY_EVALUATION {
      uuid evaluation_id PK
      uuid student_id FK
      uuid placement_cycle_id FK
      uuid policy_version_id FK
      varchar stage
      varchar evaluation_status
      varchar outcome
    }
PLACEMENT_RECOMMENDATION {
      uuid recommendation_id PK
      uuid evaluation_id FK
      uuid field_id FK
      uuid engineering_option_id FK
      text explanation
    }
POLICY_VERSION ||--o{ ELIGIBILITY_EVALUATION : governs
STUDENT ||--o{ ELIGIBILITY_EVALUATION : receives
PLACEMENT_CYCLE ||--o{ ELIGIBILITY_EVALUATION : within_cycle
ELIGIBILITY_EVALUATION ||--o{ PLACEMENT_RECOMMENDATION : generates
ACADEMIC_FIELD o|--o{ PLACEMENT_RECOMMENDATION : recommended_field
ENGINEERING_PROGRAMME_OPTION o|--o{ PLACEMENT_RECOMMENDATION : recommended_programme
```

**Figure 4.8: Conceptual entity relationship diagram (Part 11 of 12: eligibility evaluation and recommendation)**

```mermaid
erDiagram
PLACEMENT_DECISION {
      uuid decision_id PK
      uuid evaluation_id FK
      uuid decided_by FK
      uuid field_id FK
      uuid engineering_option_id FK
      varchar decision_status
    }
ELIGIBILITY_EVALUATION ||--o| PLACEMENT_DECISION : may_result_in
USER ||--o{ PLACEMENT_DECISION : records
ACADEMIC_FIELD o|--o{ PLACEMENT_DECISION : decided_field
ENGINEERING_PROGRAMME_OPTION o|--o{ PLACEMENT_DECISION : decided_programme
```

**Figure 4.8: Conceptual entity relationship diagram (Part 12 of 12: official placement decision)**

The ERD identifies primary keys (PK), foreign keys (FK), and unique business identifiers (UK) in the entity attributes. Relationship symbols show cardinality, including optional one-to-one, one-to-many, and optional relationships. For readability, the diagram is presented in parts by entity group; an entity shown without attributes is defined in another part. The placement option references use separate nullable foreign keys for an AcademicField or EngineeringProgrammeOption. PostgreSQL check constraints must enforce that exactly one option reference is populated and that it matches the stage being evaluated. A student's Stage Two eligibility is determined from StudentFieldSelection and the AcademicField.is_pre_engineering marker. The detailed physical schema will be finalized against approved university data definitions and placement rules.

### 4.4.2 Relational Data Dictionary / Data Schema

The data dictionary lists the fields, data types, constraints, and descriptions of each table. Exact field lengths and permitted status values will be confirmed against approved university definitions before implementation.

**Table 4.2: Data dictionary: identity and access**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: User** |  |  |  |
| user_id | UUID | PK | Internal account identifier |
| username | VARCHAR(80) | UNIQUE, NOT NULL | Login username |
| full_name | VARCHAR(150) | NOT NULL | Name of the student or staff member (FR-11) |
| email | VARCHAR(254) | UNIQUE, NOT NULL | Account email |
| password_hash | VARCHAR(255) | NOT NULL | Django-generated password hash |
| account_status | VARCHAR(20) | NOT NULL, CHECK | Active, suspended, deactivated, or locked account state |
| created_at, updated_at | TIMESTAMPTZ | NOT NULL | Account creation and last update |
| **Table: Role** |  |  |  |
| role_id | UUID | PK | Role identifier |
| role_name | VARCHAR(60) | UNIQUE, NOT NULL | Defined application role |
| description | TEXT | NULL | Role purpose |
| **Table: UserRole** |  |  |  |
| user_role_id | UUID | PK | Role assignment identifier |
| user_id, role_id | UUID | FK, NOT NULL | Assigned user and role |
| assigned_by | UUID | FK User, NULL | Account responsible for assignment |
| assigned_at | TIMESTAMPTZ | NOT NULL | Assignment timestamp |
| **Table: Student** |  |  |  |
| student_id | UUID | PK | Student profile identifier |
| user_id | UUID | FK User, UNIQUE, NOT NULL | Linked account |
| student_number | VARCHAR(40) | UNIQUE, NOT NULL | Institutional student number |
| admission_year | SMALLINT | NOT NULL | Admission year |
| academic_status | VARCHAR(30) | NOT NULL | Verified academic standing |
| programme_id | UUID | FK Programme, NOT NULL | Programme in which the student is enrolled; the department is derived through the programme |
| curriculum_version_id | UUID | FK CurriculumVersion, NULL | Applicable curriculum version once verified |
| **Table: Staff** |  |  |  |
| staff_id | UUID | PK | Staff profile identifier |
| user_id | UUID | FK User, UNIQUE, NOT NULL | Linked account |
| department_id | UUID | FK Department, NULL | Assigned department |
| staff_number | VARCHAR(40) | UNIQUE, NOT NULL | Institutional staff number |
| staff_type | VARCHAR(40) | NOT NULL | Staff category |

**Table 4.3: Data dictionary: academic structure**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: Department** |  |  |  |
| department_id | UUID | PK | Department identifier |
| department_code | VARCHAR(20) | UNIQUE, NOT NULL | Department code, e.g. CS, IT, IS |
| department_name | VARCHAR(120) | NOT NULL | Department name |
| **Table: Programme** |  |  |  |
| programme_id | UUID | PK | Programme identifier |
| department_id | UUID | FK Department, NOT NULL | Owning department for the academic programme |
| programme_code | VARCHAR(30) | NOT NULL | Programme code |
| programme_name | VARCHAR(160) | NOT NULL | Programme name |
| **Table: AcademicPeriod** |  |  |  |
| academic_period_id | UUID | PK | Academic-period identifier |
| academic_year | VARCHAR(20) | NOT NULL | Official academic-year label |
| semester | VARCHAR(30) | NOT NULL | Official semester label |
| start_date, end_date | DATE | NOT NULL, CHECK | Period boundaries; end must not precede start |
| status | VARCHAR(20) | NOT NULL | Planned, open, or closed state |
| **Table: Course** |  |  |  |
| course_id | UUID | PK | Course identifier |
| course_code | VARCHAR(30) | NOT NULL | Official course code |
| course_title | VARCHAR(180) | NOT NULL | Course title |
| credit_hours | NUMERIC(4,1) | CHECK > 0 | Approved course credit value |
| description | TEXT | NULL | Course description |
| status | VARCHAR(20) | NOT NULL | Course availability state |
| **Table: CurriculumVersion** |  |  |  |
| curriculum_version_id | UUID | PK | Curriculum version identifier |
| programme_id | UUID | FK Programme, NOT NULL | Programme using the curriculum |
| version_name | VARCHAR(80) | NOT NULL | Curriculum label |
| effective_from, effective_to | DATE | NOT NULL / NULL | Validity period |
| **Table: CurriculumCourse** |  |  |  |
| curriculum_course_id | UUID | PK | Curriculum-course row |
| curriculum_version_id | UUID | FK CurriculumVersion, NOT NULL | Parent curriculum |
| course_id | UUID | FK Course, NOT NULL | Included course |
| requirement_type | VARCHAR(30) | NOT NULL | Core, elective, or approved requirement type |
| recommended_year, recommended_semester | SMALLINT | NULL | Recommended study position |
| **Table: Prerequisite** |  |  |  |
| prerequisite_id | UUID | PK | Prerequisite relationship identifier |
| course_id | UUID | FK Course, NOT NULL | Course requiring a prerequisite |
| prerequisite_course_id | UUID | FK Course, NOT NULL | Required prior course |
| prerequisite_type | VARCHAR(30) | NOT NULL | Type of prerequisite rule |
| is_verified | BOOLEAN | NOT NULL, DEFAULT FALSE | Set when the rule is confirmed from approved curriculum documents |
| **Table: CourseOffering** |  |  |  |
| offering_id | UUID | PK | Course-offering identifier |
| course_id | UUID | FK Course, NOT NULL | Offered course |
| academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Offering period |
| instructor_staff_id | UUID | FK Staff, NULL | Assigned instructor where available |
| section | VARCHAR(30) | NOT NULL | Section identifier |

**Table 4.4: Data dictionary: academic records**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: Registration** |  |  |  |
| registration_id | UUID | PK | Registration identifier |
| student_id | UUID | FK Student, NOT NULL | Registered student |
| offering_id | UUID | FK CourseOffering, NOT NULL | Selected course offering |
| registration_status | VARCHAR(25) | NOT NULL | Recorded, registered, rejected, withdrawn, or completed (Figure 4.2) |
| attempt_number | SMALLINT | NOT NULL, CHECK > 0 | Attempt sequence |
| registered_at | TIMESTAMPTZ | NOT NULL | Submission or confirmation timestamp |
| **Table: Assessment** |  |  |  |
| assessment_id | UUID | PK | Assessment identifier |
| offering_id | UUID | FK CourseOffering, NOT NULL | Course offering defining the assessment |
| title | VARCHAR(120) | NOT NULL | Assessment title |
| assessment_type | VARCHAR(40) | NOT NULL | Assessment category |
| weight | NUMERIC(5,2) | CHECK > 0 | Assessment contribution |
| due_date | DATE | NULL | Due date, if applicable |
| **Table: AssessmentResult** |  |  |  |
| assessment_result_id | UUID | PK | Recorded result identifier |
| assessment_id | UUID | FK Assessment, NOT NULL | Assessment being graded |
| registration_id | UUID | FK Registration, NOT NULL | Student course registration |
| score | NUMERIC(6,2) | CHECK within approved range | Official recorded score |
| recorded_by | UUID | FK Staff, NULL | Authorized staff member recording the score |
| recorded_at | TIMESTAMPTZ | NOT NULL | Result recording time |
| **Table: CourseResult** |  |  |  |
| course_result_id | UUID | PK | Final course result identifier |
| registration_id | UUID | FK Registration, UNIQUE, NOT NULL | Registration attempt to which the final result belongs |
| total_score | NUMERIC(6,2) | NULL, CHECK within approved range | Final total score where the grading scheme uses one |
| letter_grade | VARCHAR(5) | NULL | Official letter grade under the approved grading scale |
| grade_points | NUMERIC(3,2) | NULL, CHECK >= 0 | Grade points of the letter grade |
| result_status | VARCHAR(25) | NOT NULL | Final, incomplete, supplementary pending, or other approved state |
| finalized_by | UUID | FK Staff, NULL | Authorized staff member; null for approved imports |
| finalized_at | TIMESTAMPTZ | NOT NULL | Finalization or import time |
| **Table: SemesterSummary** |  |  |  |
| semester_summary_id | UUID | PK | Semester summary identifier |
| student_id | UUID | FK Student, NOT NULL | Student concerned |
| academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Period summarized; unique together with student_id |
| semester_credits | NUMERIC(5,1) | NOT NULL, CHECK >= 0 | Credits counted in the semester |
| semester_gpa | NUMERIC(4,2) | NULL | Semester GPA under the approved grading rules |
| cumulative_gpa | NUMERIC(4,2) | NULL | Cumulative GPA up to the period |
| source | VARCHAR(20) | NOT NULL | Official (imported) or calculated by the system |
| calculated_at | TIMESTAMPTZ | NOT NULL | Calculation or import time |

**Table 4.5: Data dictionary: prediction**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: PredictionModel** |  |  |  |
| prediction_model_id | UUID | PK | Prediction task/model identifier |
| task_type | VARCHAR(40) | NOT NULL | Course-risk or semester-performance task |
| target_definition | TEXT | NOT NULL | Exact prediction target |
| description | TEXT | NULL | Model purpose and scope |
| status | VARCHAR(20) | NOT NULL | Model availability state |
| **Table: ModelVersion** |  |  |  |
| model_version_id | UUID | PK | Trained model version identifier |
| prediction_model_id | UUID | FK PredictionModel, NOT NULL | Parent prediction task |
| version_label | VARCHAR(40) | NOT NULL | Version label |
| training_data_reference | TEXT | NULL | Governed reference to training dataset |
| evaluation_summary | JSONB | NULL | Evaluation metrics and validation summary |
| is_approved | BOOLEAN | NOT NULL, DEFAULT FALSE | Set when the version is approved for use in predictions |
| created_at | TIMESTAMPTZ | NOT NULL | Version creation timestamp |
| **Table: PredictionRun** |  |  |  |
| prediction_run_id | UUID | PK | Prediction execution identifier |
| model_version_id | UUID | FK ModelVersion, NOT NULL | Model version used |
| student_id | UUID | FK Student, NOT NULL | Student subject of prediction |
| academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Relevant academic period |
| registration_id | UUID | FK Registration, NULL | Required for course-level prediction |
| prediction_time | TIMESTAMPTZ | NOT NULL | Information cut-off for leakage prevention |
| executed_at | TIMESTAMPTZ | NULL | Actual execution timestamp |
| status | VARCHAR(20) | NOT NULL | Requested, validating, queued, running, completed, failed, rejected, or cancelled (Figure 4.3) |
| **Table: PredictionResult** |  |  |  |
| prediction_result_id | UUID | PK | Prediction output identifier |
| prediction_run_id | UUID | FK PredictionRun, NOT NULL | Parent prediction run |
| predicted_value | NUMERIC(10,4) | NULL | Numeric estimate where target is numeric |
| predicted_category | VARCHAR(60) | NULL | Categorical estimate where target is categorical |
| confidence_or_probability | NUMERIC(6,5) | NULL, CHECK 0–1 | Calibrated probability/confidence only where supported |
| is_early_warning | BOOLEAN | NOT NULL, DEFAULT FALSE | Advisory flag set when the approved early-warning rule identifies possible academic risk |
| explanation_summary | TEXT | NULL | Human-readable explanation |

**Table 4.6: Data dictionary: workload and study planning**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: WorkloadRecord** |  |  |  |
| workload_record_id | UUID | PK | Workload summary identifier |
| student_id | UUID | FK Student, NOT NULL | Student concerned |
| academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Period summarized |
| total_credits | NUMERIC(5,1) | NOT NULL, CHECK >= 0 | Registered credit total |
| scheduled_hours | NUMERIC(6,2) | NULL, CHECK >= 0 | Derived timetable hours when data exist |
| calculation_date | TIMESTAMPTZ | NOT NULL | Summary calculation time |
| **Table: TimetableEvent** |  |  |  |
| timetable_event_id | UUID | PK | Timetable event identifier |
| offering_id | UUID | FK CourseOffering, NOT NULL | Related course offering |
| event_type | VARCHAR(30) | NOT NULL | Lecture, lab, tutorial, examination, or approved type |
| start_datetime, end_datetime | TIMESTAMPTZ | NOT NULL, CHECK | Event boundaries |
| location | VARCHAR(120) | NULL | Room or location |
| **Table: StudyPlan** |  |  |  |
| study_plan_id | UUID | PK | Study plan identifier |
| student_id | UUID | FK Student, NOT NULL | Plan owner |
| academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Relevant period |
| title | VARCHAR(140) | NOT NULL | Plan title |
| status | VARCHAR(25) | NOT NULL | Active, archived, or completed state |
| created_at | TIMESTAMPTZ | NOT NULL | Creation time |
| **Table: StudyPlanItem** |  |  |  |
| study_plan_item_id | UUID | PK | Plan task identifier |
| study_plan_id | UUID | FK StudyPlan, NOT NULL | Parent plan |
| title | VARCHAR(160) | NOT NULL | Task title |
| description | TEXT | NULL | Task details |
| planned_start, planned_end | DATE | NULL | Planned task dates |
| offering_id | UUID | FK CourseOffering, NULL | Course offering the task relates to, if any |
| due_date | DATE | NULL | Task deadline |
| estimated_minutes | INTEGER | NULL, CHECK > 0 | Student's estimated task duration |
| completion_status | VARCHAR(25) | NOT NULL | Not started, in progress, deferred, completed, or cancelled |
| **Table: StudyAvailability** |  |  |  |
| availability_id | UUID | PK | Available-period identifier |
| study_plan_id | UUID | FK StudyPlan, NOT NULL | Parent plan |
| day_of_week | SMALLINT | NOT NULL, CHECK 1–7 | Day of the week of the recurring slot |
| start_time, end_time | TIME | NOT NULL, CHECK end > start | Slot boundaries |

**Table 4.7: Data dictionary: advising**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: AdvisorAssignment** |  |  |  |
| advisor_assignment_id | UUID | PK | Assignment identifier |
| student_id | UUID | FK Student, NOT NULL | Advised student |
| advisor_staff_id | UUID | FK Staff, NOT NULL | Assigned advisor |
| assigned_from, assigned_to | DATE | NOT NULL / NULL | Assignment validity; open-ended when assigned_to is null |
| **Table: AdvisingSession** |  |  |  |
| advising_session_id | UUID | PK | Advising interaction identifier |
| student_id | UUID | FK Student, NOT NULL | Student advised |
| advisor_staff_id | UUID | FK Staff, NOT NULL | Advisor |
| session_datetime | TIMESTAMPTZ | NOT NULL | Session time |
| summary | TEXT | NULL | Session summary |
| **Table: AdvisingRecommendation** |  |  |  |
| advising_recommendation_id | UUID | PK | Advice identifier |
| advising_session_id | UUID | FK AdvisingSession, NULL | Related session if recorded during one |
| student_id | UUID | FK Student, NOT NULL | Student receiving advice |
| recommendation_text | TEXT | NOT NULL | Recommendation details |
| recommendation_type | VARCHAR(40) | NOT NULL | Advice category |
| created_at | TIMESTAMPTZ | NOT NULL | Creation time |

**Table 4.8: Data dictionary: selection guidance**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: PlacementCycle** |  |  |  |
| placement_cycle_id | UUID | PK | Placement cycle identifier |
| cycle_name | VARCHAR(120) | NOT NULL | Cycle label |
| academic_year | VARCHAR(20) | NOT NULL | Applicable academic year |
| status | VARCHAR(25) | NOT NULL | Cycle state |
| stage_one_start, stage_one_end | DATE | NULL | Stage One window if officially defined |
| stage_two_start, stage_two_end | DATE | NULL | Stage Two window if officially defined |
| **Table: AcademicField** |  |  |  |
| field_id | UUID | PK | University-wide field identifier |
| placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Cycle offering the field |
| field_code | VARCHAR(40) | NOT NULL | Approved field code |
| field_name | VARCHAR(160) | NOT NULL | Approved field name |
| description | TEXT | NULL | Field description |
| is_active | BOOLEAN | NOT NULL | Availability in the cycle |
| is_pre_engineering | BOOLEAN | NOT NULL, DEFAULT FALSE | Marks the approved field whose selection leads to Stage Two |
| **Table: EngineeringProgrammeOption** |  |  |  |
| engineering_option_id | UUID | PK | Engineering option identifier |
| placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Cycle offering the option |
| programme_code | VARCHAR(40) | NOT NULL | Approved Engineering programme code |
| programme_name | VARCHAR(160) | NOT NULL | Programme name |
| description | TEXT | NULL | Option description |
| is_active | BOOLEAN | NOT NULL | Availability in the cycle |
| **Table: EligibilityPolicy** |  |  |  |
| eligibility_policy_id | UUID | PK | Policy identifier |
| policy_name | VARCHAR(140) | NOT NULL | Policy name |
| stage | VARCHAR(20) | NOT NULL | Stage One or Stage Two |
| description | TEXT | NULL | Policy summary |
| approval_reference | VARCHAR(120) | NULL | Official approval reference |
| **Table: PolicyVersion** |  |  |  |
| policy_version_id | UUID | PK | Policy version identifier |
| eligibility_policy_id | UUID | FK EligibilityPolicy, NOT NULL | Parent policy |
| placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Applicable cycle |
| version_number | INTEGER | NOT NULL, CHECK > 0 | Version sequence |
| effective_from, effective_to | DATE | NOT NULL / NULL | Version validity |
| verification_status | VARCHAR(25) | NOT NULL | Verified or unverified state |
| policy_document_reference | TEXT | NULL | Controlled source reference |
| **Table: StudentFieldSelection** |  |  |  |
| field_selection_id | UUID | PK | Recorded selection identifier |
| student_id | UUID | FK Student, NOT NULL | Student concerned |
| placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Cycle of the selection; unique together with student_id |
| field_id | UUID | FK AcademicField, NOT NULL | Field recorded as selected |
| recorded_by | UUID | FK User, NULL | Authorized user entering the record; null for approved imports |
| source_reference | VARCHAR(120) | NULL | Official reference or import batch |
| recorded_at | TIMESTAMPTZ | NOT NULL | Recording time |
| **Table: StudentPreference** |  |  |  |
| preference_id | UUID | PK | Preference identifier |
| student_id | UUID | FK Student, NOT NULL | Student submitting preference |
| placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Applicable cycle |
| stage | VARCHAR(20) | NOT NULL | Stage One or Stage Two |
| field_id | UUID | FK AcademicField, NULL | Selected Stage One field |
| engineering_option_id | UUID | FK EngineeringProgrammeOption, NULL | Selected Stage Two option |
| preference_rank | SMALLINT | NOT NULL, CHECK > 0 | Preference order |
| interest_notes | TEXT | NULL | Interests or reasons stated by the student for advisory comparison (FR-93) |
| submitted_at | TIMESTAMPTZ | NOT NULL | Submission time |
| **Table: EligibilityEvaluation** |  |  |  |
| evaluation_id | UUID | PK | Evaluation identifier |
| student_id | UUID | FK Student, NOT NULL | Evaluated student |
| placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Applicable cycle |
| policy_version_id | UUID | FK PolicyVersion, NOT NULL | Exact policy used |
| stage | VARCHAR(20) | NOT NULL | Stage evaluated |
| evaluation_status | VARCHAR(30) | NOT NULL | Blocked, evaluating, or completed (Figure 4.5) |
| outcome | VARCHAR(30) | NULL | Eligible, not eligible, or needs review; set when the evaluation completes |
| criteria_snapshot | JSONB | NOT NULL | Criteria and input snapshot used |
| evaluated_at | TIMESTAMPTZ | NOT NULL | Evaluation time |
| **Table: PlacementRecommendation** |  |  |  |
| recommendation_id | UUID | PK | Advisory recommendation identifier |
| evaluation_id | UUID | FK EligibilityEvaluation, NOT NULL | Source evaluation |
| field_id | UUID | FK AcademicField, NULL | Recommended Stage One field |
| engineering_option_id | UUID | FK EngineeringProgrammeOption, NULL | Recommended Stage Two option |
| explanation | TEXT | NOT NULL | Explanation of advisory output |
| created_at | TIMESTAMPTZ | NOT NULL | Creation time |
| **Table: PlacementDecision** |  |  |  |
| decision_id | UUID | PK | Official decision identifier |
| evaluation_id | UUID | FK EligibilityEvaluation, UNIQUE, NOT NULL | Evaluation reviewed |
| decided_by | UUID | FK User, NOT NULL | Authorized decision maker |
| field_id | UUID | FK AcademicField, NULL | Official Stage One field if applicable |
| engineering_option_id | UUID | FK EngineeringProgrammeOption, NULL | Official Stage Two option if applicable |
| decision_status | VARCHAR(30) | NOT NULL | Approved, not approved, or deferred for review (Figure 4.5) |
| decision_date | TIMESTAMPTZ | NOT NULL | Decision timestamp |
| official_reference | VARCHAR(120) | NULL | Institutional decision reference |

**Table 4.9: Data dictionary: administration**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: Notification** |  |  |  |
| notification_id | UUID | PK | Notification identifier |
| user_id | UUID | FK User, NOT NULL | Recipient |
| title | VARCHAR(140) | NOT NULL | Notification title |
| message | TEXT | NOT NULL | Notification content |
| notification_type | VARCHAR(40) | NOT NULL | Notification category |
| read_at | TIMESTAMPTZ | NULL | Read timestamp |
| created_at | TIMESTAMPTZ | NOT NULL | Creation timestamp |
| **Table: AuditLog** |  |  |  |
| audit_log_id | UUID | PK | Audit event identifier |
| actor_user_id | UUID | FK User, NULL | Acting user; null for system events |
| action | VARCHAR(100) | NOT NULL | Action performed |
| resource_type | VARCHAR(80) | NOT NULL | Type of affected record |
| resource_id | UUID | NULL | Identifier of affected record |
| occurred_at | TIMESTAMPTZ | NOT NULL | Event timestamp |
| context_summary | JSONB | NULL | Minimal non-secret event context |
| **Table: SystemConfiguration** |  |  |  |
| configuration_id | UUID | PK | Configuration identifier |
| configuration_key | VARCHAR(100) | UNIQUE, NOT NULL | Configuration setting name |
| configuration_value | TEXT | NOT NULL | Non-secret configuration value |
| updated_by | UUID | FK User, NULL | User updating the setting |
| updated_at | TIMESTAMPTZ | NOT NULL | Last update time |

### 4.4.3 Database Normalization

The database will be designed to reduce duplication and update anomalies. It satisfies the first three normal forms as follows:

- **First Normal Form (1NF):** Store one value per field and represent repeated registrations, assessments, preferences, and study-plan tasks as separate records.
- **Second Normal Form (2NF):** Ensure non-key attributes depend on the complete key. Junction records such as CurriculumCourse and UserRole represent relationships explicitly.
- **Third Normal Form (3NF):** Store department, programme, course, role, and policy descriptions in their own tables rather than repeating descriptive values in transactional records. For example, a student's department is not stored in the Student table because it is determined by the student's programme.

## 4.5 User Interface and Storyboard Design

**Wireframes and mockups.** The interface uses consistent navigation, labels, and status indicators for each role, works on desktop, tablet, and mobile screens, and separates official results from predictions. Figures 4.9 to 4.11 show the layouts of the landing page, student dashboard, and administrator control panel.

> **[Screenshot placeholder: insert the landing page screenshot here]**

**Figure 4.9: Landing page**

> **[Screenshot placeholder: insert the student dashboard screenshot here]**

**Figure 4.10: Student dashboard**

> **[Screenshot placeholder: insert the administrator control panel screenshot here]**

**Figure 4.11: Administrator control panel**

**User experience flow.** Figure 4.12 shows the navigation path from the landing page to each role's workspace. Figure 4.13 shows the screen transitions in the two-stage selection guidance.

```mermaid
flowchart TD
    L[Public landing page] --> A[Login]
    A --> V{Backend verifies credentials and role}
    V -->|Failed| A
    V -->|Student| S["Student workspace<br/>Dashboard, My Profile, Academic Records, Courses, Progress, Workload, Predictions, Advising, Study Plan, Selection Guidance, Reports, Notifications"]
    V -->|Lecturer or Instructor| T["Lecturer workspace<br/>Dashboard, Assigned Courses, Class Lists, Assessment Information, Permitted Results, Reports, Notifications"]
    V -->|Academic Advisor| D["Advisor workspace<br/>Dashboard, Advisees, Student Progress, Predictions, Workload, Advising Sessions, Recommendations, Reports, Notifications"]
    V -->|Department Head| H["Department workspace<br/>Department Dashboard, Academic Reports, Programme and Course Overview, Department-Level Monitoring"]
    V -->|System Administrator| M["Administration workspace<br/>User Accounts, Roles and Permissions, Academic Structure, Data Import, Reports, System Configuration, Audit Logs"]
    V -->|Placement Personnel| P["Placement workspace<br/>Placement Cycles, Field Catalogue, Engineering Options, Policy Versions, Eligibility Evaluations, Official Decisions, Reports"]
    S --> K[Every API request is checked again by Django permissions]
    T --> K
    D --> K
    H --> K
    M --> K
    P --> K
```

**Figure 4.12: Role-based application navigation flow**

```mermaid
flowchart TD
    A[Student opens Selection Guidance] --> B[Load active placement cycle]
    B --> C{Eligible for Stage One?}
    C -->|No| D[Explain unavailable or missing eligibility information]
    C -->|Yes| E[Display university-wide field catalogue]
    E --> F[Collect preferences and verified information]
    F --> G[Evaluate using verified Stage One policy]
    G --> H[Display advisory guidance and policy basis]
    H --> I{Recorded field selection is Pre-Engineering?}
    I -->|No| J[Selection guidance ends]
    I -->|Yes| K{Required to select a specific Engineering programme?}
    K -->|No| J
    K -->|Yes| L[Load approved Engineering programme options]
    L --> M[Evaluate using verified Stage Two policy]
    M --> N[Display Stage Two advisory guidance]
    J --> O[Authorized personnel record official decision separately]
    N --> O
```

**Figure 4.13: Selection guidance navigation flow**

# CHAPTER FIVE: CONCLUSION AND RECOMMENDATIONS

## 5.1 Conclusion

This project set out to design an integrated web-based platform that helps Hawassa University students and authorized personnel use academic information for timely decisions. Records alone do not show emerging difficulties, combined workload, or the basis of a field choice. The proposed AI-Powered Academic Intelligence & Student Performance Prediction System addresses this by joining verified academic records with rule-based checks, performance prediction, workload analysis, advising support, study planning, and staged selection guidance.

Unlike related projects that address prediction or advising separately, the design keeps these functions in one system while keeping predictions, recommendations, and official records clearly apart. The requirements, system models, three-tier architecture, security controls, database design, and role-based interfaces specified in this document give a consistent basis for implementation. Computer Science receives the advanced functions first, while Information Technology and Information Systems receive foundational services.

The value of the system depends on verified university rules, authorized academic data, and user acceptance. No prediction accuracy is claimed at this stage, and the preliminary questionnaire of 14 usable responses does not represent the whole university. With these conditions met, the system can support earlier and better-informed academic decisions while final authority remains with the university.

## 5.2 Recommendations

The following actions are recommended in order of importance:

- Obtain university approval for the access, processing, and storage of academic records.
- Verify grading rules, curricula, prerequisites, and placement policies with the responsible offices before they are configured.
- Consult students from all three departments, advisors, lecturers, and placement personnel to confirm the requirements.
- Prepare reliable historical data, and de-identify student records used for model development.
- Implement the system incrementally, starting with authentication, academic structures, and academic records.
- Evaluate the course-level and semester-level prediction models separately, using class-wise measures for categories and error measures for numeric targets.
- Keep advisors and authorized personnel responsible for decisions that need academic judgment.
- Test security, usability, and performance with representative users before deployment.
- Extend prediction and advanced analytics to Information Technology and Information Systems only after separate data and validation are available.

# REFERENCES

Alloug, I., Daoudi, M., & Oumaira, I. (2026). AI-based academic advising across the student lifecycle: A systematic literature review. *Information, 17*(4), 335. https://doi.org/10.3390/info17040335

Almalawi, A., Soh, B., Li, A., & Samra, H. (2024). Predictive models for educational purposes: A systematic review. *Big Data and Cognitive Computing, 8*(12), 187. https://doi.org/10.3390/bdcc8120187

Dambi Dollo University. (n.d.). *Admission and enrollment, undergraduate*. https://dadu.edu.et/pages/admission-enrollment-undergraduate

Diekuu, J.-B., Mekala, M. S., Abonie, U. S., Isaacs, J., & Elyan, E. (2025). Predicting student next-term performance in degree programs using AI-based approach: A case study from Ghana. *Cogent Education, 12*(1), 2481000. https://doi.org/10.1080/2331186X.2025.2481000

Ersozlu, Z., Taheri, S., & Koch, I. (2024). A review of machine learning methods used for educational data. *Education and Information Technologies, 29*, 22125–22145. https://doi.org/10.1007/s10639-024-12704-0

Getachew, F. (2020). *Academic performance prediction model for teacher's training colleges using machine learning approach* [Master's thesis, Hawassa University]. https://etd.hu.edu.et/handle/123456789/560

Getnet, B. (2013). *Application of case based recommender system to advise students in field of study selection at higher education in Ethiopia* [Master's thesis, Addis Ababa University]. https://etd.aau.edu.et/bitstreams/91cb9884-848a-4783-8988-ca082e7ae37a/download

Handabile, M., & Ngoma, K. (2026). A constraint-based academic timetable and conflict detection system for dynamic class rescheduling in a higher education context. *International Journal of Research and Innovation in Applied Science, 11*(6), 1465–1474. https://doi.org/10.51584/IJRIAS.2026.11060113

Hawassa University. (n.d.-a). *Registration rules*. https://www.hu.edu.et/registrar

Hawassa University. (n.d.-b). *Academic: Assessment and grading system*. https://hu.edu.et/index.php/academic

Hawassa University. (n.d.-c). *Office of the University Registrar*. https://hu.edu.et/index.php/libraryy

Hawassa University. (n.d.-d). *Registrar contact*. https://hu.edu.et/index.php/libraryy/contact

Hawassa University. (n.d.-e). *Vice President for Academic Affairs*. https://www.hu.edu.et/vp-for-academic-affairs

Hawassa University. (n.d.-f). *Official transcript service*. https://hu.edu.et/index.php/services/official-transcript

Mohamad, R. M. A., Haroun, H. M., & Osman, I. M. A. (2024). Academic advising at the Faculty of Medicine, University of Gezira during 2021–2022. *Cureus, 16*(2), e55267. https://doi.org/10.7759/cureus.55267

Mohammed, J., Ayde, A., & Bedaso, M. (2023). *Predicting undergraduate students' achievement in Ethiopian higher learning institutions by employing a machine learning approach*. Jimma University Institutional Repository. https://repository.ju.edu.et/handle/123456789/8136

Nemomsa, G., Sharma, D. P., & Mulugeta, A. (2020). Predictive modeling for student performance analytics through data mining techniques. *The IUP Journal of Computer Sciences*, January 2020. http://hdl.handle.net/123456789/1564

Tsegab, D. (2017). *Dialogue system for advising Ethiopian public universities students* [Master's thesis, Addis Ababa University]. https://etd.aau.edu.et/items/6147c7db-dcd2-4ad2-b80c-93b31c50d8ee

Wollo University. (n.d.). *Pre-Engineering and Allied Fields Coordinator Office, Kombolcha Institute of Technology*. https://wu.edu.et/kiot/?p=727

# APPENDIX

**Preliminary Student Questionnaire.** The online questionnaire was conducted from 11 to 13 December 2026 and is summarized in Section 1.7.

[Insert the full questionnaire form here.]
