**HAWASSA UNIVERSITY**

**INSTITUTE OF TECHNOLOGY**

**FACULTY OF INFORMATICS**

**DEPARTMENT OF COMPUTER SCIENCE**

**AI-POWERED ACADEMIC INTELLIGENCE & STUDENT PERFORMANCE PREDICTION SYSTEM**

A Final Project Documentation Submitted to the Department of Computer Science in Partial Fulfillment of the Requirements for the Degree of Bachelor of Science in Computer Science

**Prepared by**

| No. | Name | ID Number |
|---|---|---|
| 1 | Yohanan Tarekegn | [ID number] |
| 2 | Yonatan Belay | [ID number] |
| 3 | Slenat Gashaw | [ID number] |
| 4 | Samuel Mekonen | [ID number] |
| 5 | Samrawit Fikre | [ID number] |
| 6 | Yeabsira Gugsa | [ID number] |

**Advisor: Mr. Daniel T.**

**January 2027**

**Hawassa, Ethiopia**

---

# DECLARATION

We, the undersigned, declare that this final project documentation, entitled “AI-Powered Academic Intelligence & Student Performance Prediction System”, is our original work and has not been presented for a degree in this or any other university. All sources of material used in this document have been duly acknowledged.

| No. | Name | ID Number | Signature | Date |
|---|---|---|---|---|
| 1 | Yohanan Tarekegn | [ID number] |  |  |
| 2 | Yonatan Belay | [ID number] |  |  |
| 3 | Slenat Gashaw | [ID number] |  |  |
| 4 | Samuel Mekonen | [ID number] |  |  |
| 5 | Samrawit Fikre | [ID number] |  |  |
| 6 | Yeabsira Gugsa | [ID number] |  |  |

# APPROVAL SHEET

This is to certify that the final project documentation entitled “AI-Powered Academic Intelligence & Student Performance Prediction System”, prepared by the students named in the Declaration, has been submitted in partial fulfillment of the requirements for the Degree of Bachelor of Science in Computer Science at Hawassa University.

| Role | Name | Signature | Date |
|---|---|---|---|
| Advisor | Mr. Daniel T. |  |  |
| Examiner 1 |  |  |  |
| Examiner 2 |  |  |  |
| Project Coordinator |  |  |  |
| Department Head |  |  |  |

# ACKNOWLEDGEMENTS

We express our sincere gratitude to our advisor, Mr. Daniel T., for guidance and constructive feedback throughout this project.

We thank the Department of Computer Science, Faculty of Informatics, Institute of Technology, Hawassa University, and the final project coordinator for the documentation guideline and academic support.

We are also grateful to the students who took part in the preliminary questionnaire, whose responses helped us identify the initial needs addressed by the proposed system.

Finally, we thank our families and friends for their encouragement and support.

# ABSTRACT

Students at Hawassa University often learn that they are in academic difficulty only when final grades are released. Academic records also do not show circumstances such as illness or family responsibilities that may affect performance. This project presents the analysis and design of the AI-Powered Academic Intelligence & Student Performance Prediction System, a web-based platform in which students enter their own academic data and optional external factors and receive performance predictions, risk indicators, early warnings, and advice.

The system has five actors: the student, the AI model, the registrar, the lecturer, and the department head. The registrar provides the academic schedule and past entry points, department heads provide the curriculum, and lecturers review the prediction and advice history of their students in order to advise them in person. The AI model uses supervised machine learning, with classification for course-level risk, regression for semester grade point average, and explainable methods for the risk indicators. Its rule-based advice component turns these results into advice. The reviewed Ethiopian studies either predict performance or provide advice, and this project joins the two. Advice supports course decisions, the balance of difficult courses in a semester, study plans, the selection of a field by first-year students, and the selection of a department by Pre-Engineering students.

The project follows an iterative and incremental process model with object-oriented analysis and design. Requirements were informed by related research, published university sources, and a preliminary online questionnaire conducted from 11 to 13 December 2026 with 14 usable responses. The analysis produced 88 functional and 37 non-functional requirements and 20 use cases, together with sequence, activity, and class models. The design specifies a three-tier architecture using React, Django REST Framework, and Supabase managed PostgreSQL, with a separate Python service for the AI model, and includes the AI model design, security controls, a normalized database, and role-based interfaces.

Prediction initially covers Computer Science. Training depends on anonymous university records and an anonymous student survey that have not yet been collected; therefore, no model performance is claimed. Predictions and advice support students, and official academic and placement decisions remain with the university.

**Keywords:** academic advising, early warning, educational data mining, expert system, explainable artificial intelligence, field selection, student performance prediction, supervised machine learning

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
    - [4.1.1 AI Model Design](#411-ai-model-design)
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

- Table 1.1: Estimated project cost
- Table 1.2: Summary of preliminary questionnaire findings
- Table 1.3: Tools and technologies
- Table 1.4: Project schedule (Gantt chart)
- Table 1.5: Project milestones
- Table 2.1: Players of the existing system
- Table 3.1: Product functions and main capabilities
- Table 3.2: Feature availability by department
- Table 3.3: Use case description: Register Account
- Table 3.4: Use case description: Log in / Log out
- Table 3.5: Use case description: Enter Academic Data and External Factors
- Table 3.6: Use case description: Request Course-Level Prediction
- Table 3.7: Use case description: Request Semester-Level Prediction
- Table 3.8: Use case description: Generate Prediction and Risk Indicators
- Table 3.9: Use case description: Request Academic Advice
- Table 3.10: Use case description: Request Field Selection Advice
- Table 3.11: Use case description: Request Pre-Engineering Department Advice
- Table 3.12: Use case description: Generate Advice
- Table 3.13: Use case description: View Prediction and Advice History
- Table 3.14: Use case description: Monitor Academic Progress
- Table 3.15: Use case description: Request Workload Advice
- Table 3.16: Use case description: Request Study Plan Advice
- Table 3.17: Use case description: Manage Study Plan
- Table 3.18: Use case description: View Notifications
- Table 3.19: Use case description: Provide Academic Schedule
- Table 3.20: Use case description: Provide Past Entry Points
- Table 3.21: Use case description: View Student Prediction and Advice History
- Table 3.22: Use case description: Provide Curriculum
- Table 4.1: Components of the AI model
- Table 4.2: Machine-learning techniques and their role
- Table 4.3: Prediction tasks
- Table 4.4: Input features of the prediction component
- Table 4.5: Candidate algorithms
- Table 4.6: Examples of advice rules
- Table 4.7: Example of workload advice
- Table 4.8: Example of a match score
- Table 4.9: Example of an entry point estimate
- Table 4.10: User roles and permitted operations
- Table 4.11: Data dictionary: accounts and roles
- Table 4.12: Data dictionary: curriculum
- Table 4.13: Data dictionary: course offerings and academic schedule
- Table 4.14: Data dictionary: student-reported data
- Table 4.15: Data dictionary: prediction
- Table 4.16: Data dictionary: advice, workload, and study planning
- Table 4.17: Data dictionary: selection advice
- Table 4.18: Data dictionary: administration

# LIST OF FIGURES

- Figure 3.1: Use case diagram of the proposed system
- Figure 3.2: Account registration sequence diagram
- Figure 3.3: Login sequence diagram
- Figure 3.4: Performance prediction sequence diagram
- Figure 3.5: Academic advice sequence diagram
- Figure 3.6: Field and Pre-Engineering department selection advice sequence diagram
- Figure 3.7: Student prediction and advice history sequence diagram
- Figure 3.8: Academic progress sequence diagram
- Figure 3.9: Workload advice sequence diagram
- Figure 3.10: Study plan sequence diagram
- Figure 3.11: Notification sequence diagram
- Figure 3.12: Academic schedule publication sequence diagram
- Figure 3.13: Past entry points sequence diagram
- Figure 3.14: Student history review by lecturer sequence diagram
- Figure 3.15: Curriculum publication sequence diagram
- Figure 3.16: Registration and login activity diagram
- Figure 3.17: Performance prediction activity diagram
- Figure 3.18: Academic advice activity diagram
- Figure 3.19: Field and Pre-Engineering department selection advice activity diagram
- Figure 3.20: Study planning activity diagram
- Figure 3.21: Workload advice activity diagram
- Figure 3.22: Schedule and curriculum provision activity diagram
- Figure 3.23: Proposed system class diagram (Part 1 of 6: users and roles)
- Figure 3.23: Proposed system class diagram (Part 2 of 6: curriculum, course offerings, and academic schedule)
- Figure 3.23: Proposed system class diagram (Part 3 of 6: student-reported data)
- Figure 3.23: Proposed system class diagram (Part 4 of 6: prediction, risk indicators, and advice)
- Figure 3.23: Proposed system class diagram (Part 5 of 6: selection advice)
- Figure 3.23: Proposed system class diagram (Part 6 of 6: workload, study planning, and notifications)
- Figure 4.1: High-level system architecture
- Figure 4.2: Student course lifecycle
- Figure 4.3: Prediction request lifecycle
- Figure 4.4: Study-plan item lifecycle
- Figure 4.5: Selection-advice request lifecycle
- Figure 4.6: Architecture of the AI model
- Figure 4.7: AI model training, prediction, and advice workflow
- Figure 4.8: Planned deployment architecture
- Figure 4.9: Main object-oriented class model (Part 1 of 15: accounts and roles)
- Figure 4.9: Main object-oriented class model (Part 2 of 15: programmes and curriculum versions)
- Figure 4.9: Main object-oriented class model (Part 3 of 15: courses and prerequisites)
- Figure 4.9: Main object-oriented class model (Part 4 of 15: course offerings and academic schedule)
- Figure 4.9: Main object-oriented class model (Part 5 of 15: student courses and marks)
- Figure 4.9: Main object-oriented class model (Part 6 of 15: semester results and external factors)
- Figure 4.9: Main object-oriented class model (Part 7 of 15: prediction models)
- Figure 4.9: Main object-oriented class model (Part 8 of 15: prediction requests)
- Figure 4.9: Main object-oriented class model (Part 9 of 15: prediction results, risk indicators, and advice)
- Figure 4.9: Main object-oriented class model (Part 10 of 15: workload advice)
- Figure 4.9: Main object-oriented class model (Part 11 of 15: study plans)
- Figure 4.9: Main object-oriented class model (Part 12 of 15: selection requests)
- Figure 4.9: Main object-oriented class model (Part 13 of 15: selection options and entry points)
- Figure 4.9: Main object-oriented class model (Part 14 of 15: selection advice results)
- Figure 4.9: Main object-oriented class model (Part 15 of 15: administration)
- Figure 4.10: Conceptual entity relationship diagram (Part 1 of 15: accounts and roles)
- Figure 4.10: Conceptual entity relationship diagram (Part 2 of 15: programmes and curriculum versions)
- Figure 4.10: Conceptual entity relationship diagram (Part 3 of 15: courses and prerequisites)
- Figure 4.10: Conceptual entity relationship diagram (Part 4 of 15: course offerings and academic schedule)
- Figure 4.10: Conceptual entity relationship diagram (Part 5 of 15: student courses and marks)
- Figure 4.10: Conceptual entity relationship diagram (Part 6 of 15: semester results and external factors)
- Figure 4.10: Conceptual entity relationship diagram (Part 7 of 15: prediction models)
- Figure 4.10: Conceptual entity relationship diagram (Part 8 of 15: prediction requests)
- Figure 4.10: Conceptual entity relationship diagram (Part 9 of 15: prediction results, risk indicators, and advice)
- Figure 4.10: Conceptual entity relationship diagram (Part 10 of 15: workload advice)
- Figure 4.10: Conceptual entity relationship diagram (Part 11 of 15: study plans)
- Figure 4.10: Conceptual entity relationship diagram (Part 12 of 15: selection requests)
- Figure 4.10: Conceptual entity relationship diagram (Part 13 of 15: selection options and entry points)
- Figure 4.10: Conceptual entity relationship diagram (Part 14 of 15: selection advice results)
- Figure 4.10: Conceptual entity relationship diagram (Part 15 of 15: administration)
- Figure 4.11: Landing page
- Figure 4.12: Student dashboard
- Figure 4.13: Department head control panel
- Figure 4.14: Role-based application navigation flow
- Figure 4.15: Selection advice navigation flow

# LIST OF ABBREVIATIONS AND ACRONYMS

| Abbreviation | Meaning |
|---|---|
| AI | Artificial Intelligence |
| API | Application Programming Interface |
| CD | Continuous Deployment |
| CGPA | Cumulative Grade Point Average |
| CI | Continuous Integration |
| CPU | Central Processing Unit |
| CSRF | Cross-Site Request Forgery |
| CSS | Cascading Style Sheets |
| CS | Computer Science |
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
| MAE | Mean Absolute Error |
| NFR | Non-Functional Requirement |
| ORM | Object-Relational Mapping |
| PK | Primary Key |
| REST | Representational State Transfer |
| RMSE | Root Mean Squared Error |
| SHAP | SHapley Additive exPlanations |
| SQL | Structured Query Language |
| SUC | System Use Case |
| TLS | Transport Layer Security |
| UK | Unique Key |
| UML | Unified Modeling Language |
| XAI | Explainable Artificial Intelligence |

# CHAPTER ONE: INTRODUCTION

## 1.1 Background of the Study

Higher education institutions maintain academic information throughout a student's university experience, including profiles, programme and course registrations, assessment results, semester grades, cumulative grade point averages (CGPA), and curriculum requirements. These records document academic progress and provide a basis for advising, course planning, and institutional decisions.

Traditional academic information systems primarily store records and generate reports. Educational Data Mining (EDM) and Learning Analytics extend this use by examining educational data to identify patterns and support decisions. Machine-learning methods have been investigated for predicting academic outcomes and identifying students who may need support. Reviews identify previous academic performance, assessment results, and student engagement as commonly studied predictors, while emphasizing that model usefulness depends on data quality and context (Ersozlu et al., 2024; Almalawi et al., 2024).

Different academic-support tasks require different methods. Supervised machine learning can estimate a likely academic outcome from earlier examples; explainable methods can show which inputs influenced the estimate; rule-based expert systems can turn facts about a student into advice; and workload analysis can identify timetable conflicts and concentrated deadlines. Academic difficulty is also affected by circumstances outside the classroom, such as illness, family responsibilities, or financial pressure, which academic records do not show. A student who asks for support is the best source of this information.

Ethiopian research demonstrates that educational data analysis and technology-supported advising have already been studied locally. Getachew (2020) developed an academic performance prediction model, in a Hawassa University thesis, using data from Hawassa College of Teacher Education, while Tsegab (2017) developed a dialogue-based advising system for Ethiopian public universities. The present project builds on this research by designing an AI model that both predicts performance and advises the student in the context of Hawassa University.

The **AI-Powered Academic Intelligence & Student Performance Prediction System** is intended for Hawassa University, Institute of Technology, Faculty of Informatics. Its departmental scope covers Computer Science (CS), Information Technology (IT), and Information Systems (IS). Students enter their own academic data and may state external factors when they ask for a prediction or advice. The registrar provides the academic schedule and past entry points, department heads provide the curriculum, and lecturers can review the prediction and advice history of the students they teach in order to advise them in person.

The project also advises students at two selection points. A first-year student who must choose a field enters Grade 12 results, first-semester results, or both, together with interests, strengths, and weaknesses. A Pre-Engineering student who must choose a department enters second-semester results and, where relevant, first-semester results, with the same personal information. The advice supports the choice of the student and does not replace official placement.

The rest of this document is organized as follows. Chapter Two describes the existing system and introduces the proposed system. Chapter Three presents the system analysis, requirements, and system models. Chapter Four presents the system architecture and design. Chapter Five gives the conclusion and recommendations.

## 1.2 Problem Statement

**Current process and inefficiencies.** Students must choose fields, departments, and courses, manage semester workloads, and respond to academic difficulties, but grades, registrations, assessment results, and curriculum information may be held in different records or systems. Final grades describe completed outcomes and may not reveal emerging difficulties early enough for support, and credit hours alone do not show overlapping assignments, examinations, or repeated courses. In the preliminary student questionnaire (Section 1.7), 11 of 14 usable respondents reported academic difficulties at least sometimes, 13 of 14 sometimes or frequently struggled when assignments or exam preparation overlapped, and 5 had not received academic advice. These responses are preliminary and do not represent the whole university.

**Impact of the problem.** The problem affects students, who must make academic decisions with limited information, and lecturers, who may notice a difficulty only after a poor result and have little information with which to advise the student in person. Existing solutions do not fully solve it: traditional academic information systems mainly store records and generate reports, prediction models developed elsewhere need context-specific validation (Ersozlu et al., 2024; Almalawi et al., 2024), and Ethiopian studies have examined individual functions such as performance prediction (Getachew, 2020) and dialogue-based advising (Tsegab, 2017) rather than an integrated system.

**Research gap.** The Ethiopian studies reviewed for this project either predict student performance (Getachew, 2020; Nemomsa et al., 2020; Mohammed et al., 2023) or provide advice (Getnet, 2013; Tsegab, 2017). None of them was found to turn a prediction and its reasons into advice for the individual student. Mohammed et al. (2023) suggest an intelligent system that combines classification rules with a knowledge-based system as future work. External factors have also been used only in part. Getachew (2020) included background factors such as the education of parents and the financial situation of the family to predict performance, but circumstances that arise during a semester, such as illness, were not among the listed attributes. This project addresses this gap with an AI model that predicts performance, explains the reasons, and advises the student, and that considers external factors stated by the student.

**Proposed computer science solution.** This project addresses the need by designing a web-based platform in which students enter their academic data and optional external factors and receive support from an AI model. The AI model predicts performance with supervised machine learning, shows the risk indicators behind the prediction, and turns them into advice. The student is warned early where the risk is high. The AI model also analyzes the workload of a semester, suggests which courses to keep, drop, or add, suggests study plans, and gives field and department selection advice. Lecturers can review the history of their students before advising them in person. The platform complements existing university systems and does not replace official records or academic authority.

## 1.3 Objectives of the Project

### 1.3.1 General Objective

To design and implement an AI-powered web-based academic intelligence and student performance prediction system that predicts academic performance, explains the risk indicators, warns students early, and gives academic, field-selection, and Pre-Engineering department-selection advice at Hawassa University.

### 1.3.2 Specific Objectives

The specific objectives are to:

1. Review relevant research on educational data mining, performance prediction, explainable models, and technology-supported advising.
2. Investigate the academic information, advising, and selection practices relevant to the intended users.
3. Identify and model the functional and non-functional requirements of the students, registrar, lecturers, and department heads.
4. Design the system architecture, database, and role-based user interfaces.
5. Enable students to enter academic data and optional external factors securely.
6. Prepare anonymous training data and develop a classification model for course-level risk and a regression model for semester GPA using supervised machine learning.
7. Explain each prediction through risk indicators and raise an early warning when the estimated risk is high.
8. Develop the advice component of the AI model, which turns risk indicators, external factors, and curriculum rules into academic advice with reasons.
9. Provide, through the AI model, field-selection advice for first-year students and department-selection advice for Pre-Engineering students from their results, interests, strengths, and weaknesses.
10. Provide, through the AI model, workload advice that considers course difficulty, prerequisites, and credit limits, and study-plan advice, together with progress monitoring and notifications.
11. Enable the registrar to provide the academic schedule and department heads to provide the curriculum.
12. Enable lecturers to view the prediction and advice history of the students in their courses.
13. Implement and integrate the frontend, backend, database, and AI model.
14. Evaluate the prediction models with suitable measures, review the advice with lecturers, and perform unit, integration, system, security, and user acceptance testing.

## 1.4 Scope and Limitations

### 1.4.1 Scope

The project covers a responsive web application for the following users and functions.

**A. Users:** Students, the registrar, lecturers, and department heads use the web application. The AI model is a separate service that the application calls.

**B. Student data:** Students enter their courses, assessment marks, grades, and deadlines, select ranges for study hours and attendance, and may state external factors by category with one level of effect. These data are student-reported and are not official university records.

**C. Prediction and advice:** The AI model classifies the risk in a course, estimates the semester GPA, gives the risk indicators, and turns them into academic advice with reasons. The system raises early warnings. Prediction is initially limited to CS because a model for IT or IS needs separate data and evaluation.

**D. Selection advice:** The AI model advises first-year students on fields from Grade 12 results, first-semester results, or both, and advises Pre-Engineering students on departments from second-semester results and, where relevant, first-semester results. Interests, strengths, and weaknesses are considered in both cases. The advice also shows an entry point estimate based on earlier years.

**E. Workload and study plans:** The AI model analyzes the courses of a semester by credit hours, difficulty labels, deadlines, and schedule. It suggests which courses to keep, drop, or add, considering prerequisites, and suggests study plans. Students also have progress monitoring, prediction and advice history, and notifications.

**F. Staff functions:** The registrar provides semester dates with the add and drop period, the class timetable with the lecturer of each section, and the examination timetable. Department heads provide the curriculum with difficulty labels. Lecturers view the course-level prediction and advice history of students in their own courses.

**G. Platform:** The project covers a browser-based web application hosted on Vercel, Render, and Supabase. Native Android and iOS applications are outside the scope.

### 1.4.2 Limitations

The project is subject to these limitations:

1. **Student-reported data:** The system cannot confirm that the marks, grades, and external factors entered by students are correct or complete.
2. **Training data:** The model depends on access to enough anonymous academic data and survey responses. Without them, real predictive performance cannot be claimed and prediction remains unavailable.
3. **External factors:** University records are not expected to contain external factors. The model can learn from them only if the anonymous survey gives enough responses; otherwise, they are used only in the advice.
4. **Departmental coverage:** Prediction initially covers CS only. IT and IS students receive advice without a prediction.
5. **Selection advice:** The advice depends on published field and department information and on past entry points, which may not repeat, and does not determine or guarantee placement.
6. **Decision authority:** The system cannot change grades, add or drop courses, approve exceptions, or make binding academic decisions.
7. **Institutional integration:** The system is not connected to existing university systems.
8. **Professional support:** The system does not diagnose or treat health or personal problems. It can only suggest that a student speak with a responsible person.
9. **Project resources:** Time, stakeholder access, computing resources, and team capacity may limit functionality and evaluation.
10. **Excluded services:** Financial aid, health records, accommodation, library circulation, payroll, and unrelated administrative functions are excluded.
11. **No guaranteed outcomes and no lecturer ranking:** Predictions and advice do not guarantee grades, and the system does not rank or blame lecturers.

Any material scope change will be documented and agreed with the supervisor.

## 1.5 Significance of the Project

The proposed system may benefit the following stakeholders:

- **Students:** An early estimate of course risk and semester GPA, the reasons behind it, and advice that considers both academic results and personal circumstances. They also receive advice on balancing difficult courses in a semester, on study plans, and on the choice of a field or department.
- **Lecturers and instructors:** The prediction and advice history of students in their courses, which may help them prepare advice given in person.
- **Department heads:** One place to publish the curriculum and difficulty labels, so that advice is based on the current rules.
- **Registrar:** One published academic schedule that students can use for planning.
- **The university:** A design foundation for early-warning support and student guidance.
- **Academic community and future researchers and developers:** A documented reference for context-specific work on performance prediction, explainable models, and student advice.

These benefits are expected rather than measured. The project does not claim quantified time or cost savings; any efficiency gains will be assessed through testing and user feedback.

## 1.6 Feasibility of the Project

**Technical feasibility.** The proposed system is technically feasible using established web and data technologies. React will provide the frontend; Python, Django, and Django REST Framework will provide the backend and APIs; a separate Python service will run the AI model; and Supabase will provide managed PostgreSQL storage. pandas, NumPy, and scikit-learn will support data preparation and model training, and SHAP will support the explanation of results. The advice component uses rules written in Python and needs no training data. The tools are summarized in Section 1.7.

The principal technical risks are the amount and quality of the training data and the correctness of student-reported data. An early data request, an anonymous survey, input validation, and staged development will help manage these risks. The functions that do not need a trained model can be completed independently.

**Economic feasibility.** The proposed system is expected to be economically feasible for a final-year project because its planned software stack consists primarily of open-source technologies. Development can be carried out using available computers and free development tools. The practical costs are internet access, printing, and binding.

The estimated cost of the project is 3,000 ETB, as shown below.

**Table 1.1: Estimated project cost**

| No. | Cost item | Basis for estimation | Estimated cost (ETB) |
|---:|---|---|---:|
| 1 | Internet and communication | Data collection, research, development, and collaboration | 2,000 |
| 2 | Transportation | No transport cost is expected | 0 |
| 3 | Printing and photocopying | Questionnaires, draft reports, and final documentation | 900 |
| 4 | Binding | Required printed copies of the final documentation | 100 |
| 5 | Hosting and deployment | Free plans of the hosting platforms | 0 |
| 6 | Contingency | No separate allowance is planned | 0 |
|  | **Total** | **Sum of the items above** | **3,000** |

No commercial software license is assumed in the proposed stack. Existing computers and university infrastructure will be used where available.

**Operational feasibility.** The system is operationally feasible because each user has a small and clear task. Students enter data and receive predictions and advice; the registrar publishes a schedule a few times each semester; department heads publish the curriculum; and lecturers read the history of their students. Successful use depends on students entering correct data and on the cooperation of the registrar and departments. Clear explanations, privacy controls, and user guidance will support responsible operation.

**Schedule feasibility.** The project can be developed within the academic project period through an iterative process covering requirements investigation, analysis and design, implementation, testing, and documentation. The indicative 16-week plan is shown as a Gantt chart in Section 1.7 and will be adjusted to the university calendar, supervisor feedback, and availability of data.

## 1.7 Methodology and Work Plan

**Software process model.** The project will follow an iterative and incremental software development model, supported by object-oriented analysis and design. This model is selected for the following reasons:

- The system contains several related modules, which can be developed and reviewed one increment at a time.
- Requirements may need refinement after discussions with students and university personnel. The preliminary questionnaire did not include Information Systems students or academic staff, and interviews and document analysis are still to be carried out. A sequential plan-driven model such as Waterfall assumes that requirements are fixed before design begins, which would make later corrections more costly.
- The prediction function depends on the availability of training data (Section 1.4.2). Iterations allow dependent modules to be adjusted without stopping the rest of the work.
- Each iteration produces a reviewable part of the system that can be checked with the supervisor and stakeholders.

Analysis will use functional and non-functional requirements and use case, sequence, activity, and class models; design will cover the architecture, AI model, database, and role-based interfaces. Implementation will proceed in increments: accounts and roles, curriculum, and academic schedule first; then student data entry and progress monitoring; then selection advice; then workload analysis, study planning, and academic advice; then the AI model where adequate data exist; and finally the lecturer history and notifications. Each increment will be checked through unit, integration, system, security, and user acceptance testing. Deployment depends on the required approvals.

**AI approach.** The AI model has a prediction component and an advice component. The prediction component uses supervised learning, in which a model learns from earlier examples whose results are known. Course-level risk is a classification task and semester GPA is a regression task. The work follows these steps: collect anonymous data, clean and prepare the data, define the input features and prediction point, train candidate algorithms, compare them on data not used for training, select and approve a version, and explain its results with risk indicators. The advice component is a rule-based expert system that uses these risk indicators with the curriculum and the information of the student. Its rules will be collected from published regulations and reviewed with lecturers. The details are given in Section 4.1.1.

**Training data collection.** Two sources are planned. First, anonymous academic records will be requested from the university, containing a random code, course, credit hours, semester, assessment marks, final grade, semester GPA, and repeat status. Second, an anonymous survey will ask students about a course they have completed: the ten inputs of Section 4.1.1, such as their marks during the semester, CGPA, attempt number, busiest week, study hours, attendance, and external factors level, and their final grade. The two sources will not be linked to a person. No training data have been collected yet.

**Data collection methods.** Primary and secondary data are used to understand current practices and identify requirements.

- **Questionnaire:** An online student questionnaire examined academic challenges, workload, advising, study planning, and expected system functions. An initial response set was analyzed descriptively; its limitations are stated below.
- **Interviews:** Semi-structured interviews with lecturers, department heads, and the registrar will examine advising practice, curriculum information, and the academic schedule.
- **Document analysis:** Approved curricula, course descriptions, prerequisites, regulations, and published field and department information will be reviewed to identify data and rule requirements.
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
| Model explanation | SHAP |
| AI model service | FastAPI (Python) |
| Visualization | Chart.js |
| Code editor/IDE | A suitable Python and JavaScript development editor |
| Version control | Git and GitHub |
| Modeling tools | diagrams.net and UML-compatible modeling tools |
| Testing tools | Django test framework and suitable frontend testing tools |
| Frontend hosting | Vercel |
| Backend and AI model hosting | Render |

**Schedule and milestones.** The indicative 16-week plan is shown below as a chart (columns 1–16 are weeks) and as a list of milestones. Both are plans, to be adjusted to the university calendar, supervisor feedback, and data availability.

**Table 1.4: Project schedule (Gantt chart)**

| No. | Activity | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 | W13 | W14 | W15 | W16 |
|---:|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | Review literature, project guidelines, and existing systems | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2 | Prepare questionnaires and interview guides; collect requirements |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 3 | Analyze current processes, curriculum, and selection information; request anonymous data |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |  |
| 4 | Specify functional and non-functional requirements |  |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |
| 5 | Design architecture, AI model, database, UML models, and interface prototypes |  |  |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |
| 6 | Implement accounts and roles, curriculum, and academic schedule |  |  |  |  |  |  | ■ | ■ |  |  |  |  |  |  |  |  |
| 7 | Implement student data entry and progress monitoring |  |  |  |  |  |  |  | ■ | ■ |  |  |  |  |  |  |  |
| 8 | Conduct the anonymous survey and prepare the training data |  |  |  |  |  |  | ■ | ■ | ■ | ■ |  |  |  |  |  |  |
| 9 | Implement field and Pre-Engineering department selection advice |  |  |  |  |  |  |  |  | ■ | ■ |  |  |  |  |  |  |
| 10 | Implement workload analysis, study planning, and academic advice |  |  |  |  |  |  |  |  |  | ■ | ■ | ■ |  |  |  |  |
| 11 | Train, evaluate, and explain the AI models (subject to data availability) |  |  |  |  |  |  |  |  |  |  | ■ | ■ | ■ |  |  |  |
| 12 | Integrate the AI model; implement history and notifications |  |  |  |  |  |  |  |  |  |  |  |  | ■ | ■ |  |  |
| 13 | Conduct testing, collect user feedback, and refine the system |  |  |  |  |  |  |  |  |  |  |  |  |  | ■ | ■ |  |
| 14 | Finalize documentation, deployment preparation, and presentation |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ■ |

**Table 1.5: Project milestones**

| No. | Milestone | Target week |
|---:|---|---|
| 1 | Requirements specified | End of Week 5 |
| 2 | System design completed (architecture, AI model, database, UML models, interface prototypes) | End of Week 6 |
| 3 | Accounts, curriculum, academic schedule, student data entry, and progress monitoring implemented | End of Week 9 |
| 4 | Training data prepared and selection advice implemented | End of Week 10 |
| 5 | Workload analysis, study planning, and academic advice implemented | End of Week 12 |
| 6 | AI models trained and evaluated, subject to data availability | End of Week 13 |
| 7 | AI model integrated; history and notifications implemented | End of Week 14 |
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

**University-wide field selection and Pre-Engineering programme selection.** Eligible students take part in a university-wide field-selection process (Stage One). Students who select Pre-Engineering must later choose a specific Engineering programme (Stage Two). The applicable fields, programme options, eligibility rules, and timing must be verified against current university policy. Published information from other Ethiopian universities shows similar arrangements: Dambi Dollo University places students in programmes after a one-year freshman course according to their examination results (Dambi Dollo University, n.d.), and Wollo University coordinates first-year pre-engineering students until their placement in departments (Wollo University, n.d.). These are examples only; the actual procedure at Hawassa University must be confirmed from current university information.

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
- **Unrecorded circumstances:** Academic records do not show circumstances such as illness or family responsibilities that may affect performance.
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

The **AI-Powered Academic Intelligence & Student Performance Prediction System** is a web-based platform intended to help students monitor progress, identify possible difficulties, plan studies, and make informed academic decisions. Lecturers will be able to review relevant history before advising their students in person.

Related work shows that the individual components are feasible. Student performance has been predicted from academic records in Ethiopia (Nemomsa et al., 2020; Getachew, 2020; Mohammed et al., 2023) and Ghana (Diekuu et al., 2025); a dialogue system has been developed for advising Ethiopian university students (Tsegab, 2017); case-based recommendation has been applied to field-of-study selection (Getnet, 2013); AI-based advising has been reviewed by Alloug et al. (2026); and constraint checking has been used to detect timetable conflicts (Handabile & Ngoma, 2026). These studies use different populations and targets, so their results cannot be assumed to transfer to Hawassa University. The reviewed Ethiopian studies either predict performance or provide advice, and none was found to turn a prediction and its reasons into advice for the individual student (Section 1.2). The proposed system fills this gap with an AI model that does both, and answers the issues in Section 2.5 as follows:

- **Student performance prediction:** A supervised model classifies the risk in a course and estimates the semester GPA from data entered by the student. It is initially limited to Computer Science.
- **Early warning and risk indicators:** The student is warned when the estimated risk is high and sees the main reasons, so that action can be taken during the semester.
- **Academic advice:** The AI model turns the risk indicators, the published curriculum, and any external factors that the student states into advice, and explains its reasons.
- **Support for advice in person:** Lecturers can review the course-level prediction and advice history of their students before speaking with them.
- **Workload and study-plan advice:** The AI model combines courses, difficulty labels, prerequisites, deadlines, and the published schedule to suggest which courses to keep, drop, or add and to suggest an editable study plan.
- **Selection advice:** The AI model advises first-year students on fields, and Pre-Engineering students on departments, from their results, interests, strengths, and weaknesses.

The system has four groups of users. Students enter their data and use the services; the registrar provides the academic schedule and past entry points; department heads provide the curriculum; and lecturers view the history of their students. A separate AI model produces the predictions and the advice. Predictions and advice support the student, while official academic and placement decisions remain with the university.

# CHAPTER THREE: SYSTEM ANALYSIS AND REQUIREMENTS ENGINEERING

## 3.1 Introduction

This chapter defines the requirements and system models for the **AI-Powered Academic Intelligence & Student Performance Prediction System** at Hawassa University. Students enter their own academic data and optional external factors, and the AI model returns predictions, risk indicators, and advice. The registrar provides the academic schedule and past entry points, department heads provide the curriculum, and lecturers review the prediction and advice history of the students they teach. Prediction initially focuses on Computer Science (CS), while Information Technology (IT) and Information Systems (IS) receive all other functions, including advice, workload analysis, and study plans. A separate function advises first-year students on field selection and Pre-Engineering students on department selection.

### 3.1.1 Purpose

This chapter establishes the system's expected services, users, constraints, assumptions, dependencies, quality requirements, and behavioural and structural models. It provides a basis for design, implementation, and testing.

Requirements were informed by a preliminary online student questionnaire conducted from 11 to 13 December 2026 (Section 1.7), related studies, published university information, and the guidance of the project advisor. The questionnaire findings are preliminary and are not representative of all target users. Curriculum rules, field and department information, and privacy requirements must also be verified with the responsible offices.

## 3.2 Functional Requirements

Functional requirements describe the services that the proposed system must provide. They are grouped by module. In each group, the system shall:

**Account and Access Management**

- **FR-01:** Allow students to register an account with their name, student number, email address, study stage, and programme where one applies.
- **FR-02:** Verify the email address of a student before activating the account.
- **FR-03:** Inform students, before registration is completed, which of their information lecturers can see, and record their acceptance.
- **FR-04:** Allow students, registrars, lecturers, and department heads to log in and log out securely.
- **FR-05:** Restrict each user to the functions and records permitted by the user's role.
- **FR-06:** Provide a time-limited password-reset link through the registered email address.
- **FR-07:** Use staff accounts created and verified by the project team during system setup.
- **FR-08:** Record important account, schedule, curriculum, and access activities for auditing.

**Student Data Entry**

- **FR-09:** Allow students to add the courses they are taking or have completed, selected from the published curriculum and course offerings.
- **FR-10:** Allow students to enter assessment types, weights, marks, and deadlines for each course.
- **FR-11:** Allow students to enter final grades, semester grade point average (GPA), and cumulative grade point average (CGPA) for completed semesters.
- **FR-12:** Allow students to select a range for their weekly study hours and class attendance in each course.
- **FR-13:** Allow students to state optional external factors by ticking one or more categories (illness, family, financial, work, housing, internet or power, or other) and selecting one overall level of effect from 0 to 3, without asking for details.
- **FR-14:** Hide external factors from lecturers unless the student chooses to share them.
- **FR-15:** Check entered marks, grades, and dates for valid ranges, missing values, and duplicates.
- **FR-16:** Allow students to correct or delete the information they entered.
- **FR-17:** Label all information entered by students as student-reported and distinguish it from official university records.

**Performance Prediction**

- **FR-18:** Allow eligible Computer Science students to request a course-level prediction for a course they are taking.
- **FR-19:** Allow eligible Computer Science students to request a semester-level prediction for the current semester.
- **FR-20:** Calculate from the stored data of the student the share of marks, the attempt number of the course, the total credit hours, and the busiest week, and let the student confirm the attempt number.
- **FR-21:** Check that the required input data are present and valid before the AI model is called.
- **FR-22:** Send the validated input to the AI model and receive the prediction with its risk indicators.
- **FR-23:** Classify a course-level prediction as at risk or not at risk and give the estimated probability.
- **FR-24:** Estimate the semester GPA as a number for a semester-level prediction.
- **FR-25:** Show the main risk indicators that raised or lowered the result in understandable words.
- **FR-26:** Use external factors in a prediction only when the approved model was trained and evaluated with them.
- **FR-27:** Raise an early warning when the estimated risk reaches the approved threshold.
- **FR-28:** Store each prediction with its date, input values, and model version.
- **FR-29:** Label every prediction as an estimate and not as a grade.
- **FR-30:** Explain why a prediction cannot be made when data are missing, the model is unavailable, or the department is outside the prediction scope.

**AI Model Management**

- **FR-31:** Maintain separate model versions and evaluation results for the course-level and semester-level tasks.
- **FR-32:** Evaluate the classification model with precision, recall, F1-score, and a confusion matrix, and the regression model with mean absolute error (MAE) and root mean squared error (RMSE).
- **FR-33:** Exclude from the model input any information recorded after the prediction point, to prevent data leakage.
- **FR-34:** Use only model versions approved after evaluation.
- **FR-35:** Maintain versions of the advice rules, and record the model version of each prediction and the rule version of each piece of advice.

**Academic Advice**

- **FR-36:** Allow students to request advice on a course at risk, course choice, or repeated courses.
- **FR-37:** Send the student-reported data, the curriculum rules, and the risk indicators of the latest prediction, where one exists, to the AI model and receive advice with its reasons.
- **FR-38:** Generate advice that turns the risk indicators into actions the student can take.
- **FR-39:** Check prerequisites and outstanding courses using the published curriculum.
- **FR-40:** Consider the external factors stated by the student when advice is generated.
- **FR-41:** Explain the reasons and rules on which each piece of advice is based.
- **FR-42:** Advise the student to speak with the course lecturer or another responsible person when a case is serious, unclear, or not covered by a verified rule.
- **FR-43:** Store each piece of advice in the student's history.

**Field and Pre-Engineering Department Selection Advice**

- **FR-44:** Allow first-year students to request field-selection advice by entering their Grade 12 results, first-semester results, or both.
- **FR-45:** Allow students who chose or belong to Pre-Engineering to request department-selection advice by entering their second-semester results and, where relevant, their first-semester results.
- **FR-46:** Collect the interests, strengths, and weaknesses of the student for each request.
- **FR-47:** Exclude fields that are not open to the stream of the student.
- **FR-48:** Calculate, through the AI model, a match score for each available field or Pre-Engineering department from the results, interests, strengths, and weaknesses of the student with configurable weights.
- **FR-49:** Estimate the entry point range of the current year from at least three past entry points measured in the same way, and show whether the student is above, within, or below the range.
- **FR-50:** Show the past entry points without an estimate when fewer than three comparable years are available.
- **FR-51:** Present the most suitable options in order, with the match score and entry point result shown separately and with the reasons for and against each option.
- **FR-52:** Use field and department information loaded from published university sources during system setup, and show the source.
- **FR-53:** State that the advice is not a placement decision and does not guarantee admission.
- **FR-54:** Inform the student when the available information is not enough to give advice.

**Prediction and Advice History**

- **FR-55:** Allow students to view their own previous predictions, course advice, and selection advice.
- **FR-56:** Allow lecturers to view the course-level prediction and advice history of students in the sections listed under their names, to prepare advice given in person.
- **FR-57:** Prevent lecturers from viewing predictions, advice, or results that belong to other courses.
- **FR-58:** Allow lecturers to search and filter the history by course, section, student, and risk result.
- **FR-59:** Record each access of a lecturer to a student's history.

**Progress, Workload, and Study Planning**

- **FR-60:** Show completed, failed, repeated, and outstanding courses and the GPA trend of the student.
- **FR-61:** Allow students to download a summary of their own progress.
- **FR-62:** Send the courses, credit hours, difficulty labels, deadlines, and published schedule of the student to the AI model and receive a workload analysis with advice.
- **FR-63:** Show overlaps between classes, overlaps between examinations, and periods in which several deadlines or examinations fall close together.
- **FR-64:** Identify semesters in which too many difficult courses are taken together.
- **FR-65:** Advise, through the AI model, which courses to keep, which course to drop and take later, and which easier course to add in its place, with the reasons.
- **FR-66:** Suggest as a replacement only a course that is offered in the same semester, whose prerequisites the student has passed, and that keeps the total credit hours within the allowed limits.
- **FR-67:** Warn the student when dropping a course would delay later courses that require it.
- **FR-68:** Suggest course changes only while the add and drop period is open, and otherwise advise on study time.
- **FR-69:** State that courses are added and dropped only through the registration procedure of the university.
- **FR-70:** Allow students to enter study tasks and available study times and to request study-plan advice.
- **FR-71:** Provide, through the AI model, a suggested study plan based on the available time, resting time, deadlines, difficulty labels, and courses at risk.
- **FR-72:** Allow students to edit the study plan and mark tasks as completed or deferred.

**Academic Schedule**

- **FR-73:** Allow the registrar to enter or upload semester dates, including the add and drop period, the class timetable with the lecturer of each course and section, and the examination timetable.
- **FR-74:** Check the schedule for missing values, wrong dates, and room or section conflicts before it is published.
- **FR-75:** Allow the registrar to publish and update the academic schedule.
- **FR-76:** Create the course offerings of a semester from the published class timetable and give each lecturer access only to the sections listed under the lecturer's name.
- **FR-77:** Use only the published schedule in workload analysis, study planning, and reminders.

**Past Entry Points**

- **FR-78:** Allow the registrar to enter or upload the past entry points of each field and Pre-Engineering department by year.
- **FR-79:** Store with each entry point the maximum possible points and the way in which it was measured.
- **FR-80:** Check entry points for missing values, duplicate years, and values outside the valid range.

**Curriculum**

- **FR-81:** Allow department heads to enter or upload the programmes, courses, credit hours, and prerequisites of their own department.
- **FR-82:** Maintain curriculum versions so that students remain linked to the version that applies to them.
- **FR-83:** Allow department heads to label each course as easy, medium, or hard.
- **FR-84:** Prevent a course from being its own direct or indirect prerequisite.
- **FR-85:** Allow department heads to publish a curriculum version after it has been checked.
- **FR-86:** Prevent department heads from viewing the predictions, advice, or external factors of individual students.

**Notifications**

- **FR-87:** Notify students about early warnings, new advice, schedule changes, and study-plan reminders.
- **FR-88:** Allow students to view notifications and mark them as read.

Predictions are learned from data, while advice is generated from rules; both are produced by the AI model. The input features, prediction point, and risk threshold of the AI model will be fixed after the training data have been examined (Section 4.1.1).

## 3.3 Product Functions

The product functions summarize the services defined in the functional requirements.

**Table 3.1: Product functions and main capabilities**

| Product function | Main capability |
|---|---|
| Account and access management | Register students, verify users, and open the workspace of each role. |
| Student data entry | Record courses, marks, grades, deadlines, study hours, attendance, and optional external factors. |
| Performance prediction | Classify course risk and estimate the semester GPA through the AI model. |
| Risk indicators and early warning | Explain the main reasons for a result and warn the student when the risk is high. |
| Academic advice | Turn risk indicators, student data, and curriculum rules into advice with reasons through the AI model. |
| Selection advice | Show, through the AI model, the match and estimated entry level of fields and of departments under Pre-Engineering from past entry points and results, interests, strengths, and weaknesses. |
| Prediction and advice history | Show students their own history and lecturers the history of students in their courses. |
| Progress monitoring | Show completed, failed, repeated, and outstanding courses and the GPA trend. |
| Workload analysis | Analyze credit load, course difficulty, conflicts, and deadlines through the AI model, and advise which courses to keep, drop, or add. |
| Study planning | Suggest a study plan through the AI model and let the student edit and follow it. |
| Academic schedule | Let the registrar publish semester dates and timetables, which also link lecturers to their courses. |
| Past entry points | Let the registrar provide the entry points of earlier years. |
| Curriculum | Let department heads publish curricula with difficulty labels and prerequisites. |
| Notifications | Deliver warnings, advice, schedule changes, and reminders to students. |

**Table 3.2: Feature availability by department**

| Product function | CS | IT | IS |
|---|---|---|---|
| Student data entry, history, and progress monitoring | Yes | Yes | Yes |
| Academic advice | Yes | Yes, from data and curriculum rules without a prediction | Yes, from data and curriculum rules without a prediction |
| Workload analysis and advice | Yes | Yes | Yes |
| Performance prediction, risk indicators, and early warning | Yes, after a model is approved | Not initially enabled | Not initially enabled |
| Study planning | Yes | Yes | Yes |

All departments use one application and database. Field-selection advice is available to first-year students, and department-selection advice to Pre-Engineering students, whatever faculty they later join.

## 3.4 Principal Actors

An actor is a user or external system that interacts with the application.

- **Student:** Registers an account, enters academic data and optional external factors, and requests predictions and advice on courses, workload, study plans, and field or department selection. The student also views the prediction and advice history, monitors progress, manages the study plan, and reads notifications. The student is the source of the data used for these requests.
- **AI Model:** A separate service that receives validated input from the system. Its prediction component classifies course risk or estimates the semester GPA and returns the risk indicators that explain the result. Its advice component turns the risk indicators, student data, and rules into academic advice, analyzes the workload and suggests course changes, suggests study plans, and compares fields and departments for selection advice. It is shown as a system actor because it runs outside the main application.
- **Registrar:** Provides the academic schedule: semester dates with the add and drop period, class timetable with the lecturer of each course and section, and examination timetable. The registrar also provides the past entry points of fields and Pre-Engineering departments.
- **Lecturer / Instructor:** Views the course-level prediction and advice history of students in the lecturer's own courses in order to advise them in person.
- **Department Head:** Provides the curriculum of the department and labels the difficulty of its courses. The department head does not see the predictions or advice of individual students.

Staff accounts and the information on fields and Pre-Engineering departments are loaded by the project team during system setup. This is a technical task and not a function of an actor.

## 3.5 General Constraints

The system is subject to the following constraints:

- **Student-Reported Data:** Predictions, advice, and progress depend on what the student enters. The system checks the format of entries but cannot confirm that they match official records.
- **Institutional Academic Rules:** Curricula, prerequisites, and grading rules must come from current approved university sources. Missing rules must not be inferred.
- **Training Data Availability:** The AI model needs enough earlier examples with known final results. Without them, no model is approved and prediction remains unavailable.
- **External Factors:** The model can use a factor only if it was present in the training data. Otherwise, factors are used only when advice is generated.
- **Department Scope:** Prediction initially covers CS. Extension to IT or IS requires separate data and evaluation.
- **Privacy and Confidentiality:** Statements about illness, family, or finances are sensitive. They are optional, limited to categories and one level of effect, and hidden from staff unless the student shares them.
- **Machine-Learning Limitations:** A prediction is an estimate and may be wrong. A risk indicator shows an association in the data and not a proven cause.
- **Advice Rules:** Advice is generated from rules reviewed by people. It is not learned from data, because no examples of earlier advice and its results are available.
- **Course Changes:** The system only suggests course changes. The student adds or drops a course through the registration procedure of the university, within its period and credit limits.
- **Difficulty Labels:** The labels are the judgment of the department and may not match the experience of every student.
- **Entry Points:** An entry point estimate is based on a few earlier years. The real value depends on the places and applicants of the year and may fall outside the range.
- **Selection Advice:** The advice does not determine placement and depends on the currency of the published field and department information.
- **Technology and Infrastructure:** The planned technologies are React, Django with Django REST Framework, a separate Python service for the AI model, and Supabase managed PostgreSQL, with hosting planned on Vercel and Render.
- **Internet Availability:** Users need network access to the web application.
- **Time and Resource Limitations:** Development and evaluation must fit the available project period, team capacity, and computing resources.
- **Human Academic Authority:** The system cannot change official grades, approve exceptions, or make placement decisions.

## 3.6 Assumptions and Dependencies

The design relies on the following conditions, which must be verified during requirements validation and implementation. If a dependency is unavailable, the affected function will be limited and the limitation documented.

**Assumptions**

1. Students enter their marks and results honestly because the predictions and advice are for their own benefit.
2. Students know their assessment marks before the final examination.
3. Lecturers use the history to support students and not to grade them.
4. Department heads can provide the current curriculum, credit hours, prerequisites, and difficulty labels.
5. The registrar can provide the academic schedule before or early in the semester, and the class timetable names the lecturer of each course and section.
6. The registrar can provide the past entry points of at least three years.
7. Published information is sufficient to describe the available fields and Pre-Engineering departments.
8. Users can access the application through supported web browsers.

**Dependencies**

- **Training data:** Anonymous academic records requested from the university and an anonymous survey of students who have completed the courses.
- **Curriculum information:** Course codes, credit hours, programme structures, prerequisites, and curriculum versions.
- **Academic schedule:** Semester dates, the add and drop period, class timetable, and examination timetable.
- **Past entry points:** Entry points by year, with the way in which they were measured.
- **Field and department information:** Published descriptions and criteria of the fields and Pre-Engineering departments.
- **Institutional approval:** Permission and, where applicable, ethical approval for using student data.
- **Development and hosting services:** React, Django, Django REST Framework, scikit-learn, Supabase, Vercel, and Render.

## 3.7 Non-Functional Requirements

Non-functional requirements describe the quality and operating conditions of the system.

**Usability**

- **NFR-01:** The system shall provide a clear and consistent interface with menus that match the role of the user.
- **NFR-02:** The system shall show understandable messages when input is invalid or an operation fails.
- **NFR-03:** The system shall visually distinguish student-reported results from estimates on every page.
- **NFR-04:** The interface shall be usable on common desktop, tablet, and mobile screen sizes.
- **NFR-05:** Forms for entering marks and external factors shall state which fields are optional.

**Performance**

- **NFR-06:** Ordinary pages shall load within a reasonable time under the expected project workload.
- **NFR-07:** A prediction shall normally be returned while the student waits, and progress shall be shown if it takes longer.
- **NFR-08:** History, schedule, and curriculum lists shall be retrieved in pages to avoid unnecessary database work.

**Security**

- **NFR-09:** The system shall require login for all functions except the landing page, registration, and password reset.
- **NFR-10:** The backend shall check the role and the ownership of the record on every request.
- **NFR-11:** Passwords shall be stored only as salted hashes.
- **NFR-12:** All traffic between the browser, backend, AI model, and database shall be encrypted.
- **NFR-13:** Input shall be validated on the server.
- **NFR-14:** The AI model shall accept requests only from the backend.
- **NFR-15:** Security-relevant actions shall be written to protected audit logs.

**Privacy and Ethics**

- **NFR-16:** The system shall collect only the information required for its approved functions.
- **NFR-17:** Statements about external factors shall be optional, limited to categories and one level of effect, and visible only to the student unless shared.
- **NFR-18:** Data used to train the AI model shall be anonymous or de-identified and shall be obtained with permission.
- **NFR-19:** Students shall be able to view, correct, and delete the information they entered.
- **NFR-20:** The use of real student data shall follow the approval and ethics requirements of the university.
- **NFR-21:** Predictions shall not be used as the only basis for a decision that affects a student.

**Reliability and Data Integrity**

- **NFR-22:** Database transactions shall protect important operations against partial updates.
- **NFR-23:** Failure of the AI model shall not stop the functions that do not need it.
- **NFR-24:** Published curricula and schedules shall be kept as versions so that earlier records remain understandable.
- **NFR-25:** The database shall be backed up regularly and restoration shall be tested where the hosting plan permits.

**Accuracy and Explainability**

- **NFR-26:** Model performance shall be measured on data that were not used for training.
- **NFR-27:** A model shall be used only if it performs better than a simple baseline.
- **NFR-28:** Each prediction shall be shown with its main risk indicators.
- **NFR-29:** Each piece of advice shall state the rule or information on which it is based.
- **NFR-30:** The system shall not give a prediction when required data are missing.

**Maintainability and Scalability**

- **NFR-31:** The interface, application logic, AI model, and database shall be separate components.
- **NFR-32:** The AI model shall be replaceable by a new approved version without changing the other components.
- **NFR-33:** Curriculum rules, advice rules, credit limits, match weights, field information, and the risk threshold shall be configurable and not fixed in the source code.
- **NFR-34:** The design shall support more students, courses, semesters, and departments without a complete redesign.
- **NFR-35:** Individual modules shall be testable on their own.

**Compatibility and Deployment**

- **NFR-36:** The web application shall support commonly used modern browsers.
- **NFR-37:** Development, testing, and production shall use separate configuration settings.

## 3.8 System Models

The system models describe the functions, interactions, workflows, and structure of the proposed system using the Unified Modeling Language (UML).

### 3.8.1 Use Case Models – Use Case Diagram

Figure 3.1 shows the five actors and the services available to them. The student starts most use cases. Both prediction use cases include Generate Prediction and Risk Indicators, and the five advice use cases include Generate Advice. The AI model carries out both included use cases. Login and data entry are preconditions and not included use cases, because they are not repeated for every request.

```plantuml
@startuml
left to right direction
actor Student
actor Registrar
actor "Lecturer / Instructor" as Lecturer
actor "Department Head" as Head
actor "AI Model" as AI <<system>>
rectangle "AI-Powered Academic Intelligence & Student Performance Prediction System" {
  usecase "Register Account" as UC1
  usecase "Log in / Log out" as UC2
  usecase "Enter Academic Data and External Factors" as UC3
  usecase "Request Course-Level Prediction" as UC4
  usecase "Request Semester-Level Prediction" as UC5
  usecase "Generate Prediction and Risk Indicators" as UC6
  usecase "Request Academic Advice" as UC7
  usecase "Request Field Selection Advice" as UC8
  usecase "Request Pre-Engineering Department Advice" as UC9
  usecase "Generate Advice" as UC10
  usecase "View Prediction and Advice History" as UC11
  usecase "Monitor Academic Progress" as UC12
  usecase "Request Workload Advice" as UC13
  usecase "Request Study Plan Advice" as UC14
  usecase "Manage Study Plan" as UC15
  usecase "View Notifications" as UC16
  usecase "Provide Academic Schedule" as UC17
  usecase "Provide Past Entry Points" as UC18
  usecase "View Student Prediction and Advice History" as UC19
  usecase "Provide Curriculum" as UC20
}
Student -- UC1
Student -- UC2
Student -- UC3
Student -- UC4
Student -- UC5
Student -- UC7
Student -- UC8
Student -- UC9
Student -- UC11
Student -- UC12
Student -- UC13
Student -- UC14
Student -- UC15
Student -- UC16
UC4 ..> UC6 : <<include>>
UC5 ..> UC6 : <<include>>
UC7 ..> UC10 : <<include>>
UC8 ..> UC10 : <<include>>
UC9 ..> UC10 : <<include>>
UC13 ..> UC10 : <<include>>
UC14 ..> UC10 : <<include>>
UC6 -- AI
UC10 -- AI
UC2 -- Registrar
UC17 -- Registrar
UC18 -- Registrar
UC2 -- Lecturer
UC19 -- Lecturer
UC2 -- Head
UC20 -- Head
@enduml
```

**Figure 3.1: Use case diagram of the proposed system**

### 3.8.2 Use Case Descriptions

The following tables describe the 20 use cases in Figure 3.1.

**Table 3.3: Use case description: Register Account**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-001 |
| **Use Case Name** | Register Account |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Create a verified student account. |
| **Trigger** | A new student selects Register. |
| **Preconditions** | The student has a student number and an email address that are not already registered. |
| **Normal Flow** | 1. Student enters name, student number, email address, password, and study stage, and selects a programme where one applies.<br>2. System shows what lecturers can see and asks for acceptance.<br>3. Student accepts and submits.<br>4. System validates the data and sends a verification link.<br>5. Student opens the link.<br>6. System activates the account. |
| **Post Conditions** | An active student account exists. |
| **Alternative Flows** | Email or student number already registered: the system refuses and offers login or password reset.<br>Visibility notice not accepted: no account is created. |
| **Exceptions** | The verification email cannot be sent. |
| **Priority** | High |
| **Frequency of Use** | Once for each student |
| **Business Rules** | As defined in FR-01 to FR-08 |

**Table 3.4: Use case description: Log in / Log out**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-002 |
| **Use Case Name** | Log in / Log out |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student, Registrar, Lecturer / Instructor, Department Head |
| **Description** | Give a registered user secure access to the workspace of the user's role. |
| **Trigger** | The user selects Log in or Log out. |
| **Preconditions** | The user has an active account. |
| **Normal Flow** | 1. User enters email address and password.<br>2. System verifies the credentials and account status.<br>3. System creates a session and opens the workspace of the role.<br>4. User selects Log out when finished.<br>5. System ends the session. |
| **Post Conditions** | The user is logged in with the correct role, or logged out. |
| **Alternative Flows** | Wrong credentials: the system shows a general message and allows another attempt.<br>Forgotten password: the system sends a time-limited reset link. |
| **Exceptions** | The account is unverified or suspended, or there are too many failed attempts. |
| **Priority** | High |
| **Frequency of Use** | Several times each week |
| **Business Rules** | As defined in FR-01 to FR-08 |

**Table 3.5: Use case description: Enter Academic Data and External Factors**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-003 |
| **Use Case Name** | Enter Academic Data and External Factors |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Record the information on which predictions, advice, and progress are based. |
| **Trigger** | The student opens My Academic Data. |
| **Preconditions** | The student is logged in and the curriculum and academic schedule are published. |
| **Normal Flow** | 1. Student selects the semester, courses, and sections.<br>2. Student enters assessment weights, marks, and deadlines, or final grades for completed courses.<br>3. Student selects the ranges for weekly study hours and attendance.<br>4. Student optionally ticks external factors, selects one level of effect from 0 to 3, and chooses whether to share them with lecturers.<br>5. System validates the entries.<br>6. System stores them as student-reported data. |
| **Post Conditions** | The data are stored and available for later requests. |
| **Alternative Flows** | Invalid or duplicate value: the system marks the field and keeps the other entries.<br>Correction: the student edits or deletes an earlier entry. |
| **Exceptions** | The data cannot be stored; no partial record is kept. |
| **Priority** | High |
| **Frequency of Use** | Several times each semester |
| **Business Rules** | As defined in FR-09 to FR-17 |

**Table 3.6: Use case description: Request Course-Level Prediction**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-004 |
| **Use Case Name** | Request Course-Level Prediction |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student (CS) |
| **Description** | Estimate whether the student is at risk in a course being taken. Includes SUC-006. |
| **Trigger** | The student selects a course and Request prediction. |
| **Preconditions** | The student is logged in, the required academic data have been entered, the course is in progress, prediction is enabled for the department, and an approved model exists. |
| **Normal Flow** | 1. Student selects a course and confirms the entered data and the attempt number.<br>2. System checks scope, permissions, and required data.<br>3. System obtains the result from the AI model (SUC-006).<br>4. System stores the prediction.<br>5. System shows the risk result, probability, and risk indicators, and raises an early warning if the threshold is reached. |
| **Post Conditions** | A course-level estimate is stored and shown separately from results. |
| **Alternative Flows** | Missing data: the system lists what is needed and makes no prediction.<br>Department outside the scope: the system explains that prediction is not enabled. |
| **Exceptions** | The AI model is unavailable; the request is marked as failed. |
| **Priority** | High |
| **Frequency of Use** | A few times each semester |
| **Business Rules** | As defined in FR-18 to FR-30, FR-31 to FR-35 |

**Table 3.7: Use case description: Request Semester-Level Prediction**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-005 |
| **Use Case Name** | Request Semester-Level Prediction |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student (CS) |
| **Description** | Estimate the GPA of the current semester. Includes SUC-006. |
| **Trigger** | The student selects Predict my semester. |
| **Preconditions** | The student is logged in, the required academic data have been entered, prediction is enabled for the department, and an approved model exists. |
| **Normal Flow** | 1. Student confirms the courses, marks, and earlier semester results.<br>2. System checks scope, permissions, and required data.<br>3. System obtains the estimate from the AI model (SUC-006).<br>4. System stores the prediction.<br>5. System shows the estimated GPA and its risk indicators. |
| **Post Conditions** | A semester-level estimate is stored and shown as an estimate. |
| **Alternative Flows** | Missing data: the system lists what is needed and makes no prediction. |
| **Exceptions** | The AI model is unavailable; the request is marked as failed. |
| **Priority** | High |
| **Frequency of Use** | A few times each semester |
| **Business Rules** | As defined in FR-18 to FR-30, FR-31 to FR-35 |

**Table 3.8: Use case description: Generate Prediction and Risk Indicators**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-006 |
| **Use Case Name** | Generate Prediction and Risk Indicators |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | AI Model |
| **Description** | Calculate a prediction and explain which inputs influenced it. |
| **Trigger** | The backend sends a validated prediction request. |
| **Preconditions** | An approved model version is loaded for the task. |
| **Normal Flow** | 1. AI model receives the validated input.<br>2. AI model prepares the input features.<br>3. AI model classifies the course risk or estimates the semester GPA.<br>4. AI model calculates the contribution of each feature.<br>5. AI model returns the result, risk indicators, and model version. |
| **Post Conditions** | The result is returned to the system; the AI model stores no student data. |
| **Alternative Flows** | Input does not match the expected features: the AI model returns a validation error. |
| **Exceptions** | The model cannot be loaded or gives an invalid result. |
| **Priority** | High |
| **Frequency of Use** | With each prediction request |
| **Business Rules** | As defined in FR-18 to FR-30, FR-31 to FR-35 |

**Table 3.9: Use case description: Request Academic Advice**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-007 |
| **Use Case Name** | Request Academic Advice |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Obtain advice on a course at risk, course choice, or repeated courses. Includes SUC-010. |
| **Trigger** | The student selects a topic and Request advice. |
| **Preconditions** | The student is logged in, the required academic data have been entered, and the curriculum is published. |
| **Normal Flow** | 1. Student selects a topic and, where relevant, a course.<br>2. System retrieves the student-reported data, external factors, and latest prediction.<br>3. System retrieves the curriculum rules.<br>4. System obtains the advice and its reasons from the AI model (SUC-010).<br>5. System stores and shows the advice. |
| **Post Conditions** | Advice is stored in the history of the student. |
| **Alternative Flows** | No verified rule or unclear case: the advice is to speak with the lecturer or department.<br>Serious external factor: the advice also suggests speaking with a trusted or responsible person. |
| **Exceptions** | The required data or rules cannot be retrieved, or the AI model is unavailable. |
| **Priority** | High |
| **Frequency of Use** | Several times each semester |
| **Business Rules** | As defined in FR-36 to FR-43 |

**Table 3.10: Use case description: Request Field Selection Advice**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-008 |
| **Use Case Name** | Request Field Selection Advice |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student (first year) |
| **Description** | Obtain advice on which fields suit the student before field selection. Includes SUC-010. |
| **Trigger** | The student opens Field Selection Advice. |
| **Preconditions** | The student is logged in and field information is loaded. |
| **Normal Flow** | 1. Student enters Grade 12 results, first-semester results, or both.<br>2. Student selects interests, strengths, and weaknesses.<br>3. System validates the information.<br>4. System obtains the comparison with each available field from the AI model (SUC-010).<br>5. System shows the most suitable fields in order, with match scores, entry point results, and reasons. |
| **Post Conditions** | The advice is stored; no placement decision is made. |
| **Alternative Flows** | Not enough information: the system states what is missing.<br>No clear match: the system shows the closest fields and explains why. |
| **Exceptions** | Field information or the AI model is unavailable. |
| **Priority** | High |
| **Frequency of Use** | Once or twice for each student |
| **Business Rules** | As defined in FR-44 to FR-54 |

**Table 3.11: Use case description: Request Pre-Engineering Department Advice**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-009 |
| **Use Case Name** | Request Pre-Engineering Department Advice |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student (Pre-Engineering) |
| **Description** | Obtain advice on which department under Pre-Engineering suits the student. Includes SUC-010. |
| **Trigger** | The student opens Department Selection Advice. |
| **Preconditions** | The student is logged in, chose or belongs to Pre-Engineering, and department information is loaded. |
| **Normal Flow** | 1. Student enters second-semester results and, where relevant, first-semester results.<br>2. Student selects or updates interests, strengths, and weaknesses.<br>3. System validates the information.<br>4. System obtains the comparison with each department under Pre-Engineering from the AI model (SUC-010).<br>5. System shows the most suitable departments in order, with match scores, entry point results, and reasons. |
| **Post Conditions** | The advice is stored; no placement decision is made. |
| **Alternative Flows** | Not a Pre-Engineering student: the system explains that this advice does not apply.<br>Not enough information: the system states what is missing. |
| **Exceptions** | Department information or the AI model is unavailable. |
| **Priority** | High |
| **Frequency of Use** | Once or twice for each student |
| **Business Rules** | As defined in FR-44 to FR-54 |

**Table 3.12: Use case description: Generate Advice**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-010 |
| **Use Case Name** | Generate Advice |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | AI Model |
| **Description** | Turn the student data, rules, and risk indicators into advice with reasons. |
| **Trigger** | The backend sends a validated advice request. |
| **Preconditions** | The advice rules are loaded; for academic advice the curriculum, and for selection advice the option criteria, are included in the request. |
| **Normal Flow** | 1. AI model receives the validated data and rules.<br>2. For academic advice, AI model matches the risk indicators, external factors, and curriculum rules with its advice rules.<br>3. For selection advice, AI model calculates the match score of each option and estimates its entry point range.<br>4. For workload advice, AI model analyzes credit hours, difficulty labels, deadlines, and the schedule and checks possible course changes.<br>5. For study-plan advice, AI model places the study tasks in the available time.<br>6. AI model prepares the advice and its reasons.<br>7. AI model returns the advice and the rule version. |
| **Post Conditions** | The advice is returned to the system; the AI model stores no student data. |
| **Alternative Flows** | No prediction exists: the advice is based on the student data and curriculum only.<br>No rule applies: the AI model returns a referral to the lecturer or department. |
| **Exceptions** | The rules cannot be loaded or the request is not valid. |
| **Priority** | High |
| **Frequency of Use** | With each advice request |
| **Business Rules** | As defined in FR-36 to FR-43, FR-44 to FR-54, FR-60 to FR-72 |

**Table 3.13: Use case description: View Prediction and Advice History**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-011 |
| **Use Case Name** | View Prediction and Advice History |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Review earlier predictions, course advice, and selection advice. |
| **Trigger** | The student opens History. |
| **Preconditions** | The student is logged in. |
| **Normal Flow** | 1. Student selects the type of history and semester.<br>2. System retrieves only the records of that student.<br>3. System shows each item with its date, result, reasons, and model version where one was used. |
| **Post Conditions** | The history is shown; no record is changed. |
| **Alternative Flows** | No earlier item: the system explains how to make a first request. |
| **Exceptions** | The records cannot be retrieved. |
| **Priority** | Medium |
| **Frequency of Use** | Several times each semester |
| **Business Rules** | As defined in FR-55 to FR-59 |

**Table 3.14: Use case description: Monitor Academic Progress**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-012 |
| **Use Case Name** | Monitor Academic Progress |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Show the progress of the student toward the programme requirements. |
| **Trigger** | The student opens Progress. |
| **Preconditions** | The student is logged in, courses and results are entered, and a curriculum is published. |
| **Normal Flow** | 1. System retrieves the student-reported results and curriculum.<br>2. System identifies completed, failed, repeated, and outstanding courses.<br>3. System shows the progress and GPA trend.<br>4. Student optionally downloads the summary. |
| **Post Conditions** | Progress is shown; no record is changed. |
| **Alternative Flows** | Incomplete data: the system shows what is known and marks the missing parts. |
| **Exceptions** | The curriculum is unavailable. |
| **Priority** | High |
| **Frequency of Use** | Several times each semester |
| **Business Rules** | As defined in FR-60 to FR-72 |

**Table 3.15: Use case description: Request Workload Advice**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-013 |
| **Use Case Name** | Request Workload Advice |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Obtain an analysis of the semester workload and advice on keeping, dropping, or replacing courses. Includes SUC-010. |
| **Trigger** | The student opens Workload and selects Request advice. |
| **Preconditions** | The student is logged in, the courses of the semester have been entered, and the curriculum and academic schedule are published. |
| **Normal Flow** | 1. System retrieves the courses, difficulty labels, credit hours, deadlines, schedule, and passed courses.<br>2. System retrieves the other courses offered in the semester with their prerequisites.<br>3. System obtains the workload analysis and advice from the AI model (SUC-010).<br>4. System stores the workload record and suggestions.<br>5. System shows the findings, the course suggestions, and the reasons. |
| **Post Conditions** | The workload advice is stored; no course is added or dropped by the system. |
| **Alternative Flows** | Add and drop period closed: the advice covers study time and no course change is suggested.<br>No suitable replacement: the system suggests dropping only if the credit hours stay within the limit, or keeping the course with a study plan.<br>Dropping delays later courses: the system shows a warning. |
| **Exceptions** | The schedule or the AI model is unavailable. |
| **Priority** | High |
| **Frequency of Use** | At the start of each semester and when courses change |
| **Business Rules** | As defined in FR-60 to FR-72 |

**Table 3.16: Use case description: Request Study Plan Advice**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-014 |
| **Use Case Name** | Request Study Plan Advice |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Obtain a suggested study plan. Includes SUC-010. |
| **Trigger** | The student opens Study Plan and selects Suggest a plan. |
| **Preconditions** | The student is logged in and the courses of the semester have been entered. |
| **Normal Flow** | 1. Student enters the available study times, resting time, and tasks.<br>2. System retrieves deadlines, the academic schedule, difficulty labels, and courses at risk.<br>3. System obtains the suggested plan and its reasons from the AI model (SUC-010).<br>4. System shows the suggested plan.<br>5. Student accepts or edits the plan, and the system stores it. |
| **Post Conditions** | The study plan is stored. |
| **Alternative Flows** | Not enough available time: the system shows the tasks that do not fit and which ones are more urgent. |
| **Exceptions** | The AI model is unavailable; the student can still create a plan manually. |
| **Priority** | Medium |
| **Frequency of Use** | Weekly |
| **Business Rules** | As defined in FR-60 to FR-72 |

**Table 3.17: Use case description: Manage Study Plan**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-015 |
| **Use Case Name** | Manage Study Plan |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Edit the study plan and follow its tasks. |
| **Trigger** | The student opens an existing study plan or creates one manually. |
| **Preconditions** | The student is logged in. |
| **Normal Flow** | 1. Student adds, changes, or removes tasks.<br>2. System validates and stores the changes.<br>3. Student marks tasks as started, completed, or deferred.<br>4. System shows the progress of the plan. |
| **Post Conditions** | The plan and the status of its tasks are updated. |
| **Alternative Flows** | Task outside the available time: the system shows a warning and lets the student keep it. |
| **Exceptions** | The changes cannot be stored. |
| **Priority** | Medium |
| **Frequency of Use** | Several times each week |
| **Business Rules** | As defined in FR-60 to FR-72 |

**Table 3.18: Use case description: View Notifications**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-016 |
| **Use Case Name** | View Notifications |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Student |
| **Description** | Read warnings, advice, schedule changes, and reminders. |
| **Trigger** | The student opens Notifications. |
| **Preconditions** | The student is logged in. |
| **Normal Flow** | 1. System shows the notifications of the student, newest first.<br>2. Student opens a notification.<br>3. System marks it as read and opens the related page. |
| **Post Conditions** | The notification is marked as read. |
| **Alternative Flows** | No notification: the system shows an empty list message. |
| **Exceptions** | The notifications cannot be retrieved. |
| **Priority** | Medium |
| **Frequency of Use** | Weekly |
| **Business Rules** | As defined in FR-87 to FR-88 |

**Table 3.19: Use case description: Provide Academic Schedule**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-017 |
| **Use Case Name** | Provide Academic Schedule |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Registrar |
| **Description** | Publish the semester dates with the add and drop period, the class timetable, and the examination timetable. |
| **Trigger** | The registrar opens Academic Schedule. |
| **Preconditions** | The registrar is logged in, the curriculum is published, and lecturer accounts are set up. |
| **Normal Flow** | 1. Registrar selects or creates the academic period.<br>2. Registrar enters or uploads the dates and timetables, including the lecturer of each course and section.<br>3. System checks the entries and shows any problem.<br>4. Registrar corrects the problems and publishes the schedule.<br>5. System creates the course offerings, links each lecturer to the listed sections, and makes the schedule available. |
| **Post Conditions** | The published schedule is used by workload analysis and study planning. |
| **Alternative Flows** | File has errors: the system lists the rows to correct and publishes nothing.<br>Later change: the registrar updates and publishes the schedule again. |
| **Exceptions** | The schedule cannot be stored. |
| **Priority** | High |
| **Frequency of Use** | A few times each semester |
| **Business Rules** | As defined in FR-73 to FR-77 |

**Table 3.20: Use case description: Provide Past Entry Points**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-018 |
| **Use Case Name** | Provide Past Entry Points |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Registrar |
| **Description** | Provide the entry points of earlier years for fields and Pre-Engineering departments. |
| **Trigger** | The registrar opens Past Entry Points. |
| **Preconditions** | The registrar is logged in and the fields and departments are loaded. |
| **Normal Flow** | 1. Registrar selects a field or department.<br>2. Registrar enters or uploads the year, entry point, maximum points, and way of measurement.<br>3. System checks the entries.<br>4. Registrar confirms them.<br>5. System stores the entry points and uses them in selection advice. |
| **Post Conditions** | The past entry points are available for selection advice. |
| **Alternative Flows** | File has errors: the system lists the rows to correct and stores nothing.<br>Measurement changed: the system stores the new way of measurement and compares only years measured in the same way. |
| **Exceptions** | The entry points cannot be stored. |
| **Priority** | Medium |
| **Frequency of Use** | Once each year |
| **Business Rules** | As defined in FR-78 to FR-80 |

**Table 3.21: Use case description: View Student Prediction and Advice History**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-019 |
| **Use Case Name** | View Student Prediction and Advice History |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Lecturer / Instructor |
| **Description** | Let a lecturer review the history of students in the lecturer's own courses before advising them in person. |
| **Trigger** | The lecturer opens My Students. |
| **Preconditions** | The lecturer is logged in and is listed in the published class timetable. |
| **Normal Flow** | 1. Lecturer selects one of the courses and sections listed under the lecturer's name.<br>2. System lists its students with their latest course-level result.<br>3. Lecturer selects a student.<br>4. System shows the course-level predictions, risk indicators, and advice for that course.<br>5. System records the access. |
| **Post Conditions** | The history is shown and the access is recorded. |
| **Alternative Flows** | Factors not shared: the system states that some reasons are private, without showing them.<br>No history: the system says that the student has made no request. |
| **Exceptions** | The lecturer is not listed for the course and section; access is refused. |
| **Priority** | High |
| **Frequency of Use** | Weekly |
| **Business Rules** | As defined in FR-55 to FR-59 |

**Table 3.22: Use case description: Provide Curriculum**

| Field | Details |
|---|---|
| **Use Case ID** | SUC-020 |
| **Use Case Name** | Provide Curriculum |
| **Created By** | Project team |
| **Date Created** | December 2026 |
| **Actors** | Department Head |
| **Description** | Enter and publish the programmes, courses, credit hours, difficulty labels, and prerequisites of a department. |
| **Trigger** | The department head opens Curriculum. |
| **Preconditions** | The department head is logged in. |
| **Normal Flow** | 1. Department head selects a programme and creates a curriculum version.<br>2. Department head enters or uploads courses, credit hours, difficulty labels, and prerequisites.<br>3. System checks codes, credits, and prerequisite cycles.<br>4. Department head publishes the version. |
| **Post Conditions** | The published version is used by advice, progress, and course selection. |
| **Alternative Flows** | Errors found: the system lists them and keeps the version as a draft. |
| **Exceptions** | The version cannot be stored. |
| **Priority** | High |
| **Frequency of Use** | Once or twice each year |
| **Business Rules** | As defined in FR-81 to FR-86 |

### 3.8.3 Sequence Diagrams

The sequence diagrams show the order of messages between the actors and the parts of the system. Every use case is covered by at least one diagram.

Figure 3.2 shows how a student creates and activates an account (SUC-001).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Registration Page
    participant API as Application API
    participant DB as Database
    participant Mail as Email Service
    Student->>UI: Enter registration details
    UI-->>Student: Show what lecturers can see
    Student->>UI: Accept and submit
    UI->>API: Send registration
    API->>DB: Check email and student number
    DB-->>API: Result of check
    alt Details are new and valid
    API->>DB: Store unverified account
    API->>Mail: Send verification link
    Mail-->>Student: Verification email
    Student->>UI: Open link
    UI->>API: Send verification token
    API->>DB: Activate account
    API-->>UI: Account active
    UI-->>Student: Open login page
    else Already registered or invalid
    API-->>UI: Reason
    UI-->>Student: Offer correction, login, or password reset
    end
```

**Figure 3.2: Account registration sequence diagram**

Figure 3.3 shows how any registered user logs in and reaches the workspace of the role (SUC-002).

```mermaid
sequenceDiagram
    actor User
    participant UI as Login Page
    participant API as Application API
    participant Auth as Authentication Service
    participant DB as Database
    User->>UI: Enter email and password
    UI->>API: Submit credentials
    API->>Auth: Verify credentials
    Auth->>DB: Get account and roles
    DB-->>Auth: Account data
    Auth->>Auth: Check password hash and status
    alt Valid and active account
    Auth->>DB: Record successful login
    Auth-->>API: Session and role
    API-->>UI: Login accepted
    UI-->>User: Open workspace of the role
    else Invalid or inactive account
    Auth->>DB: Record failed attempt
    Auth-->>API: Login refused
    API-->>UI: General error message
    UI-->>User: Show message
    end
```

**Figure 3.3: Login sequence diagram**

Figure 3.4 shows how the data entered by the student reach the AI model and how the estimate returns (SUC-003 to SUC-006). The same sequence applies to course-level and semester-level requests.

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant DB as Database
    participant AI as AI Model
    Student->>UI: Enter marks and factors
    UI->>API: Save student-reported data
    API->>API: Validate entries
    API->>DB: Store data
    Student->>UI: Request prediction
    UI->>API: Send prediction request
    API->>API: Check request and data
    alt Request is valid
    API->>DB: Get input data and history
    DB-->>API: Student data
    API->>API: Calculate load values
    API->>AI: Send features without name or student number
    AI->>AI: Predict and explain
    AI-->>API: Result, risk indicators, model version
    API->>DB: Store prediction
    API->>API: Check threshold
    API-->>UI: Estimate and any warning
    UI-->>Student: Show result as an estimate
    else Request is not valid
    API-->>UI: Reason and missing items
    UI-->>Student: Explain the reason
    end
```

**Figure 3.4: Performance prediction sequence diagram**

Figure 3.5 shows how the AI model generates advice from the student-reported data, the curriculum rules, and the risk indicators of the latest prediction (SUC-007 and SUC-010).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant DB as Database
    participant AI as AI Model
    Student->>UI: Select topic and course
    UI->>API: Request advice
    API->>DB: Get student data, factors, and latest prediction
    DB-->>API: Student information
    API->>DB: Get curriculum rules
    DB-->>API: Courses, credits, and prerequisites
    API->>AI: Send data and rules without name or student number
    AI->>AI: Match indicators, factors, and rules
    alt Advice rule applies
    AI-->>API: Advice, reasons, rule version
    else No rule applies or case is unclear
    AI-->>API: Referral to the lecturer
    end
    API->>DB: Store advice or referral
    API-->>UI: Advice or referral
    UI-->>Student: Show advice
```

**Figure 3.5: Academic advice sequence diagram**

Figure 3.6 shows both selection requests. They follow the same steps and differ in the results entered and the options compared (SUC-008 to SUC-010).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant DB as Database
    participant AI as AI Model
    Student->>UI: Open selection advice
    UI->>API: Get study stage and form
    API-->>UI: Form for the stage of the student
    alt Choosing a field
    Student->>UI: Enter Grade 12 and/or first-semester results
    else Choosing a department
    Student->>UI: Enter second-semester and any relevant first-semester results
    end
    Student->>UI: Select interests, strengths, and weaknesses
    UI->>API: Submit request
    API->>API: Validate entries
    API->>DB: Get options, criteria, and past entry points
    DB-->>API: Fields or departments
    API->>AI: Send results, profile, and criteria
    AI->>AI: Calculate match scores and entry ranges
    AI-->>API: Ordered options with reasons
    API->>DB: Store request and advice
    API-->>UI: Selection advice
    UI-->>Student: Show advice, not a placement decision
```

**Figure 3.6: Field and Pre-Engineering department selection advice sequence diagram**

Figure 3.7 shows how a student reviews earlier predictions and advice (SUC-011).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant DB as Database
    Student->>UI: Open History
    Student->>UI: Select type and semester
    UI->>API: Request history
    API->>API: Identify the logged-in student
    API->>DB: Get records of this student only
    DB-->>API: Predictions and advice
    alt Records found
    API-->>UI: Items with date, result, reasons, and version
    UI-->>Student: Show history
    else No record
    API-->>UI: Empty list
    UI-->>Student: Explain how to make a first request
    end
```

**Figure 3.7: Student prediction and advice history sequence diagram**

Figure 3.8 shows how the progress of a student is prepared from the entered results and the curriculum (SUC-012).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant DB as Database
    Student->>UI: Open Progress
    UI->>API: Request progress
    API->>DB: Get courses and semester results
    DB-->>API: Student-reported data
    API->>DB: Get curriculum of the student
    DB-->>API: Required courses
    API->>API: Find completed, failed, repeated, and outstanding courses
    API-->>UI: Progress and GPA trend
    UI-->>Student: Show progress and missing parts
    opt Download
    Student->>UI: Select Download
    UI->>API: Request summary
    API-->>UI: Summary file
    UI-->>Student: Save file
    end
```

**Figure 3.8: Academic progress sequence diagram**

Figure 3.9 shows how the AI model analyzes the workload and advises on course changes (SUC-013 and SUC-010).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant DB as Database
    participant AI as AI Model
    Student->>UI: Request workload advice
    UI->>API: Send request
    API->>DB: Get courses, deadlines, and passed courses
    DB-->>API: Student-reported data
    API->>DB: Get difficulty, prerequisites, offerings, and schedule
    DB-->>API: Curriculum and schedule
    API->>AI: Send data and credit limits
    AI->>AI: Analyze load, difficulty, and deadlines
    alt Too heavy and add and drop period open
    AI->>AI: Check prerequisites, offerings, and credits
    AI-->>API: Keep, drop, or add suggestions with reasons
    else Acceptable load or period closed
    AI-->>API: Findings and study-time advice
    end
    API->>DB: Store workload record and suggestions
    API-->>UI: Findings and advice
    UI-->>Student: Show advice, no course is changed
```

**Figure 3.9: Workload advice sequence diagram**

Figure 3.10 shows how a study plan is suggested by the AI model and then managed by the student (SUC-014 and SUC-015).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant DB as Database
    participant AI as AI Model
    Student->>UI: Enter study times, resting time, and tasks
    UI->>API: Request study plan
    API->>DB: Get deadlines, schedule, difficulty, and risks
    DB-->>API: Required data
    API->>AI: Send data
    AI->>AI: Place tasks in available time
    AI-->>API: Suggested plan with reasons
    API-->>UI: Suggested plan
    UI-->>Student: Show plan
    Student->>UI: Accept or edit
    UI->>API: Save plan
    API->>DB: Store plan and tasks
    loop While the plan is used
    Student->>UI: Change task or its status
    UI->>API: Send change
    API->>DB: Update task
    API-->>UI: Updated progress
    end
```

**Figure 3.10: Study plan sequence diagram**

Figure 3.11 shows how a student reads notifications (SUC-016).

```mermaid
sequenceDiagram
    actor Student
    participant UI as Student Interface
    participant API as Application API
    participant DB as Database
    Student->>UI: Open Notifications
    UI->>API: Request notifications
    API->>DB: Get notifications of this student
    DB-->>API: Notifications, newest first
    API-->>UI: List
    UI-->>Student: Show list or empty message
    Student->>UI: Select notification
    UI->>API: Mark as read
    API->>DB: Update read status
    API-->>UI: Related page
    UI-->>Student: Open related page
```

**Figure 3.11: Notification sequence diagram**

Figure 3.12 shows how the registrar provides the academic schedule (SUC-017).

```mermaid
sequenceDiagram
    actor Registrar
    participant UI as Registrar Interface
    participant API as Application API
    participant Sch as Schedule Service
    participant DB as Database
    Registrar->>UI: Enter or upload schedule
    UI->>API: Send schedule
    API->>Sch: Check entries
    Sch->>DB: Get period, courses, and lecturers
    DB-->>Sch: Period, courses, and lecturers
    Sch->>Sch: Check dates and conflicts
    alt Schedule is valid
    Sch->>DB: Store as draft
    Sch-->>UI: Preview
    Registrar->>UI: Publish
    UI->>API: Publish schedule
    API->>DB: Publish and create course offerings
    API-->>UI: Published
    UI-->>Registrar: Show confirmation
    else Errors found
    Sch-->>UI: List of errors
    UI-->>Registrar: Show rows to correct
    end
```

**Figure 3.12: Academic schedule publication sequence diagram**

Figure 3.13 shows how the registrar provides the entry points of earlier years (SUC-018).

```mermaid
sequenceDiagram
    actor Registrar
    participant UI as Registrar Interface
    participant API as Application API
    participant DB as Database
    Registrar->>UI: Select field or department
    Registrar->>UI: Enter or upload past entry points
    UI->>API: Send entry points
    API->>DB: Get option and stored years
    DB-->>API: Option and years
    API->>API: Check range, duplicates, and measurement
    alt Entries are valid
    API-->>UI: Preview
    Registrar->>UI: Confirm
    UI->>API: Save entry points
    API->>DB: Store entry points
    API-->>UI: Saved
    UI-->>Registrar: Show confirmation
    else Errors found
    API-->>UI: List of errors
    UI-->>Registrar: Show rows to correct
    end
```

**Figure 3.13: Past entry points sequence diagram**

Figure 3.14 shows how a lecturer reviews the history of a student in the lecturer's own course (SUC-019).

```mermaid
sequenceDiagram
    actor Lecturer
    participant UI as Lecturer Interface
    participant API as Application API
    participant Auth as Authorization Service
    participant DB as Database
    Lecturer->>UI: Select course and student
    UI->>API: Request history
    API->>Auth: Check role and course
    Auth->>DB: Get sections of the lecturer
    DB-->>Auth: Sections from the timetable
    alt Own course
    Auth-->>API: Access allowed
    API->>DB: Get predictions and advice for this course
    DB-->>API: History
    API->>API: Remove external factors that are not shared
    API->>DB: Record access
    API-->>UI: History for the course
    UI-->>Lecturer: Show history for in-person advice
    else No access
    Auth-->>API: Access refused
    API-->>UI: Refusal message
    UI-->>Lecturer: Show message
    end
```

**Figure 3.14: Student history review by lecturer sequence diagram**

Figure 3.15 shows how a department head provides the curriculum (SUC-020).

```mermaid
sequenceDiagram
    actor Head as Department Head
    participant UI as Department Interface
    participant API as Application API
    participant Cur as Curriculum Service
    participant DB as Database
    Head->>UI: Enter courses, difficulty, and prerequisites
    UI->>API: Send curriculum version
    API->>Cur: Check department and content
    Cur->>Cur: Check codes, credits, and prerequisite cycles
    alt Curriculum is valid
    Cur->>DB: Store draft version
    Cur-->>UI: Preview
    Head->>UI: Publish version
    UI->>API: Publish
    API->>DB: Mark version as published
    API-->>UI: Published
    else Errors found
    Cur-->>UI: List of errors
    UI-->>Head: Show items to correct
    end
```

**Figure 3.15: Curriculum publication sequence diagram**

### 3.8.4 Activity Diagrams

The activity diagrams show the workflow and decisions of the main processes.

Figure 3.16 shows how a student obtains an account and how any user logs in. Staff start at the login step because their accounts are created during setup.

```mermaid
flowchart TD
    A([Start]) --> B{Has an account?}
    B -- No --> C[Enter registration details]
    C --> D[Show what lecturers can see]
    D --> E{Visibility notice accepted?}
    E -- No --> Z([End])
    E -- Yes --> F[Send verification link]
    F --> G[Student opens link and account is activated]
    G --> H[Enter email and password]
    B -- Yes --> H
    H --> I{Credentials valid and account active?}
    I -- No --> J[Show general error message]
    J --> Z
    I -- Yes --> K[Create session]
    K --> L[Open workspace of the role]
    L --> Z
```

**Figure 3.16: Registration and login activity diagram**

Figure 3.17 shows the steps from data entry to the displayed estimate.

```mermaid
flowchart TD
    A([Start]) --> B[Student enters marks and earlier results]
    B --> C[Student selects study hours, attendance, and optional external factors]
    C --> D[Student requests prediction]
    D --> E{Prediction enabled for the department?}
    E -- No --> F[Explain that prediction is not enabled]
    F --> Z([End])
    E -- Yes --> G{Required data complete and valid?}
    G -- No --> H[List missing or invalid data]
    H --> Z
    G -- Yes --> I[Calculate attempt number, load, and busiest week, and send inputs to the AI model]
    I --> J{Result returned?}
    J -- No --> K[Show that the service is unavailable]
    K --> Z
    J -- Yes --> L[Store prediction, indicators, and model version]
    L --> M{Risk reaches the threshold?}
    M -- Yes --> N[Raise early warning]
    N --> O[Show estimate and risk indicators]
    M -- No --> O
    O --> Z
```

**Figure 3.17: Performance prediction activity diagram**

Figure 3.18 shows how advice is generated for a request.

```mermaid
flowchart TD
    A([Start]) --> B[Student selects topic and course]
    B --> C[Get student data, factors, and latest prediction]
    C --> D[Send data and curriculum rules to the AI model]
    D --> E{Does an advice rule apply?}
    E -- No --> F[Advise speaking with the lecturer or department]
    F --> J[Store in history]
    E -- Yes --> G[AI model combines rules, data, and risk indicators]
    G --> H{Serious external factor stated?}
    H -- Yes --> I[Add suggestion to speak with a responsible person]
    I --> K[AI model returns advice with reasons]
    H -- No --> K
    K --> J
    J --> L[Show advice]
    L --> Z([End])
```

**Figure 3.18: Academic advice activity diagram**

Figure 3.19 shows how the study stage decides which results are entered and which options are compared.

```mermaid
flowchart TD
    A([Start]) --> B[Student opens selection advice]
    B --> C{Which stage?}
    C -- First year --> D[Enter Grade 12 results, first-semester results, or both]
    C -- Pre-Engineering --> E[Enter second-semester results and any relevant first-semester results]
    D --> F[Select interests, strengths, and weaknesses]
    E --> F
    F --> G{Enough valid information?}
    G -- No --> H[State what is missing]
    H --> F
    G -- Yes --> I[Get fields or departments, criteria, and past entry points]
    I --> J[AI model calculates match scores and entry point ranges]
    J --> K[Store advice]
    K --> L[Show options in order with match, entry point result, and reasons]
    L --> M[State that this is not a placement decision]
    M --> Z([End])
```

**Figure 3.19: Field and Pre-Engineering department selection advice activity diagram**

Figure 3.20 shows how a study plan is suggested, edited, and followed.

```mermaid
flowchart TD
    A([Start]) --> B[Student enters available times, resting time, and tasks]
    B --> C[Get deadlines, schedule, difficulty labels, and courses at risk]
    C --> D[AI model suggests study plan]
    D --> E{Do all tasks fit?}
    E -- No --> F[Show tasks that do not fit]
    F --> G[Student edits plan]
    E -- Yes --> G
    G --> H[Save study plan]
    H --> I[Student updates task status]
    I --> J{Plan finished?}
    J -- No --> G
    J -- Yes --> Z([End])
```

**Figure 3.20: Study planning activity diagram**

Figure 3.21 shows how the AI model decides whether to suggest a course change. Prerequisites, offerings, and credit limits are checked before any suggestion.

```mermaid
flowchart TD
    A([Start]) --> B[Student requests workload advice]
    B --> C[AI model analyzes credits, difficulty, deadlines, and schedule]
    C --> D{Too many difficult courses or credits?}
    D -- No --> E[Show findings and study-time advice]
    E --> Z([End])
    D -- Yes --> F{Add and drop period open?}
    F -- No --> G[Advise a study plan for the semester]
    G --> Z
    F -- Yes --> H[Select a difficult course that delays later courses least]
    H --> I{Easier course offered, prerequisites passed, and credits allowed?}
    I -- Yes --> J[Suggest dropping the course and adding the easier one]
    I -- No --> K[Suggest dropping within the credit limit or keeping with a study plan]
    J --> L[Show when the dropped course can be taken and any delay]
    K --> L
    L --> M[State that changes are made through university registration]
    M --> Z
```

**Figure 3.21: Workload advice activity diagram**

Figure 3.22 shows the common steps by which the registrar provides the schedule and the department head provides the curriculum.

```mermaid
flowchart TD
    A([Start]) --> B{Role of the user?}
    B -- Registrar --> C[Enter or upload academic schedule]
    B -- Department head --> D[Enter or upload curriculum]
    C --> E[Check entries]
    D --> E
    E --> F{Errors found?}
    F -- Yes --> G[Show errors]
    G --> H[User corrects entries]
    H --> E
    F -- No --> I[Preview draft]
    I --> J[User publishes]
    J --> K[Make published version available]
    K --> L[Record in audit log]
    L --> Z([End])
```

**Figure 3.22: Schedule and curriculum provision activity diagram**

### 3.8.5 Class Diagram

The class diagram identifies the principal classes, their attributes, operations, and relationships at the analysis level. Figure 3.23 is presented in parts for readability; a class shown without attributes is defined in another part.

```mermaid
classDiagram
    class User {
        +string fullName
        +string email
        -string passwordHash
        +login() void
        +logout() void
    }
    class Student {
        +string studentNumber
        +string studyStage
        +register() void
        +enterData() void
        +viewHistory() List
    }
    class Registrar {
        +publishSchedule() void
        +provideEntryPoints() void
    }
    class Lecturer {
        +viewStudentHistory(course) List
    }
    class DepartmentHead {
        +publishCurriculum() void
    }
    class Department {
        +string name
        +bool predictionEnabled
    }
    User <|-- Student
    User <|-- Registrar
    User <|-- Lecturer
    User <|-- DepartmentHead
    Department "1" -- "1..*" DepartmentHead : led by
    Department "1" -- "0..*" Lecturer : employs
```

**Figure 3.23: Proposed system class diagram (Part 1 of 6: users and roles)**

```mermaid
classDiagram
    class Curriculum {
        +string programme
        +string version
        #string status
        +publish() void
    }
    class Course {
        +string code
        +string title
        +int creditHours
        +string difficulty
        +getPrerequisites() List
    }
    class CourseOffering {
        +string section
        +getStudents() List
    }
    class AcademicSchedule {
        +string academicYear
        +int semester
        +date addDropDeadline
        #string status
        +publish() void
    }
    class ScheduleEvent {
        +string type
        +datetime start
        +datetime end
        +overlaps(event) bool
    }
    class DepartmentHead
    class Registrar
    class Lecturer
    DepartmentHead "1" -- "0..*" Curriculum : provides
    Curriculum "1" o-- "1..*" Course : contains
    Course "0..*" -- "0..*" Course : requires
    Course "1" -- "0..*" CourseOffering : offered as
    Lecturer "1..*" -- "0..*" CourseOffering : teaches
    Registrar "1" -- "0..*" AcademicSchedule : provides
    AcademicSchedule "1" *-- "1..*" ScheduleEvent : contains
    CourseOffering "0..1" -- "0..*" ScheduleEvent : has
```

**Figure 3.23: Proposed system class diagram (Part 2 of 6: curriculum, course offerings, and academic schedule)**

```mermaid
classDiagram
    class Student
    class CourseOffering
    class StudentCourse {
        +int attempt
        +string studyHours
        +string attendance
        #string status
        #string finalGrade
        +addMark() void
    }
    class AssessmentMark {
        +string type
        +decimal weight
        +decimal mark
        +datetime dueAt
    }
    class SemesterResult {
        +string semester
        +decimal gpa
        +decimal cgpa
    }
    class ExternalFactor {
        -List categories
        -int level
        +bool shared
        +share() void
    }
    Student "1" *-- "0..*" StudentCourse : enters
    CourseOffering "1" -- "0..*" StudentCourse : taken as
    StudentCourse "1" *-- "0..*" AssessmentMark : has
    Student "1" *-- "0..*" SemesterResult : reports
    Student "1" *-- "0..*" ExternalFactor : may report
```

**Figure 3.23: Proposed system class diagram (Part 3 of 6: student-reported data)**

```mermaid
classDiagram
    class Student
    class StudentCourse
    class AIModel {
        +string task
        +string version
        #bool approved
        +predict(features) Prediction
        +explain(prediction) List
        +advise(data) Advice
    }
    class Prediction {
        +string level
        +string riskClass
        +decimal riskProbability
        +decimal estimatedGpa
        +bool earlyWarning
        +datetime createdAt
    }
    class RiskIndicator {
        +string feature
        +string direction
        +decimal contribution
    }
    class Advice {
        +string topic
        +string text
        +string reasons
        +datetime createdAt
    }
    class Lecturer
    AIModel "1" -- "0..*" Prediction : generates
    AIModel "1" -- "0..*" Advice : generates
    Student "1" -- "0..*" Prediction : requests
    StudentCourse "0..1" -- "0..*" Prediction : concerns
    Prediction "1" *-- "0..*" RiskIndicator : explained by
    Student "1" -- "0..*" Advice : receives
    Prediction "0..1" -- "0..*" Advice : supports
    Lecturer "0..*" -- "0..*" Prediction : reviews
```

**Figure 3.23: Proposed system class diagram (Part 4 of 6: prediction, risk indicators, and advice)**

```mermaid
classDiagram
    class Student
    class AIModel
    class SelectionRequest {
        +int stage
        +string stream
        +List results
        +List interests
        +List strengths
        +List weaknesses
        +submit() void
    }
    class SelectionOption {
        +string name
        +int stage
        +List criteria
        +string source
        +match(request) decimal
    }
    class SelectionAdvice {
        +int rank
        +decimal matchScore
        +string entryResult
        +string reasons
    }
    class PastEntryPoint {
        +int year
        +decimal points
        +string measurement
    }
    class Registrar
    Student "1" -- "0..*" SelectionRequest : submits
    SelectionRequest "1" *-- "0..*" SelectionAdvice : produces
    SelectionOption "1" -- "0..*" SelectionAdvice : advised as
    AIModel "1" -- "0..*" SelectionAdvice : generates
    SelectionOption "1" *-- "0..*" PastEntryPoint : has
    Registrar "1" -- "0..*" PastEntryPoint : provides
```

**Figure 3.23: Proposed system class diagram (Part 5 of 6: selection advice)**

```mermaid
classDiagram
    class Student
    class AIModel
    class Course
    class WorkloadAnalysis {
        +int totalCredits
        +string loadLevel
        +List findings
    }
    class CourseSuggestion {
        +string action
        +string reason
    }
    class StudyPlan {
        +string title
        +decimal restingHours
        +progress() decimal
    }
    class StudyTask {
        +string task
        +datetime plannedStart
        #string status
        +complete() void
    }
    class Notification {
        +string type
        +string message
        +bool read
        +markAsRead() void
    }
    Student "1" -- "0..*" WorkloadAnalysis : has
    AIModel "1" -- "0..*" WorkloadAnalysis : generates
    AIModel "0..1" -- "0..*" StudyPlan : suggests
    WorkloadAnalysis "1" *-- "0..*" CourseSuggestion : suggests
    Course "1" -- "0..*" CourseSuggestion : concerns
    Student "1" *-- "0..*" StudyPlan : owns
    StudyPlan "1" *-- "0..*" StudyTask : contains
    Student "1" -- "0..*" Notification : receives
```

**Figure 3.23: Proposed system class diagram (Part 6 of 6: workload, study planning, and notifications)**

# CHAPTER FOUR: SYSTEM ARCHITECTURE AND DESIGN

This chapter translates the requirements of Chapter Three into the architecture, AI model, security, class, database, and interface design used for implementation.

## 4.1 High-Level System Architecture

**Architectural pattern.** The system will use a **three-tier web architecture** with a separate service for the AI model. React provides the presentation tier; Django and Django REST Framework implement application logic and APIs; and Supabase provides managed PostgreSQL storage. The Django backend is a modular monolith, which keeps deployment simple while separating the functional modules. The AI model runs in its own small Python service, so its trained models and advice rules can be replaced without changing the main application.

**Subsystem and block diagram.** Figure 4.1 shows the interaction between the presentation layer, application layer, AI model, and database layer.

```mermaid
flowchart TB
    U[Students, Registrar, Lecturers,<br/>and Department Heads] --> W[Web Browser]
    W <--> V[React Frontend<br/>Vercel]
    V <-->|HTTPS requests and JSON responses| A[Django REST Framework API<br/>Render]
    A --> P[Authentication and<br/>Authorization]
    A <--> S[Application Services]
    S <--> a[Student Data]
    S <--> b[Progress and<br/>Study Plans]
    S <--> c[Notifications]
    S <--> d[Curriculum, Schedule,<br/>and Entry Points]
    S <--> e[Predictions, Advice,<br/>Workload, and History]
    e <-->|Data and rules, results and advice| M[AI Model<br/>Prediction and Advice, Python]
    a <--> D[(Supabase PostgreSQL)]
    b <--> D
    c <--> D
    d <--> D
    e <--> D
```

**Figure 4.1: High-level system architecture**

- **Presentation layer:** The React application provides the screens of each role, collects input, and presents charts with Chart.js. It communicates with the backend over HTTPS and never connects directly to the database or the AI model.
- **Application layer:** Django and Django REST Framework expose the APIs and enforce the rules. The modules are accounts and access, student data and progress, prediction, advice, workload, and history, study plans, curriculum, academic schedule, past entry points, and notifications.
- **AI model:** A Python service built with FastAPI contains the prediction component, with the approved model versions, and the advice component, with the advice rules. It receives data without the name or student number, returns results, risk indicators, and advice, and stores no student data.
- **Database layer:** Supabase provides managed PostgreSQL storage for accounts, student-reported data, predictions, advice, plans, curricula, schedules, and audit records.
- **External interfaces:** An email service delivers verification and password-reset links. There is no connection to existing university systems.

**State chart diagrams.** The state charts describe the lifecycle of the core system entities.

Figure 4.2 shows a course entered by a student. The student makes every change.

```mermaid
stateDiagram-v2
    [*] --> Planned: Student adds a course
    [*] --> InProgress: Student adds a current course
    [*] --> Completed: Student adds a past course and grade
    Planned --> InProgress: Semester starts
    InProgress --> Completed: Student enters final grade
    InProgress --> Dropped: Student records a drop
    Planned --> Dropped: Student removes the course
    Completed --> [*]
    Dropped --> [*]
```

**Figure 4.2: Student course lifecycle**

Figure 4.3 shows a prediction request. A failed or rejected request produces no estimate.

```mermaid
stateDiagram-v2
    [*] --> Requested: Student requests prediction
    Requested --> Validating: Backend checks data and scope
    Validating --> Rejected: Data missing or not enabled
    Validating --> Running: Features sent to AI model
    Running --> Completed: Result and indicators stored
    Running --> Failed: Service or model error
    Rejected --> [*]
    Failed --> [*]
    Completed --> [*]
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

Figure 4.5 shows a selection-advice request. The lifecycle ends with advice, because placement is decided outside the system.

```mermaid
stateDiagram-v2
    [*] --> Draft: Student opens selection advice
    Draft --> Submitted: Student submits results and profile
    Submitted --> NeedsInformation: Required information missing
    NeedsInformation --> Submitted: Student completes information
    Submitted --> Comparing: Information is sufficient
    Comparing --> AdviceAvailable: AI model returns match scores and reasons
    Draft --> Cancelled: Student leaves the form
    AdviceAvailable --> [*]
    Cancelled --> [*]
```

**Figure 4.5: Selection-advice request lifecycle**

### 4.1.1 AI Model Design

**Approach.** The AI model has two components that work together. The prediction component is learned from data, and the advice component is a rule-based expert system. Together they predict the performance of a student, explain the reasons, and turn them into advice.

**Table 4.1: Components of the AI model**

| Component | Method | Input | Output |
|---|---|---|---|
| Prediction component | Supervised machine learning with explainable AI | Student-reported data and optional external factors | Course risk or estimated semester GPA, and risk indicators |
| Advice component | Rule-based expert system | Risk indicators, student-reported data, external factors, curriculum rules, difficulty labels, academic schedule, option criteria, and past entry points | Academic advice, workload analysis with course suggestions, study plan, or ordered selection options, with reasons |

The advice is not learned from data. Learning it would need many examples of earlier advice and its results, which are not available. Rules can also be reviewed by lecturers and always show why a piece of advice was given.

**Techniques of the prediction component.** Each technique has a different role.

**Table 4.2: Machine-learning techniques and their role**

| Technique | Role in the system |
|---|---|
| Supervised machine learning | The overall approach: the model learns from earlier examples whose final results are known. |
| Classification | Separates courses into at risk and not at risk (course-level prediction). |
| Regression | Estimates a number, the semester GPA (semester-level prediction). |
| Early warning intelligence | Compares the estimated risk with the approved threshold and warns the student while there is time to act. |
| Explainable artificial intelligence (XAI) | Produces the risk indicators, which show the inputs that raised or lowered the result. |

**Architecture of the AI model.** Figure 4.6 shows the parts of the AI model and their connection with the backend. The two components do not call each other. The backend compares the risk with the threshold, stores the result, and sends the latest risk indicators when advice is requested. Advice therefore also works when no prediction exists. The AI model loads only the approved model version and the advice rules, and it stores no student data.

```mermaid
flowchart TB
    D[Django Backend<br/>Collects and checks the data] -->|Prediction request| F
    D -->|Advice request with latest risk indicators| E
    D -->|Selection request| M
    subgraph PC[AI model: prediction component]
    F[Feature Preparation<br/>Up to ten checked inputs] --> C[Classification Model<br/>Course at risk or not at risk]
    F --> R[Regression Model<br/>Estimated semester GPA]
    C --> X[Explainable AI, SHAP<br/>Risk indicators]
    R --> X
    end
    subgraph AC[AI model: advice component]
    E[Rule Engine<br/>Academic, workload, and study-plan advice]
    M[Selection Calculator<br/>Match score and entry point estimate]
    end
    V[Approved Model Version<br/>From supervised learning on past data] --> C
    V --> R
    K[Advice Rules<br/>Reviewed, with version] --> E
    K --> M
    X -->|Result and risk indicators| B[Django Backend<br/>Checks the early warning threshold and stores the history]
    E -->|Advice with reasons| B
    M -->|Ordered options with reasons| B
    B --> U[Student Workspace<br/>Estimates, warnings, and advice]
    B --> L[Lecturer Workspace<br/>History of own courses]
```

**Figure 4.6: Architecture of the AI model**

**Prediction tasks.** Two separate models are built, one for each task. A course counts as at risk when its final grade is below C (C-, D, Fx, or F). The department will confirm this definition before training.

**Table 4.3: Prediction tasks**

| Item | Course level | Semester level |
|---|---|---|
| Question answered | Is the student at risk in this course? | What GPA is the student likely to get this semester? |
| Learning type | Classification | Regression |
| Output | At risk or not at risk, with a probability | Estimated semester GPA from 0.00 to 4.00 |
| Known result used for training | Final grade of the course: below C is at risk | Semester GPA |
| Prediction point | After at least one assessment mark is known and before the final examination | After assessment marks are known in the courses of the semester and before the final examinations |
| Evaluation measures | Precision, recall, F1-score, and confusion matrix | MAE and RMSE |

**Training data.** The model learns from earlier students and not from the students who use the system. Two sources are planned (Section 1.7): anonymous academic records requested from the university, and an anonymous survey of students about a course they have completed. University records are expected to contain marks and grades but not study hours, attendance, busiest weeks, or external factors, so the survey is needed for these. The two sources will not be joined for individual students. No training data have been collected yet, so no model has been trained and no accuracy is claimed.

**Input features.** Ten inputs are used, and all of them are known before the final examination. Most are calculated by the system, so the student only selects the study hours, attendance, and external factors. The semester-level model uses the same inputs averaged over the courses of the semester, together with the number of difficult courses. Name, student number, sex, and place of origin are not used.

**Table 4.4: Input features of the prediction component**

| No. | Input feature | How the system obtains it | Expected in training data from |
|---:|---|---|---|
| 1 | Marks so far, as a percentage of the marks available | Calculated from the entered marks | University records and survey |
| 2 | Share of the course already marked | Calculated from the assessment weights | University records and survey |
| 3 | CGPA before the semester | Entered semester results | University records and survey |
| 4 | Course difficulty: easy 1, medium 2, hard 3 | Label of the department | Label of the department |
| 5 | Attempt number of the course | Counted from the history of the student and confirmed | University records and survey |
| 6 | Total credit hours of the semester | Calculated from the courses | University records and survey |
| 7 | Busiest week: most assignments, projects, tests, and examinations due in any seven days | Calculated from deadlines and the examination timetable | Survey |
| 8 | Weekly study hours for the course: 0-2, 3-5, 6-10, or more than 10 | Selected by the student | Survey |
| 9 | Class attendance: below 50%, 50-74%, 75-89%, or 90% and above | Selected by the student | Survey |
| 10 | External factors level: 0 none, 1 a little, 2 a lot, 3 very serious | Selected by the student (optional) | Survey |

**External factors.** The student ticks all factors that apply and selects one overall level. The prediction uses only the level, because few examples of each separate factor are expected. The advice component uses the ticked categories as well, because illness and financial pressure need different advice.

**Two feature sets.** The records-only model uses inputs 1 to 6, which can be found in university records. The full model uses all ten inputs and is trained with the survey data. The full model is used only if the survey gives enough complete responses and the model performs better than the records-only model on test data. Otherwise, inputs 7 to 10 are used only by the advice component, and the student is told that they did not affect the estimate.

**Amount of data.** As a planning guide, about ten at-risk examples are needed for each input. Ten inputs therefore need about 100 at-risk examples, or about 500 survey responses if one course in five is at risk. One student may answer for more than one course.

**Data preparation.** Duplicate and impossible records are removed, marks are converted to a common scale, missing values are handled with rules learned from the training data only, and categories are converted to numbers. Any information recorded after the prediction point, such as the final examination mark, is excluded to prevent data leakage. The usefulness of each input is then checked on the training data. An input that does not improve the result may be left out, and this is recorded in the evaluation summary of the model version.

**Candidate algorithms.** Algorithms available in scikit-learn (Pedregosa et al., 2011) will be compared. Simple models are included because the amount of data may be small and because they are easier to explain.

**Table 4.5: Candidate algorithms**

| Task | Candidate algorithm | Reason for including it |
|---|---|---|
| Course level | Logistic regression | Simple, gives a probability, and is easy to explain |
| Course level | Decision tree | Follows readable rules and handles non-linear relations |
| Course level | Random forest | Combines many trees and is usually more stable than one tree |
| Semester level | Linear regression | Simple and easy to explain |
| Semester level | Random forest regression | Can represent non-linear relations |

**Training and evaluation.** The records are divided into training and test sets so that records with the same student code are never in both. Candidate algorithms are compared with cross-validation on the training set, and the selected model is measured once on the test set. Class weights are considered if few examples are at risk. The classification model is compared with a baseline that always predicts the larger class, and the regression model with a baseline that repeats the previous semester GPA. Recall for the at-risk class receives special attention because a missed student receives no warning, while precision is monitored to avoid unnecessary warnings.

**Early warning.** The course-level model gives a probability of risk. A warning is raised when the probability reaches the risk threshold of the approved model version. The threshold is selected on validation data from the balance between missed students and false warnings, and it is stored with the model version. The warning appears with its reasons and with a link to request advice.

**Explainable AI and risk indicators.** The contribution of each feature to a result is calculated with SHAP (Lundberg & Lee, 2017), and the largest contributions are shown as risk indicators in plain words, for example that a low mark in the first test raised the risk. A risk indicator describes how the model used the input. It does not prove the cause of a difficulty, and the interface states this.

**Advice component.** The advice component receives the result of the prediction component with the other information of the student. It follows these steps: collect the facts, find the advice rules whose conditions are met, order the matching rules by importance, and return the advice with the facts that led to it. The table below shows examples. The final rules will be reviewed with lecturers and departments.

**Table 4.6: Examples of advice rules**

| Condition | Advice |
|---|---|
| The course is at risk and a low early mark is a main risk indicator | Plan extra study sessions before the next assessment and speak with the course lecturer. |
| A stated illness is a main risk indicator or has a high level of effect | Speak with the lecturer about missed work, reduce the weekly study tasks, and contact a responsible person for support. |
| Too many difficult courses in one semester while the add and drop period is open | Drop one difficult course, add an easier suitable course, and take the dropped course when it is next offered. |
| The busiest week has many deadlines | Start the largest task earlier and spread the work over the weeks before. |
| Attendance is low and the course is at risk | Attend the remaining classes and ask the lecturer about missed topics. |
| Too many difficult courses after the add and drop period | Keep the courses and follow a study plan that gives the difficult courses more time. |
| A planned course has a prerequisite that has not been passed | Take the prerequisite first. |
| No rule applies or the information conflicts | Speak with the lecturer or department. |

For students outside the prediction scope, or when no prediction exists, the advice component uses the student-reported data and curriculum rules only.

**Workload advice.** The department head labels each course as easy, medium, or hard. The advice component uses these labels with the credit hours, deadlines, and schedule of the semester. When the limits for difficult courses or credit hours are passed, it looks for a course change and applies these checks in order:

1. The add and drop period is still open.
2. The course to be dropped is chosen so that later courses which require it are delayed as little as possible.
3. The course to be added is easier, is offered in the same semester, and belongs to the curriculum of the student.
4. The student has passed the prerequisites of the course to be added.
5. The total credit hours stay within the minimum and maximum allowed.
6. The class and examination times of the new course do not overlap with the other courses.

If a check fails, the next possible course is tried. If no change is possible, the advice is a study plan for the semester. The table below shows an example with fictional labels.

**Table 4.7: Example of workload advice**

| Course of the semester | Difficulty label | Suggestion | Reason |
|---|---|---|---|
| Compiler Design | Hard | Keep | A later course requires it. |
| Machine Learning | Hard | Drop and take when next offered | No later course requires it, and two difficult courses are taken together. |
| Computer Graphics | Medium | Keep | It does not add to the problem. |
| An easier course offered this semester | Easy | Add | Its prerequisites are passed and the credit hours stay within the limits. |

Workload advice is most useful at the start of a semester, before any mark is known. It therefore does not need a prediction, but it considers earlier results and external factors, and it also uses a prediction when one exists. The number of difficult courses allowed and the credit limits are configurable and will be confirmed with the department.

**Study-plan advice.** The advice component places the tasks of the student in the available study times. Tasks with near deadlines, difficult courses, and courses at risk are placed first. The resting time stated by the student is kept free, and the student is warned when it is short. Resting time is not used for prediction because past students cannot be expected to remember it correctly. The student can change the plan.

**Selection advice.** Selection advice answers two separate questions: whether an option suits the student (match), and whether the student is likely to have enough points (entry level). The two results are never mixed into one number.

The student selects up to three interests, three strengths, and three weaknesses from one list of topics, such as mathematics, physics, computers, drawing, and problem solving. Each option has result subjects with weights and a list of related topics. The match score is calculated as follows:

Match = 50% results + 30% interests matched + 20% strengths matched - 10 points if a stated weakness is important for the option

Interests matched is the share of the student's interests that belong to the option. Strengths matched is the share of the main strengths of the option that the student has. A score below 0 is shown as 0.

When a first-year student enters both Grade 12 and first-semester results, each counts for half of the results part. When a Pre-Engineering student enters both semesters, the second semester counts for 60% and the first for 40%. All weights are configurable and will be confirmed with the departments. The table below shows an example with fictional weights for a student with mathematics 80, physics 60, programming 85, and drawing 55, who is interested in computers and problem solving, is strong in mathematics, and is weak in drawing.

**Table 4.8: Example of a match score**

| Part | Electrical Engineering | Civil Engineering |
|---|---|---|
| Result subjects and weights | Mathematics 40%, physics 40%, programming 20% | Mathematics 40%, physics 30%, drawing 30% |
| Results (50%) | 73.0 x 0.5 = 36.5 | 66.5 x 0.5 = 33.3 |
| Interests (30%) | 2 of 2 matched = 30.0 | 1 of 2 matched = 15.0 |
| Main strengths of the option | Mathematics, physics | Mathematics, drawing |
| Strengths (20%) | 1 of 2 matched = 10.0 | 1 of 2 matched = 10.0 |
| Weakness | None important = 0 | Drawing is important = -10.0 |
| Match score | 76.5% | 48.3% |

**Entry point estimate.** The registrar provides the entry points of earlier years. Newer years count more: for three years, the weights are 1, 2, and 3. The range is the estimate plus or minus the largest change between two consecutive years. Only years measured in the same way as the current year are used, because, for example, a Grade 12 total cannot be averaged with a CGPA. With fewer than three comparable years, the past entry points are shown without an estimate. A weighted average is used instead of machine learning because a few yearly values are too little for training. The table below continues the example with fictional entry points for a student with 3.40 points.

**Table 4.9: Example of an entry point estimate**

| Step | Electrical Engineering | Civil Engineering |
|---|---|---|
| Entry points of the last three years | 3.10, 3.20, 3.25 | 3.40, 3.45, 3.50 |
| Estimate | (3.10 x 1 + 3.20 x 2 + 3.25 x 3) / 6 = 3.21 | (3.40 x 1 + 3.45 x 2 + 3.50 x 3) / 6 = 3.47 |
| Largest yearly change | 0.10 | 0.05 |
| Estimated range | 3.11 to 3.31 | 3.42 to 3.52 |
| Result for 3.40 points | Above the range | Below the range |

The options are ordered by match score, and the entry level is shown beside each one. The estimate is always labelled as an estimate and does not promise admission.

**Versions.** Each approved model version is stored with its algorithm, feature set, threshold, evaluation results, and training date. Every prediction keeps the version that produced it. A new version is trained when new approved data become available and replaces the current one only if it performs better. The advice rules also have a version, which is kept with each piece of advice.

**Workflow.** Figure 4.7 shows how the prediction component is prepared and how both components are used for a request.

```mermaid
flowchart TB
    subgraph T[Training, before use]
    A[Anonymous university records] --> C[Clean and prepare data]
    B[Anonymous student survey] --> C
    C --> D[Split into training and test sets]
    D --> S[Check which inputs are useful]
    S --> E[Train and compare candidate algorithms]
    E --> F[Evaluate on test set]
    F --> G{Better than the baseline?}
    G -->|No| H[Keep prediction disabled or improve data]
    G -->|Yes| I[Approve model version and threshold]
    end
    subgraph P[Prediction and advice, for each request]
    J[Student-reported data and optional external factors] --> K[Validate and prepare features]
    K --> L[Classify course risk or estimate semester GPA]
    L --> M[Calculate risk indicators]
    M --> N[Show estimate, reasons, and any early warning]
    N --> O[Match results, factors, curriculum, difficulty, and schedule with advice rules when advice is requested]
    O --> Q[Show advice with reasons]
    end
    I --> L
```

**Figure 4.7: AI model training, prediction, and advice workflow**

## 4.2 Security Architecture and Deployment Plan

**Security controls.** The following controls protect the system:

- **Authentication:** Students register with a verified email address, and staff accounts are created during system setup. Django session authentication is used with Secure and HttpOnly cookies and CSRF protection. Passwords are stored only as salted hashes, login attempts are rate-limited, and password reset uses time-limited tokens.
- **Authorization:** The backend checks the role, the ownership of the record, and, for lecturers, the sections listed in the published timetable on every request, as shown in the table below.
- **Protection of external factors:** External factors are returned only to the student who entered them. They are included in the history shown to a lecturer only when the student has chosen to share them. A risk indicator or advice based on a factor that is not shared is shown to the lecturer as a private reason, without its content.
- **Protection of the AI model:** The service accepts requests only from the backend by means of a secret key and receives no name or student number.
- **Input sanitization:** All input and uploaded files are validated on the server for required fields, data types, allowed values, and relationships, and error messages do not expose internal details.
- **Encryption:** HTTPS protects traffic between the browser, frontend, backend, and AI model, and the database connection uses TLS. Secrets are kept in server-side environment variables.
- **Query parameterization:** Database access uses the Django ORM, which parameterizes queries dynamically; SQL statements are not built from user input.
- **Audit logging:** Login, publication of a curriculum or schedule, change of entry points, model approval, and each access of a lecturer to a student's history are recorded in protected audit logs.

**Table 4.10: User roles and permitted operations**

| Role | Permitted operations | Not permitted |
|---|---|---|
| Student | Enter, correct, and delete own data; request predictions and advice, including workload and study-plan advice; manage own study plan; view own history, progress, and notifications | View data of another student |
| Registrar | Enter, publish, and update the academic schedule; provide past entry points | View student data, predictions, or advice |
| Lecturer / Instructor | View course-level predictions and advice of students in the sections listed under the lecturer's name | View other courses, semester-level predictions, selection advice, or external factors that are not shared |
| Department Head | Publish the curriculum and difficulty labels of own department | View predictions, advice, or external factors of individual students |

**Deployment strategy.** Figure 4.8 shows the planned deployment.

```mermaid
flowchart TB
    U[User Browser] -->|HTTPS| V[Vercel<br/>React Frontend]
    V -->|HTTPS REST API| R[Render<br/>Django REST Framework Backend]
    R -->|HTTPS with secret key| M[Render<br/>AI Model, Python Service]
    R -->|TLS| D[(Supabase<br/>PostgreSQL)]
    R --> E[Email Service]
    G[GitHub Repository] -->|Deploy frontend| V
    G -->|Deploy backend| R
    G -->|Deploy model and rules| M
```

**Figure 4.8: Planned deployment architecture**

- **Hosting platform:** The React frontend is hosted on Vercel, the Django backend and the AI model on Render, and the PostgreSQL database on Supabase. Development, testing, and production use separate configurations.
- **Containerization:** Docker is not part of the initial plan because the hosting platforms provide native build and runtime services.
- **CI/CD pipeline:** Source code is kept on GitHub. Changes are reviewed through pull requests, tests run before merging, and Vercel and Render deploy from the configured branches. A failed release is rolled back to the last working version.
- **Web server configuration:** HTTPS termination and public web serving are provided by the hosting platforms, so a self-managed Nginx or Apache server is not required.
- **System setup:** The project team creates the staff accounts, loads the field and Pre-Engineering department information from published university sources, and deploys the approved model version and advice rules before the system is used.
- **Backup and recovery:** Database backup uses the facilities available under the selected Supabase plan, and restoration will be tested where the plan permits.

## 4.3 Class Modeling (Object-Oriented Design)

The class model shows the domain and system classes, their attributes, methods, visibility, and relationships. Private members (-) hold identifiers and sensitive data, protected members (#) hold values changed only through class methods, and public members (+) are other attributes and operations. Student and Staff inherit from User; compositions, aggregations, and associations are shown with their multiplicities.

The design refines the analysis classes of Chapter Three. Registrar, Lecturer, and DepartmentHead become Staff with a Role, because one person may have more than one role. Curriculum becomes Programme, CurriculumVersion, and CurriculumCourse, with Prerequisite for the rules between courses. AcademicSchedule becomes AcademicPeriod and ScheduleEvent. The prediction component of AIModel becomes PredictionModel and ModelVersion, while its advice component is identified by the rule version stored with each piece of advice. Prediction becomes PredictionRequest and PredictionResult. Advice becomes AdviceRecord, WorkloadAnalysis becomes WorkloadRecord, CourseSuggestion becomes CourseLoadSuggestion, and StudyTask becomes StudyPlanItem. PastEntryPoint becomes EntryPoint. The results, interests, strengths, and weaknesses of a SelectionRequest are stored in SelectionResultInput and SelectionProfileItem, and the criteria of a SelectionOption in OptionCriterion. UserRole, LecturerAssignment, ExternalFactorCategory, StudyAvailability, and AuditLog are added for implementation. Figure 4.9 is presented in parts for readability; a class shown without attributes is defined in another part.

```mermaid
classDiagram
    class User {
        -UUID userId
        +string email
        +string fullName
        -string passwordHash
        #string accountStatus
        +datetime createdAt
        +login() bool
        +logout() void
        +resetPassword() void
    }
    class Role {
        -UUID roleId
        +string roleName
        +hasPermission(action) bool
    }
    class UserRole {
        -UUID userId
        -UUID roleId
        +assign() void
    }
    class Student {
        -UUID studentId
        +string studentNumber
        +int admissionYear
        +string studyStage
        +datetime visibilityAcceptedAt
        +updateProfile() void
        +viewHistory() List
    }
    class Staff {
        -UUID staffId
        +string jobTitle
        +updateProfile() void
    }
    User <|-- Student
    User <|-- Staff
    User "1" *-- "0..*" UserRole : role assignments
    Role "1" -- "0..*" UserRole : assigned role
```

**Figure 4.9: Main object-oriented class model (Part 1 of 15: accounts and roles)**

```mermaid
classDiagram
    class Department {
        -UUID departmentId
        +string code
        +string name
        +bool predictionEnabled
        +isPredictionEnabled() bool
    }
    class Programme {
        -UUID programmeId
        +string name
        +currentCurriculum() CurriculumVersion
    }
    class CurriculumVersion {
        -UUID curriculumVersionId
        +string versionLabel
        +int effectiveYear
        #string status
        +publish() void
        +retire() void
    }
    class Staff
    class Student
    Department "1" o-- "1..*" Programme : offers
    Programme "1" *-- "1..*" CurriculumVersion : has versions
    Staff "0..1" -- "0..*" CurriculumVersion : publishes
    CurriculumVersion "0..1" -- "0..*" Student : applies to
    Department "0..1" -- "0..*" Staff : employs
```

**Figure 4.9: Main object-oriented class model (Part 2 of 15: programmes and curriculum versions)**

```mermaid
classDiagram
    class CurriculumCourse {
        -UUID curriculumVersionId
        -UUID courseId
        +int yearLevel
        +int semester
        +bool isRequired
        +string difficultyLabel
        +isRequired() bool
    }
    class Course {
        -UUID courseId
        +string courseCode
        +string title
        +int creditHours
        +getPrerequisites() List
    }
    class Prerequisite {
        -UUID courseId
        -UUID prerequisiteCourseId
        +isSatisfied(student) bool
    }
    class CurriculumVersion
    CurriculumVersion "1" *-- "1..*" CurriculumCourse : contains
    Course "1" -- "0..*" CurriculumCourse : included as
    Course "1" -- "0..*" Prerequisite : requires
    Course "1" -- "0..*" Prerequisite : required for
```

**Figure 4.9: Main object-oriented class model (Part 3 of 15: courses and prerequisites)**

```mermaid
classDiagram
    class AcademicPeriod {
        -UUID academicPeriodId
        +string academicYear
        +int semester
        +date startDate
        +date endDate
        +date addDropDeadline
        #string status
        +publish() void
        +isOpen() bool
    }
    class CourseOffering {
        -UUID courseOfferingId
        +string section
        +getStudents() List
    }
    class LecturerAssignment {
        -UUID courseOfferingId
        -UUID staffId
        +datetime linkedAt
        +isActive() bool
    }
    class ScheduleEvent {
        -UUID scheduleEventId
        +string eventType
        +string title
        +datetime startsAt
        +datetime endsAt
        +string room
        +overlaps(event) bool
    }
    class Course
    class Staff
    Course "1" -- "0..*" CourseOffering : offered as
    AcademicPeriod "1" -- "0..*" CourseOffering : schedules
    AcademicPeriod "1" *-- "0..*" ScheduleEvent : contains
    CourseOffering "0..1" -- "0..*" ScheduleEvent : has events
    CourseOffering "1" *-- "0..*" LecturerAssignment : taught through
    Staff "1" -- "0..*" LecturerAssignment : teaches
    Staff "0..1" -- "0..*" AcademicPeriod : publishes
```

**Figure 4.9: Main object-oriented class model (Part 4 of 15: course offerings and academic schedule)**

```mermaid
classDiagram
    class StudentCourse {
        -UUID studentCourseId
        +int attemptNumber
        +string studyHoursRange
        +string attendanceRange
        #string courseStatus
        #string finalGrade
        +decimal gradePoint
        +addMark() void
        +complete(grade) void
        +drop() void
    }
    class AssessmentMark {
        -UUID assessmentMarkId
        +string assessmentType
        +decimal weight
        +decimal mark
        +datetime dueAt
        +isGraded() bool
    }
    class Student
    class CourseOffering
    Student "1" *-- "0..*" StudentCourse : enters
    CourseOffering "1" -- "0..*" StudentCourse : taken as
    StudentCourse "1" *-- "0..*" AssessmentMark : has marks
```

**Figure 4.9: Main object-oriented class model (Part 5 of 15: student courses and marks)**

```mermaid
classDiagram
    class SemesterResult {
        -UUID semesterResultId
        +decimal semesterGpa
        +decimal cgpa
        +int creditsTaken
        +isValid() bool
    }
    class ExternalFactor {
        -UUID externalFactorId
        -int impactLevel
        +bool shareWithLecturer
        +share() void
        +withdraw() void
    }
    class ExternalFactorCategory {
        -UUID externalFactorId
        -string category
        +label() string
    }
    class Student
    class AcademicPeriod
    Student "1" *-- "0..*" SemesterResult : reports
    AcademicPeriod "1" -- "0..*" SemesterResult : covers
    Student "1" *-- "0..*" ExternalFactor : may report
    ExternalFactor "1" *-- "0..*" ExternalFactorCategory : includes
    AcademicPeriod "1" -- "0..*" ExternalFactor : applies in
```

**Figure 4.9: Main object-oriented class model (Part 6 of 15: semester results and external factors)**

```mermaid
classDiagram
    class PredictionModel {
        -UUID predictionModelId
        +string taskType
        +string learningType
        +string targetDefinition
        +approvedVersion() ModelVersion
    }
    class ModelVersion {
        -UUID modelVersionId
        +string versionLabel
        +string algorithm
        +string featureSet
        +decimal riskThreshold
        +json evaluationSummary
        #bool isApproved
        +datetime trainedAt
        +approve() void
        +evaluate() Metrics
    }
    PredictionModel "1" *-- "1..*" ModelVersion : has versions
```

**Figure 4.9: Main object-oriented class model (Part 7 of 15: prediction models)**

```mermaid
classDiagram
    class PredictionRequest {
        -UUID predictionRequestId
        -json inputSnapshot
        #string requestStatus
        +datetime requestedAt
        +validate() bool
        +submit() void
        +cancel() void
    }
    class ModelVersion
    class Student
    class AcademicPeriod
    class StudentCourse
    ModelVersion "0..1" -- "0..*" PredictionRequest : executes
    Student "1" -- "0..*" PredictionRequest : requests
    AcademicPeriod "1" -- "0..*" PredictionRequest : targets period
    StudentCourse "0..1" -- "0..*" PredictionRequest : targets course
```

**Figure 4.9: Main object-oriented class model (Part 8 of 15: prediction requests)**

```mermaid
classDiagram
    class PredictionResult {
        -UUID predictionResultId
        +string riskClass
        +decimal riskProbability
        +decimal predictedGpa
        #bool isEarlyWarning
        +datetime createdAt
        +raiseWarning() void
    }
    class RiskIndicator {
        -UUID riskIndicatorId
        +string featureName
        +string direction
        +decimal contribution
        +bool isExternal
        +toText() string
    }
    class AdviceRecord {
        -UUID adviceRecordId
        +string topic
        +string adviceText
        +string ruleBasis
        +bool usesExternalFactor
        +string ruleVersion
        +datetime createdAt
        +explain() string
    }
    class PredictionRequest
    class Student
    class StudentCourse
    PredictionRequest "1" *-- "0..1" PredictionResult : produces
    PredictionResult "1" *-- "0..*" RiskIndicator : explained by
    Student "1" -- "0..*" AdviceRecord : receives
    StudentCourse "0..1" -- "0..*" AdviceRecord : concerns
    PredictionResult "0..1" -- "0..*" AdviceRecord : supports
```

**Figure 4.9: Main object-oriented class model (Part 9 of 15: prediction results, risk indicators, and advice)**

```mermaid
classDiagram
    class WorkloadRecord {
        -UUID workloadRecordId
        +int totalCredits
        +int busiestWeekItems
        +string loadLevel
        +json findings
        +string ruleVersion
        +datetime createdAt
        +explain() string
    }
    class CourseLoadSuggestion {
        -UUID courseLoadSuggestionId
        +string action
        +string reason
        +explain() string
    }
    class Student
    class AcademicPeriod
    class CourseOffering
    Student "1" -- "0..*" WorkloadRecord : has
    AcademicPeriod "1" -- "0..*" WorkloadRecord : analyzed in
    WorkloadRecord "1" *-- "0..*" CourseLoadSuggestion : suggests
    CourseOffering "1" -- "0..*" CourseLoadSuggestion : concerns
```

**Figure 4.9: Main object-oriented class model (Part 10 of 15: workload advice)**

```mermaid
classDiagram
    class StudyPlan {
        -UUID studyPlanId
        +string title
        +decimal restingHours
        +string ruleVersion
        +suggest() void
        +progress() float
    }
    class StudyPlanItem {
        -UUID studyPlanItemId
        +string task
        +datetime plannedStart
        +int durationMinutes
        #string itemStatus
        +start() void
        +complete() void
        +defer(date) void
    }
    class StudyAvailability {
        -UUID studyAvailabilityId
        +int dayOfWeek
        +time startTime
        +time endTime
        +overlaps(slot) bool
    }
    class Student
    class AcademicPeriod
    class StudentCourse
    Student "1" *-- "0..*" StudyPlan : owns
    AcademicPeriod "1" -- "0..*" StudyPlan : planned in
    StudyPlan "1" *-- "0..*" StudyPlanItem : contains
    StudentCourse "0..1" -- "0..*" StudyPlanItem : relates to
    Student "1" *-- "0..*" StudyAvailability : sets
```

**Figure 4.9: Main object-oriented class model (Part 11 of 15: study plans)**

```mermaid
classDiagram
    class SelectionRequest {
        -UUID selectionRequestId
        +int stage
        +string stream
        +decimal studentPoints
        #string requestStatus
        +datetime createdAt
        +validate() bool
        +submit() void
    }
    class SelectionResultInput {
        -UUID selectionResultInputId
        +string resultSource
        +string subject
        +decimal score
        +decimal maximumScore
        +normalized() float
    }
    class SelectionProfileItem {
        -UUID selectionProfileItemId
        +string itemType
        +string topic
        +describe() string
    }
    class Student
    Student "1" -- "0..*" SelectionRequest : submits
    SelectionRequest "1" *-- "1..*" SelectionResultInput : includes
    SelectionRequest "1" *-- "1..*" SelectionProfileItem : describes
```

**Figure 4.9: Main object-oriented class model (Part 12 of 15: selection requests)**

```mermaid
classDiagram
    class SelectionOption {
        -UUID selectionOptionId
        +int stage
        +string name
        +string description
        +string requiredStream
        +string sourceNote
        +bool isActive
        +matches(request) float
    }
    class OptionCriterion {
        -UUID optionCriterionId
        +string criterionType
        +string criterionValue
        +decimal minimumScore
        +decimal weight
        +score(request) float
    }
    class EntryPoint {
        -UUID entryPointId
        +int entryYear
        +decimal points
        +decimal maximumPoints
        +string measurement
        +isComparable(measurement) bool
    }
    class Staff
    SelectionOption "1" *-- "1..*" OptionCriterion : described by
    SelectionOption "1" *-- "0..*" EntryPoint : has past
    Staff "1" -- "0..*" EntryPoint : provides
```

**Figure 4.9: Main object-oriented class model (Part 13 of 15: selection options and entry points)**

```mermaid
classDiagram
    class SelectionAdvice {
        -UUID selectionAdviceId
        +int rankOrder
        +decimal matchScore
        +decimal entryEstimateLow
        +decimal entryEstimateHigh
        +string entryResult
        +string reasons
        +string ruleVersion
        +explain() string
    }
    class SelectionRequest
    class SelectionOption
    SelectionRequest "1" *-- "0..*" SelectionAdvice : produces
    SelectionOption "1" -- "0..*" SelectionAdvice : advised as
```

**Figure 4.9: Main object-oriented class model (Part 14 of 15: selection advice results)**

```mermaid
classDiagram
    class Notification {
        -UUID notificationId
        +string notificationType
        +string message
        #bool isRead
        +datetime createdAt
        +markAsRead() void
    }
    class AuditLog {
        -UUID auditLogId
        +string action
        +string entityType
        +UUID entityId
        +datetime createdAt
        +record() void
    }
    class Student
    class User
    Student "1" -- "0..*" Notification : receives
    User "0..1" -- "0..*" AuditLog : performs
```

**Figure 4.9: Main object-oriented class model (Part 15 of 15: administration)**

## 4.4 Database Design / Persistent Storage Design

The system will use **Supabase managed PostgreSQL** as its persistent relational database. The logical design is relational and follows normalization principles. Tables are organized around distinct entities, with primary keys identifying records and foreign keys enforcing relationships. Repeated or multi-valued information is represented through related tables rather than duplicated in a single field.

The logical entity User is implemented in PostgreSQL under a non-reserved table name (for example app_user), because user is a reserved word; if Django's custom user model is used, its table name is set explicitly. Logical names are used throughout this chapter.

### 4.4.1 Entity-Relationship Diagram (ERD)

Figure 4.10 shows the entities, primary keys, foreign keys, and cardinalities. It is presented in parts for readability; an entity shown without attributes is defined in another part.

```mermaid
erDiagram
    USER {
        uuid user_id PK
        varchar email UK
        varchar full_name
        varchar password_hash
        varchar account_status
        timestamptz created_at
    }
    ROLE {
        uuid role_id PK
        varchar role_name UK
    }
    USER_ROLE {
        uuid user_id PK, FK
        uuid role_id PK, FK
    }
    STUDENT {
        uuid student_id PK, FK
        varchar student_number UK
        uuid curriculum_version_id FK
        smallint admission_year
        varchar study_stage
        timestamptz visibility_accepted_at
    }
    STAFF {
        uuid staff_id PK, FK
        uuid department_id FK
        varchar job_title
    }
    USER ||--o| STUDENT : "is"
    USER ||--o| STAFF : "is"
    USER ||--o{ USER_ROLE : "role assignments"
    ROLE ||--o{ USER_ROLE : "assigned role"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 1 of 15: accounts and roles)**

```mermaid
erDiagram
    DEPARTMENT {
        uuid department_id PK
        varchar code UK
        varchar name
        boolean prediction_enabled
    }
    PROGRAMME {
        uuid programme_id PK
        uuid department_id FK
        varchar name
    }
    CURRICULUM_VERSION {
        uuid curriculum_version_id PK
        uuid programme_id FK
        uuid published_by FK
        varchar version_label
        smallint effective_year
        varchar status
    }
    DEPARTMENT ||--|{ PROGRAMME : "offers"
    PROGRAMME ||--|{ CURRICULUM_VERSION : "has versions"
    STAFF |o--o{ CURRICULUM_VERSION : "publishes"
    CURRICULUM_VERSION |o--o{ STUDENT : "applies to"
    DEPARTMENT |o--o{ STAFF : "employs"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 2 of 15: programmes and curriculum versions)**

```mermaid
erDiagram
    CURRICULUM_COURSE {
        uuid curriculum_version_id PK, FK
        uuid course_id PK, FK
        smallint year_level
        smallint semester
        boolean is_required
        varchar difficulty_label
    }
    COURSE {
        uuid course_id PK
        varchar course_code UK
        varchar title
        smallint credit_hours
    }
    PREREQUISITE {
        uuid course_id PK, FK
        uuid prerequisite_course_id PK, FK
    }
    CURRICULUM_VERSION ||--|{ CURRICULUM_COURSE : "contains"
    COURSE ||--o{ CURRICULUM_COURSE : "included as"
    COURSE ||--o{ PREREQUISITE : "requires"
    COURSE ||--o{ PREREQUISITE : "required for"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 3 of 15: courses and prerequisites)**

```mermaid
erDiagram
    ACADEMIC_PERIOD {
        uuid academic_period_id PK
        uuid published_by FK
        varchar academic_year
        smallint semester
        date start_date
        date end_date
        date add_drop_deadline
        varchar status
    }
    COURSE_OFFERING {
        uuid course_offering_id PK
        uuid course_id FK
        uuid academic_period_id FK
        varchar section
    }
    LECTURER_ASSIGNMENT {
        uuid course_offering_id PK, FK
        uuid staff_id PK, FK
        timestamptz linked_at
    }
    SCHEDULE_EVENT {
        uuid schedule_event_id PK
        uuid academic_period_id FK
        uuid course_offering_id FK
        varchar event_type
        varchar title
        timestamptz starts_at
        timestamptz ends_at
        varchar room
    }
    COURSE ||--o{ COURSE_OFFERING : "offered as"
    ACADEMIC_PERIOD ||--o{ COURSE_OFFERING : "schedules"
    ACADEMIC_PERIOD ||--o{ SCHEDULE_EVENT : "contains"
    COURSE_OFFERING |o--o{ SCHEDULE_EVENT : "has events"
    COURSE_OFFERING ||--o{ LECTURER_ASSIGNMENT : "taught through"
    STAFF ||--o{ LECTURER_ASSIGNMENT : "teaches"
    STAFF |o--o{ ACADEMIC_PERIOD : "publishes"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 4 of 15: course offerings and academic schedule)**

```mermaid
erDiagram
    STUDENT_COURSE {
        uuid student_course_id PK
        uuid student_id FK
        uuid course_offering_id FK
        smallint attempt_number
        varchar study_hours_range
        varchar attendance_range
        varchar course_status
        varchar final_grade
        numeric grade_point
    }
    ASSESSMENT_MARK {
        uuid assessment_mark_id PK
        uuid student_course_id FK
        varchar assessment_type
        numeric weight
        numeric mark
        timestamptz due_at
    }
    STUDENT ||--o{ STUDENT_COURSE : "enters"
    COURSE_OFFERING ||--o{ STUDENT_COURSE : "taken as"
    STUDENT_COURSE ||--o{ ASSESSMENT_MARK : "has marks"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 5 of 15: student courses and marks)**

```mermaid
erDiagram
    SEMESTER_RESULT {
        uuid semester_result_id PK
        uuid student_id FK
        uuid academic_period_id FK
        numeric semester_gpa
        numeric cgpa
        smallint credits_taken
    }
    EXTERNAL_FACTOR {
        uuid external_factor_id PK
        uuid student_id FK
        uuid academic_period_id FK
        smallint impact_level
        boolean share_with_lecturer
    }
    EXTERNAL_FACTOR_CATEGORY {
        uuid external_factor_id PK, FK
        varchar category PK
    }
    STUDENT ||--o{ SEMESTER_RESULT : "reports"
    ACADEMIC_PERIOD ||--o{ SEMESTER_RESULT : "covers"
    STUDENT ||--o{ EXTERNAL_FACTOR : "may report"
    EXTERNAL_FACTOR ||--o{ EXTERNAL_FACTOR_CATEGORY : "includes"
    ACADEMIC_PERIOD ||--o{ EXTERNAL_FACTOR : "applies in"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 6 of 15: semester results and external factors)**

```mermaid
erDiagram
    PREDICTION_MODEL {
        uuid prediction_model_id PK
        varchar task_type UK
        varchar learning_type
        text target_definition
    }
    MODEL_VERSION {
        uuid model_version_id PK
        uuid prediction_model_id FK
        varchar version_label
        varchar algorithm
        varchar feature_set
        numeric risk_threshold
        jsonb evaluation_summary
        boolean is_approved
        timestamptz trained_at
    }
    PREDICTION_MODEL ||--|{ MODEL_VERSION : "has versions"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 7 of 15: prediction models)**

```mermaid
erDiagram
    PREDICTION_REQUEST {
        uuid prediction_request_id PK
        uuid student_id FK
        uuid model_version_id FK
        uuid academic_period_id FK
        uuid student_course_id FK
        jsonb input_snapshot
        varchar request_status
        timestamptz requested_at
    }
    MODEL_VERSION |o--o{ PREDICTION_REQUEST : "executes"
    STUDENT ||--o{ PREDICTION_REQUEST : "requests"
    ACADEMIC_PERIOD ||--o{ PREDICTION_REQUEST : "targets period"
    STUDENT_COURSE |o--o{ PREDICTION_REQUEST : "targets course"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 8 of 15: prediction requests)**

```mermaid
erDiagram
    PREDICTION_RESULT {
        uuid prediction_result_id PK
        uuid prediction_request_id FK
        varchar risk_class
        numeric risk_probability
        numeric predicted_gpa
        boolean is_early_warning
        timestamptz created_at
    }
    RISK_INDICATOR {
        uuid risk_indicator_id PK
        uuid prediction_result_id FK
        varchar feature_name
        varchar direction
        numeric contribution
        boolean is_external
    }
    ADVICE_RECORD {
        uuid advice_record_id PK
        uuid student_id FK
        uuid student_course_id FK
        uuid prediction_result_id FK
        varchar topic
        text advice_text
        text rule_basis
        boolean uses_external_factor
        varchar rule_version
        timestamptz created_at
    }
    PREDICTION_REQUEST ||--o| PREDICTION_RESULT : "produces"
    PREDICTION_RESULT ||--o{ RISK_INDICATOR : "explained by"
    STUDENT ||--o{ ADVICE_RECORD : "receives"
    STUDENT_COURSE |o--o{ ADVICE_RECORD : "concerns"
    PREDICTION_RESULT |o--o{ ADVICE_RECORD : "supports"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 9 of 15: prediction results, risk indicators, and advice)**

```mermaid
erDiagram
    WORKLOAD_RECORD {
        uuid workload_record_id PK
        uuid student_id FK
        uuid academic_period_id FK
        smallint total_credits
        smallint busiest_week_items
        varchar load_level
        jsonb findings
        varchar rule_version
        timestamptz created_at
    }
    COURSE_LOAD_SUGGESTION {
        uuid course_load_suggestion_id PK
        uuid workload_record_id FK
        uuid course_offering_id FK
        varchar action
        text reason
    }
    STUDENT ||--o{ WORKLOAD_RECORD : "has"
    ACADEMIC_PERIOD ||--o{ WORKLOAD_RECORD : "analyzed in"
    WORKLOAD_RECORD ||--o{ COURSE_LOAD_SUGGESTION : "suggests"
    COURSE_OFFERING ||--o{ COURSE_LOAD_SUGGESTION : "concerns"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 10 of 15: workload advice)**

```mermaid
erDiagram
    STUDY_PLAN {
        uuid study_plan_id PK
        uuid student_id FK
        uuid academic_period_id FK
        varchar title
        numeric resting_hours
        varchar rule_version
    }
    STUDY_PLAN_ITEM {
        uuid study_plan_item_id PK
        uuid study_plan_id FK
        uuid student_course_id FK
        varchar task
        timestamptz planned_start
        smallint duration_minutes
        varchar item_status
    }
    STUDY_AVAILABILITY {
        uuid study_availability_id PK
        uuid student_id FK
        smallint day_of_week
        time start_time
        time end_time
    }
    STUDENT ||--o{ STUDY_PLAN : "owns"
    ACADEMIC_PERIOD ||--o{ STUDY_PLAN : "planned in"
    STUDY_PLAN ||--o{ STUDY_PLAN_ITEM : "contains"
    STUDENT_COURSE |o--o{ STUDY_PLAN_ITEM : "relates to"
    STUDENT ||--o{ STUDY_AVAILABILITY : "sets"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 11 of 15: study plans)**

```mermaid
erDiagram
    SELECTION_REQUEST {
        uuid selection_request_id PK
        uuid student_id FK
        smallint stage
        varchar stream
        numeric student_points
        varchar request_status
        timestamptz created_at
    }
    SELECTION_RESULT_INPUT {
        uuid selection_result_input_id PK
        uuid selection_request_id FK
        varchar result_source
        varchar subject
        numeric score
        numeric maximum_score
    }
    SELECTION_PROFILE_ITEM {
        uuid selection_profile_item_id PK
        uuid selection_request_id FK
        varchar item_type
        varchar topic
    }
    STUDENT ||--o{ SELECTION_REQUEST : "submits"
    SELECTION_REQUEST ||--|{ SELECTION_RESULT_INPUT : "includes"
    SELECTION_REQUEST ||--|{ SELECTION_PROFILE_ITEM : "describes"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 12 of 15: selection requests)**

```mermaid
erDiagram
    SELECTION_OPTION {
        uuid selection_option_id PK
        smallint stage
        varchar name
        text description
        varchar required_stream
        varchar source_note
        boolean is_active
    }
    OPTION_CRITERION {
        uuid option_criterion_id PK
        uuid selection_option_id FK
        varchar criterion_type
        varchar criterion_value
        numeric minimum_score
        numeric weight
    }
    ENTRY_POINT {
        uuid entry_point_id PK
        uuid selection_option_id FK
        uuid provided_by FK
        smallint entry_year
        numeric points
        numeric maximum_points
        varchar measurement
    }
    SELECTION_OPTION ||--|{ OPTION_CRITERION : "described by"
    SELECTION_OPTION ||--o{ ENTRY_POINT : "has past"
    STAFF ||--o{ ENTRY_POINT : "provides"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 13 of 15: selection options and entry points)**

```mermaid
erDiagram
    SELECTION_ADVICE {
        uuid selection_advice_id PK
        uuid selection_request_id FK
        uuid selection_option_id FK
        smallint rank_order
        numeric match_score
        numeric entry_estimate_low
        numeric entry_estimate_high
        varchar entry_result
        text reasons
        varchar rule_version
    }
    SELECTION_REQUEST ||--o{ SELECTION_ADVICE : "produces"
    SELECTION_OPTION ||--o{ SELECTION_ADVICE : "advised as"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 14 of 15: selection advice results)**

```mermaid
erDiagram
    NOTIFICATION {
        uuid notification_id PK
        uuid student_id FK
        varchar notification_type
        text message
        boolean is_read
        timestamptz created_at
    }
    AUDIT_LOG {
        uuid audit_log_id PK
        uuid user_id FK
        varchar action
        varchar entity_type
        uuid entity_id
        timestamptz created_at
    }
    STUDENT ||--o{ NOTIFICATION : "receives"
    USER |o--o{ AUDIT_LOG : "performs"
```

**Figure 4.10: Conceptual entity relationship diagram (Part 15 of 15: administration)**

### 4.4.2 Relational Data Dictionary / Data Schema

The following tables specify the 40 tables of the database with their fields, data types, constraints, and descriptions.

**Table 4.11: Data dictionary: accounts and roles**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: User** |  |  |  |
| user_id | UUID | PK | Internal account identifier |
| email | VARCHAR(254) | UNIQUE, NOT NULL | Login name; verified for student accounts |
| full_name | VARCHAR(150) | NOT NULL | Name of the student or staff member |
| password_hash | VARCHAR(255) | NOT NULL | Salted password hash generated by Django |
| account_status | VARCHAR(20) | NOT NULL | Unverified, active, or suspended |
| created_at | TIMESTAMPTZ | NOT NULL | Account creation time |
| **Table: Role** |  |  |  |
| role_id | UUID | PK | Role identifier |
| role_name | VARCHAR(30) | UNIQUE, NOT NULL | Student, registrar, lecturer, or department head |
| **Table: UserRole** |  |  |  |
| user_id | UUID | PK, FK to User | Account |
| role_id | UUID | PK, FK to Role | Role given to the account |
| **Table: Student** |  |  |  |
| student_id | UUID | PK, FK to User | Student account |
| student_number | VARCHAR(30) | UNIQUE, NOT NULL | University student number |
| curriculum_version_id | UUID | FK to CurriculumVersion | Curriculum of the student's programme; empty until a programme is known |
| admission_year | SMALLINT | NOT NULL | Year of admission |
| study_stage | VARCHAR(25) | NOT NULL | First-year, Pre-Engineering, or programme student |
| visibility_accepted_at | TIMESTAMPTZ | NOT NULL | When the student accepted the visibility notice |
| **Table: Staff** |  |  |  |
| staff_id | UUID | PK, FK to User | Staff account |
| department_id | UUID | FK to Department | Department; empty for the registrar |
| job_title | VARCHAR(80) |  | Position of the staff member |

**Table 4.12: Data dictionary: curriculum**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: Department** |  |  |  |
| department_id | UUID | PK | Department identifier |
| code | VARCHAR(10) | UNIQUE, NOT NULL | CS, IT, or IS |
| name | VARCHAR(120) | NOT NULL | Department name |
| prediction_enabled | BOOLEAN | NOT NULL | Whether prediction is available |
| **Table: Programme** |  |  |  |
| programme_id | UUID | PK | Programme identifier |
| department_id | UUID | FK to Department, NOT NULL | Owning department |
| name | VARCHAR(150) | NOT NULL | Programme name |
| **Table: CurriculumVersion** |  |  |  |
| curriculum_version_id | UUID | PK | Curriculum version identifier |
| programme_id | UUID | FK to Programme, NOT NULL | Programme |
| published_by | UUID | FK to Staff | Department head who published it |
| version_label | VARCHAR(40) | NOT NULL | Name of the version |
| effective_year | SMALLINT | NOT NULL | First admission year it applies to |
| status | VARCHAR(20) | NOT NULL | Draft, published, or retired |
| **Table: CurriculumCourse** |  |  |  |
| curriculum_version_id | UUID | PK, FK to CurriculumVersion | Curriculum version |
| course_id | UUID | PK, FK to Course | Course |
| year_level | SMALLINT | NOT NULL | Year in which the course is planned |
| semester | SMALLINT | NOT NULL | Semester in which the course is planned |
| is_required | BOOLEAN | NOT NULL | Required or elective |
| difficulty_label | VARCHAR(10) | NOT NULL | Easy, medium, or hard, set by the department head |
| **Table: Course** |  |  |  |
| course_id | UUID | PK | Course identifier |
| course_code | VARCHAR(20) | UNIQUE, NOT NULL | Official course code |
| title | VARCHAR(150) | NOT NULL | Course title |
| credit_hours | SMALLINT | NOT NULL | Credit hours |
| **Table: Prerequisite** |  |  |  |
| course_id | UUID | PK, FK to Course | Advanced course |
| prerequisite_course_id | UUID | PK, FK to Course | Course that must be passed first |

**Table 4.13: Data dictionary: course offerings and academic schedule**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: AcademicPeriod** |  |  |  |
| academic_period_id | UUID | PK | Period identifier |
| published_by | UUID | FK to Staff | Registrar who published it |
| academic_year | VARCHAR(9) | NOT NULL | For example 2026/27 |
| semester | SMALLINT | NOT NULL | Semester number |
| start_date | DATE | NOT NULL | First day |
| end_date | DATE | NOT NULL | Last day |
| add_drop_deadline | DATE | NOT NULL | Last day to add or drop a course |
| status | VARCHAR(20) | NOT NULL | Draft, published, or closed |
| **Table: CourseOffering** |  |  |  |
| course_offering_id | UUID | PK | Offering identifier |
| course_id | UUID | FK to Course, NOT NULL | Course |
| academic_period_id | UUID | FK to AcademicPeriod, NOT NULL | Period |
| section | VARCHAR(10) | NOT NULL | Section, taken from the class timetable |
| **Table: LecturerAssignment** |  |  |  |
| course_offering_id | UUID | PK, FK to CourseOffering | Offering taught |
| staff_id | UUID | PK, FK to Staff | Lecturer |
| linked_at | TIMESTAMPTZ | NOT NULL | Time at which the published timetable created the link |
| **Table: ScheduleEvent** |  |  |  |
| schedule_event_id | UUID | PK | Event identifier |
| academic_period_id | UUID | FK to AcademicPeriod, NOT NULL | Period |
| course_offering_id | UUID | FK to CourseOffering | Offering; empty for semester dates |
| event_type | VARCHAR(20) | NOT NULL | Class, examination, or semester date |
| title | VARCHAR(150) | NOT NULL | Event title |
| starts_at | TIMESTAMPTZ | NOT NULL | Start |
| ends_at | TIMESTAMPTZ | NOT NULL | End |
| room | VARCHAR(40) |  | Place, where known |

**Table 4.14: Data dictionary: student-reported data**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: StudentCourse** |  |  |  |
| student_course_id | UUID | PK | Identifier of the student's course entry |
| student_id | UUID | FK to Student, NOT NULL | Student who entered it |
| course_offering_id | UUID | FK to CourseOffering, NOT NULL | Offering taken |
| attempt_number | SMALLINT | NOT NULL | Counted from the history and confirmed by the student |
| study_hours_range | VARCHAR(10) |  | 0-2, 3-5, 6-10, or more than 10 hours each week |
| attendance_range | VARCHAR(10) |  | Below 50, 50-74, 75-89, or 90 and above, in percent |
| course_status | VARCHAR(20) | NOT NULL | Planned, in progress, completed, or dropped (Figure 4.2) |
| final_grade | VARCHAR(3) |  | Student-reported final grade |
| grade_point | NUMERIC(3,2) |  | Grade point of the final grade |
| **Table: AssessmentMark** |  |  |  |
| assessment_mark_id | UUID | PK | Mark identifier |
| student_course_id | UUID | FK to StudentCourse, NOT NULL | Course entry |
| assessment_type | VARCHAR(25) | NOT NULL | Test, assignment, project, mid, or final |
| weight | NUMERIC(5,2) | NOT NULL | Maximum marks it contributes |
| mark | NUMERIC(5,2) |  | Student-reported mark; empty before the result is known |
| due_at | TIMESTAMPTZ |  | Deadline or date |
| **Table: SemesterResult** |  |  |  |
| semester_result_id | UUID | PK | Result identifier |
| student_id | UUID | FK to Student, NOT NULL | Student |
| academic_period_id | UUID | FK to AcademicPeriod, NOT NULL | Period |
| semester_gpa | NUMERIC(3,2) | NOT NULL | Student-reported semester GPA |
| cgpa | NUMERIC(3,2) |  | Student-reported CGPA |
| credits_taken | SMALLINT | NOT NULL | Credit hours taken |
| **Table: ExternalFactor** |  |  |  |
| external_factor_id | UUID | PK | Factor identifier |
| student_id | UUID | FK to Student, NOT NULL | Student |
| academic_period_id | UUID | FK to AcademicPeriod, NOT NULL | Period it applies to |
| impact_level | SMALLINT | NOT NULL | Overall effect on study: 0 none to 3 very serious |
| share_with_lecturer | BOOLEAN | NOT NULL, default FALSE | Whether the student chose to share it |
| **Table: ExternalFactorCategory** |  |  |  |
| external_factor_id | UUID | PK, FK to ExternalFactor | External factor statement |
| category | VARCHAR(20) | PK | Illness, family, financial, work, housing, internet or power, or other |

**Table 4.15: Data dictionary: prediction**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: PredictionModel** |  |  |  |
| prediction_model_id | UUID | PK | Model identifier |
| task_type | VARCHAR(20) | UNIQUE, NOT NULL | Course level or semester level |
| learning_type | VARCHAR(20) | NOT NULL | Classification or regression |
| target_definition | TEXT | NOT NULL | What the model estimates |
| **Table: ModelVersion** |  |  |  |
| model_version_id | UUID | PK | Version identifier |
| prediction_model_id | UUID | FK to PredictionModel, NOT NULL | Model |
| version_label | VARCHAR(30) | NOT NULL | Version name |
| algorithm | VARCHAR(50) | NOT NULL | Selected algorithm |
| feature_set | VARCHAR(15) | NOT NULL | Records-only or full |
| risk_threshold | NUMERIC(4,3) |  | Threshold for the at-risk class |
| evaluation_summary | JSONB | NOT NULL | Evaluation measures on the test data |
| is_approved | BOOLEAN | NOT NULL | Only approved versions are used |
| trained_at | TIMESTAMPTZ | NOT NULL | Training time |
| **Table: PredictionRequest** |  |  |  |
| prediction_request_id | UUID | PK | Request identifier |
| student_id | UUID | FK to Student, NOT NULL | Student who asked |
| model_version_id | UUID | FK to ModelVersion | Version used |
| academic_period_id | UUID | FK to AcademicPeriod, NOT NULL | Period |
| student_course_id | UUID | FK to StudentCourse | Course; empty for a semester prediction |
| input_snapshot | JSONB | NOT NULL | Input values used |
| request_status | VARCHAR(20) | NOT NULL | State of the request (Figure 4.3) |
| requested_at | TIMESTAMPTZ | NOT NULL | Time of the request |
| **Table: PredictionResult** |  |  |  |
| prediction_result_id | UUID | PK | Result identifier |
| prediction_request_id | UUID | FK to PredictionRequest, UNIQUE, NOT NULL | Request |
| risk_class | VARCHAR(15) |  | At risk or not at risk (course level) |
| risk_probability | NUMERIC(4,3) |  | Estimated probability of risk |
| predicted_gpa | NUMERIC(3,2) |  | Estimated semester GPA (semester level) |
| is_early_warning | BOOLEAN | NOT NULL | Whether a warning was raised |
| created_at | TIMESTAMPTZ | NOT NULL | Time of the result |
| **Table: RiskIndicator** |  |  |  |
| risk_indicator_id | UUID | PK | Indicator identifier |
| prediction_result_id | UUID | FK to PredictionResult, NOT NULL | Result explained |
| feature_name | VARCHAR(60) | NOT NULL | Input that influenced the result |
| direction | VARCHAR(10) | NOT NULL | Raises or lowers the risk or the estimated GPA |
| contribution | NUMERIC(6,4) | NOT NULL | Size of the influence |
| is_external | BOOLEAN | NOT NULL | Whether it comes from an external factor |

**Table 4.16: Data dictionary: advice, workload, and study planning**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: AdviceRecord** |  |  |  |
| advice_record_id | UUID | PK | Advice identifier |
| student_id | UUID | FK to Student, NOT NULL | Student |
| student_course_id | UUID | FK to StudentCourse | Course; empty for general advice |
| prediction_result_id | UUID | FK to PredictionResult | Prediction it is based on, if any |
| topic | VARCHAR(40) | NOT NULL | Course risk, course choice, or repeated course |
| advice_text | TEXT | NOT NULL | Advice shown to the student |
| rule_basis | TEXT | NOT NULL | Rules and data it is based on |
| uses_external_factor | BOOLEAN | NOT NULL | Hides the factor part from lecturers unless shared |
| rule_version | VARCHAR(30) | NOT NULL | Version of the advice rules used |
| created_at | TIMESTAMPTZ | NOT NULL | Time of the advice |
| **Table: WorkloadRecord** |  |  |  |
| workload_record_id | UUID | PK | Record identifier |
| student_id | UUID | FK to Student, NOT NULL | Student |
| academic_period_id | UUID | FK to AcademicPeriod, NOT NULL | Period |
| total_credits | SMALLINT | NOT NULL | Credit hours in the period |
| busiest_week_items | SMALLINT | NOT NULL | Most tasks and examinations due in any seven days |
| load_level | VARCHAR(15) | NOT NULL | Acceptable, heavy, or too heavy |
| findings | JSONB | NOT NULL | Difficult courses, conflicts, and deadline concentrations found |
| rule_version | VARCHAR(30) | NOT NULL | Version of the advice rules used |
| created_at | TIMESTAMPTZ | NOT NULL | Time of the analysis |
| **Table: CourseLoadSuggestion** |  |  |  |
| course_load_suggestion_id | UUID | PK | Suggestion identifier |
| workload_record_id | UUID | FK to WorkloadRecord, NOT NULL | Workload analysis |
| course_offering_id | UUID | FK to CourseOffering, NOT NULL | Course concerned |
| action | VARCHAR(10) | NOT NULL | Keep, drop, or add |
| reason | TEXT | NOT NULL | Reason and any delay of later courses |
| **Table: StudyPlan** |  |  |  |
| study_plan_id | UUID | PK | Plan identifier |
| student_id | UUID | FK to Student, NOT NULL | Owner |
| academic_period_id | UUID | FK to AcademicPeriod, NOT NULL | Period |
| title | VARCHAR(120) | NOT NULL | Plan title |
| resting_hours | NUMERIC(3,1) |  | Resting time each night stated by the student |
| rule_version | VARCHAR(30) |  | Version of the advice rules; empty for a manual plan |
| **Table: StudyPlanItem** |  |  |  |
| study_plan_item_id | UUID | PK | Task identifier |
| study_plan_id | UUID | FK to StudyPlan, NOT NULL | Plan |
| student_course_id | UUID | FK to StudentCourse | Related course |
| task | VARCHAR(200) | NOT NULL | Study task |
| planned_start | TIMESTAMPTZ | NOT NULL | Planned start |
| duration_minutes | SMALLINT | NOT NULL | Planned length |
| item_status | VARCHAR(20) | NOT NULL | State of the task (Figure 4.4) |
| **Table: StudyAvailability** |  |  |  |
| study_availability_id | UUID | PK | Identifier |
| student_id | UUID | FK to Student, NOT NULL | Student |
| day_of_week | SMALLINT | NOT NULL | 1 to 7 |
| start_time | TIME | NOT NULL | Start of the free period |
| end_time | TIME | NOT NULL | End of the free period |

**Table 4.17: Data dictionary: selection advice**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: SelectionOption** |  |  |  |
| selection_option_id | UUID | PK | Option identifier |
| stage | SMALLINT | NOT NULL | 1 field, 2 Pre-Engineering department |
| name | VARCHAR(150) | NOT NULL | Name of the field or department |
| description | TEXT | NOT NULL | Short description |
| required_stream | VARCHAR(10) |  | Natural, social, or empty for both |
| source_note | VARCHAR(255) | NOT NULL | Published source and date |
| is_active | BOOLEAN | NOT NULL | Whether it is currently offered |
| **Table: OptionCriterion** |  |  |  |
| option_criterion_id | UUID | PK | Criterion identifier |
| selection_option_id | UUID | FK to SelectionOption, NOT NULL | Option |
| criterion_type | VARCHAR(20) | NOT NULL | Result subject, interest, strength, or weakness topic |
| criterion_value | VARCHAR(80) | NOT NULL | Subject or topic it refers to |
| minimum_score | NUMERIC(5,2) |  | Minimum, only where officially published |
| weight | NUMERIC(4,3) | NOT NULL | Importance in the match score |
| **Table: EntryPoint** |  |  |  |
| entry_point_id | UUID | PK | Entry point identifier |
| selection_option_id | UUID | FK to SelectionOption, NOT NULL | Field or department |
| provided_by | UUID | FK to Staff, NOT NULL | Registrar who provided it |
| entry_year | SMALLINT | NOT NULL | Year of entry |
| points | NUMERIC(6,2) | NOT NULL | Lowest points that were accepted |
| maximum_points | NUMERIC(6,2) | NOT NULL | Maximum possible points |
| measurement | VARCHAR(40) | NOT NULL | For example Grade 12 total or CGPA |
| **Table: SelectionRequest** |  |  |  |
| selection_request_id | UUID | PK | Request identifier |
| student_id | UUID | FK to Student, NOT NULL | Student |
| stage | SMALLINT | NOT NULL | 1 or 2 |
| stream | VARCHAR(10) |  | Natural or social; first-year requests only |
| student_points | NUMERIC(6,2) |  | Points on the same scale as the entry points |
| request_status | VARCHAR(25) | NOT NULL | State of the request (Figure 4.5) |
| created_at | TIMESTAMPTZ | NOT NULL | Time of the request |
| **Table: SelectionResultInput** |  |  |  |
| selection_result_input_id | UUID | PK | Input identifier |
| selection_request_id | UUID | FK to SelectionRequest, NOT NULL | Request |
| result_source | VARCHAR(20) | NOT NULL | Grade 12, first semester, or second semester |
| subject | VARCHAR(80) | NOT NULL | Subject or course |
| score | NUMERIC(5,2) | NOT NULL | Student-reported result |
| maximum_score | NUMERIC(5,2) | NOT NULL | Maximum possible result |
| **Table: SelectionProfileItem** |  |  |  |
| selection_profile_item_id | UUID | PK | Item identifier |
| selection_request_id | UUID | FK to SelectionRequest, NOT NULL | Request |
| item_type | VARCHAR(15) | NOT NULL | Interest, strength, or weakness |
| topic | VARCHAR(80) | NOT NULL | Topic chosen by the student |
| **Table: SelectionAdvice** |  |  |  |
| selection_advice_id | UUID | PK | Advice identifier |
| selection_request_id | UUID | FK to SelectionRequest, NOT NULL | Request |
| selection_option_id | UUID | FK to SelectionOption, NOT NULL | Advised option |
| rank_order | SMALLINT | NOT NULL | Position in the list |
| match_score | NUMERIC(4,3) | NOT NULL | Match between 0 and 1 |
| entry_estimate_low | NUMERIC(6,2) |  | Lower end of the estimated range |
| entry_estimate_high | NUMERIC(6,2) |  | Upper end of the estimated range |
| entry_result | VARCHAR(15) | NOT NULL | Above, within, below, or not estimated |
| reasons | TEXT | NOT NULL | Reasons for and against the option |
| rule_version | VARCHAR(30) | NOT NULL | Version of the advice rules used |

**Table 4.18: Data dictionary: administration**

| Field | Data type | Key / constraint | Description |
|---|---|---|---|
| **Table: Notification** |  |  |  |
| notification_id | UUID | PK | Notification identifier |
| student_id | UUID | FK to Student, NOT NULL | Recipient |
| notification_type | VARCHAR(20) | NOT NULL | Warning, advice, schedule, or reminder |
| message | TEXT | NOT NULL | Text shown |
| is_read | BOOLEAN | NOT NULL, default FALSE | Read status |
| created_at | TIMESTAMPTZ | NOT NULL | Creation time |
| **Table: AuditLog** |  |  |  |
| audit_log_id | UUID | PK | Log identifier |
| user_id | UUID | FK to User | User who acted; empty for a system action |
| action | VARCHAR(60) | NOT NULL | What was done |
| entity_type | VARCHAR(60) | NOT NULL | Type of record affected |
| entity_id | UUID |  | Record affected |
| created_at | TIMESTAMPTZ | NOT NULL | Time of the action |

### 4.4.3 Database Normalization

The database is designed to reduce duplication and update anomalies. It satisfies the first three normal forms as follows:

- **First Normal Form (1NF):** Store one value per field and represent repeated marks, results, interests, strengths, weaknesses, external factor categories, and study-plan tasks as separate records. The JSONB fields hold a fixed copy of the model input, the evaluation summary, or the workload findings, which is read as a whole.
- **Second Normal Form (2NF):** Ensure non-key attributes depend on the complete key. Junction records such as CurriculumCourse, UserRole, and LecturerAssignment represent relationships explicitly.
- **Third Normal Form (3NF):** Store department, programme, course, role, and field descriptions in their own tables rather than repeating them. For example, the programme and department of a student are not stored in the Student table because they are determined by the student's curriculum version. PredictionRequest, AdviceRecord, and SelectionRequest keep the student identifier because the related course is optional.

## 4.5 User Interface and Storyboard Design

**Wireframes and mockups.** The interface uses consistent navigation, labels, and status indicators for each role, works on desktop, tablet, and mobile screens, and separates student-reported results from estimates: reported results use solid lines and estimates use dashed lines. Figures 4.10 to 4.13 show the layouts of the landing page, student dashboard, and department head control panel. The data shown are fictional.

> **[Screenshot placeholder: insert the landing page screenshot here]**

**Figure 4.11: Landing page**
> **[Screenshot placeholder: insert the student dashboard screenshot here]**

**Figure 4.12: Student dashboard**
> **[Screenshot placeholder: insert the department head control panel screenshot here]**

**Figure 4.13: Department head control panel**

**User experience flow.** Figure 4.14 shows the navigation path from the landing page to each role's workspace. Figure 4.15 shows the screen transitions of the selection advice.

```mermaid
flowchart TD
    L[Public landing page] --> A[Log in or register as a student]
    A --> V{Backend verifies account and role}
    V -->|Failed| A
    V -->|Student| S["Student workspace<br/>Dashboard, My Academic Data, Predictions, Advice, Selection Advice, History, Progress, Workload, Study Plan, Notifications"]
    V -->|Registrar| R["Registrar workspace<br/>Academic Periods, Class Timetable, Examination Timetable, Publish Schedule, Past Entry Points"]
    V -->|Lecturer| T["Lecturer workspace<br/>My Courses, My Students, Prediction and Advice History"]
    V -->|Department Head| H["Department workspace<br/>Curriculum, Courses, Difficulty, and Prerequisites"]
    S --> K[Every API request is checked again by the backend]
    R --> K
    T --> K
    H --> K
```

**Figure 4.14: Role-based application navigation flow**

```mermaid
flowchart TD
    A[Student opens Selection Advice] --> B{Study stage?}
    B -->|First year| C[Enter Grade 12 and/or first-semester results]
    B -->|Pre-Engineering| D[Enter second-semester and relevant first-semester results]
    B -->|Programme student| E[Explain that selection is complete]
    C --> F[Select interests, strengths, and weaknesses]
    D --> F
    F --> G[Review and submit]
    G --> H{Information sufficient?}
    H -->|No| I[Show missing items]
    I --> F
    H -->|Yes| J[Show options in order with match score]
    J --> K[Open reasons for one option]
    K --> L[Save advice in History]
```

**Figure 4.15: Selection advice navigation flow**

# CHAPTER FIVE: CONCLUSION AND RECOMMENDATIONS

## 5.1 Conclusion

This project set out to design a web-based platform that helps Hawassa University students notice academic difficulty early and make better-informed choices. Final grades arrive too late to change a result, and academic records do not show the circumstances that affect a student. The proposed AI-Powered Academic Intelligence & Student Performance Prediction System addresses this by letting students enter their own academic data and optional external factors, and by returning predictions, risk indicators, early warnings, and advice.

The design gives each actor a clear task. Students provide data and receive support, the AI model predicts performance, explains the reasons, and gives advice, the registrar provides the academic schedule and past entry points, lecturers review the history of their students before advising them in person, and department heads provide the curriculum. The AI model joins a supervised machine-learning component, with classification, regression, early warning, and explainable AI, to a rule-based advice component. The advice covers courses at risk, the choice and balance of courses in a semester, and study plans. This addresses the gap found in the reviewed studies, which either predict performance or provide advice. The system also advises first-year students on fields and Pre-Engineering students on departments. The requirements, system models, architecture, database, and interfaces specified in this document give a consistent basis for implementation.

The value of the system depends on suitable training data, honest and correct student entries, and the protection of sensitive information. No prediction accuracy is claimed at this stage, and the preliminary questionnaire of 14 usable responses does not represent the whole university. The system gives support, while academic and placement decisions remain with the university.

## 5.2 Recommendations

The following actions are recommended in order of importance:

- Request anonymous academic records that include marks during the semester as well as final grades.
- Conduct the anonymous survey early, with a target of about 500 responses, so that study habits and external factors can be studied.
- Obtain the past entry points of at least three years, with the way in which they were measured.
- Obtain university and ethical approval for the use of student data.
- Confirm the curriculum, prerequisites, grading rules, and field and department information with the responsible offices.
- Consult lecturers, department heads, the registrar, and students from all three departments to confirm the requirements.
- Implement the system incrementally, starting with accounts, curriculum, academic schedule, and student data entry.
- Compare the records-only and full models, and approve a model only if it performs better than the baseline.
- Confirm the definition of at risk, difficulty labels, match weights, credit limits, and add and drop rules with the departments and the registrar, and compare the labels with past results when data are available.
- Review the advice rules and the wording of warnings with lecturers, departments, and students, and keep external factors optional and private.
- Test security, usability, and performance with representative users before deployment.
- Extend prediction to Information Technology and Information Systems only after separate data and evaluation are available.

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

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems, 30*, 4765–4774. https://arxiv.org/abs/1705.07874

Mohamad, R. M. A., Haroun, H. M., & Osman, I. M. A. (2024). Academic advising at the Faculty of Medicine, University of Gezira during 2021–2022. *Cureus, 16*(2), e55267. https://doi.org/10.7759/cureus.55267

Mohammed, J., Ayde, A., & Bedaso, M. (2023). *Predicting undergraduate students' achievement in Ethiopian higher learning institutions by employing a machine learning approach*. Jimma University Institutional Repository. https://repository.ju.edu.et/handle/123456789/8136

Nemomsa, G., Sharma, D. P., & Mulugeta, A. (2020). Predictive modeling for student performance analytics through data mining techniques. *The IUP Journal of Computer Sciences*, January 2020. http://hdl.handle.net/123456789/1564

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830. https://jmlr.org/papers/v12/pedregosa11a.html

Tsegab, D. (2017). *Dialogue system for advising Ethiopian public universities students* [Master's thesis, Addis Ababa University]. https://etd.aau.edu.et/items/6147c7db-dcd2-4ad2-b80c-93b31c50d8ee

Wollo University. (n.d.). *Pre-Engineering and Allied Fields Coordinator Office, Kombolcha Institute of Technology*. https://wu.edu.et/kiot/?p=727

# APPENDIX

**Preliminary Student Questionnaire.** The online questionnaire was conducted from 11 to 13 December 2026 and is summarized in Section 1.7.

The form is reproduced below. A circle (○) marks a question with one answer, and a square (□) marks a question that allows several answers.

**Student Questionnaire on Academic Challenges and an AI-Powered Academic Intelligence System**

Dear Student,

We are conducting a research study as part of our final-year project at Hawassa University, Institute of Technology, School of Informatics.

The project is titled **"AI-Powered Academic Intelligence & Student Performance Prediction System."**

The purpose of this questionnaire is to understand students' academic experiences, challenges related to course selection and workload, existing academic advising practices, and the potential usefulness of an intelligent academic support system.

Your responses will help us identify the requirements and features of the proposed system.

**Confidentiality:** Participation is voluntary. Your responses will be used strictly for academic research and project development. Please do not provide your name, student ID, phone number, or other personally identifying information. Your responses will be analyzed collectively.

There are no right or wrong answers. Please answer honestly based on your actual experience.

Thank you for your participation.

**Section 1: General Academic Information**

**1. Which department are you currently studying in?**

- ○  Computer Science
- ○  Information Technology
- ○  Information Systems

**2. What is your current year of study?**

- ○  First Year
- ○  Second Year
- ○  Third Year
- ○  Fourth Year
- ○  Fifth Year
- ○  Other

**3. What is your current academic status?**

- ○  Regular student
- ○  Repeating one or more courses
- ○  Academic probation
- ○  Other
- ○  Prefer not to say

**4. How would you describe your overall academic performance?**

- ○  Excellent
- ○  Very good
- ○  Good
- ○  Average
- ○  Below average
- ○  Prefer not to say

**Section 2: Academic Challenges and Performance**

**5. How frequently do you experience difficulties managing your academic activities?**

- ○  Very frequently
- ○  Frequently
- ○  Sometimes
- ○  Rarely
- ○  Never

**6. What are the major academic challenges you face?**

- □  Difficulty understanding certain courses
- □  Too many courses in one semester
- □  Difficulty managing study time
- □  Poor performance in examinations and assessments
- □  Overlapping assignment deadlines
- □  Overlapping examination schedules
- □  Difficulty balancing difficult and relatively easy courses
- □  Lack of academic guidance
- □  Difficulty understanding prerequisite requirements
- □  Difficulty tracking academic progress
- □  Other

**7. Have you ever registered for a combination of courses that you later found difficult to manage?**

- ○  Yes
- ○  No
- ○  Not sure

**8. If yes, what made that course combination difficult?**

- □  Several difficult courses in the same semester
- □  High credit-hour workload
- □  Multiple assignments due around the same time
- □  Examination schedules were close together
- □  Difficulty understanding prerequisite concepts
- □  Repeated courses combined with new courses
- □  Poor time management
- □  Other
- □  Not applicable

**9. How often do you struggle to complete assignments or prepare for examinations because several academic activities occur around the same time?**

- ○  Very frequently
- ○  Frequently
- ○  Sometimes
- ○  Rarely
- ○  Never

**10. Do you regularly monitor your academic progress, such as GPA, CGPA, completed credits, failed courses, and remaining courses?**

- ○  Yes, regularly
- ○  Sometimes
- ○  Rarely
- ○  Never

**Section 3: Existing Academic Advising Practices**

**11. Have you ever received academic advice from an academic advisor, lecturer, or department representative?**

- ○  Yes
- ○  No

**12. How frequently do you seek academic advice?**

- ○  Whenever I face an academic problem
- ○  At the beginning of each semester
- ○  During course registration
- ○  Only when an advisor contacts me
- ○  Rarely
- ○  Never

**13. How would you rate the accessibility of academic advising services in your department?**

- ○  Very accessible
- ○  Accessible
- ○  Moderately accessible
- ○  Difficult to access
- ○  Very difficult to access
- ○  I have never used the service

**14. What difficulties have you experienced when seeking academic advice?**

- □  Difficulty finding an available advisor
- □  Delayed responses
- □  Insufficient information about course selection
- □  Insufficient guidance on academic performance
- □  Lack of personalized recommendations
- □  Difficulty understanding graduation requirements
- □  I have not experienced any difficulties
- □  I have never sought academic advice
- □  Other

**15. What type of academic guidance would be most useful to you?**

- □  Guidance on course selection
- □  Recommendations for improving academic performance
- □  Identification of courses that may require additional preparation
- □  Guidance on semester workload
- □  Help with study planning and time management
- □  Monitoring academic progress
- □  Information about prerequisites and graduation requirements
- □  Early warnings about possible academic difficulties
- □  Other

**Section 4: Study Habits and Workload Management**

**16. Do you prepare a personal study schedule?**

- ○  Always
- ○  Often
- ○  Sometimes
- ○  Rarely
- ○  Never

**17. Approximately how many hours do you spend studying outside classroom hours on an average day?**

- ○  Less than 1 hour
- ○  1–2 hours
- ○  3–4 hours
- ○  5–6 hours
- ○  More than 6 hours
- ○  It varies significantly

**18. How consistently do you follow your planned study schedule?**

- ○  Very consistently
- ○  Consistently
- ○  Sometimes
- ○  Rarely
- ○  I do not have a study schedule

**19. Would you find it useful to have a system that creates a personalized study plan based on your courses, academic workload, available study time, and areas of difficulty?**

- ○  Very useful
- ○  Useful
- ○  Moderately useful
- ○  Slightly useful
- ○  Not useful

**Section 5: Proposed AI-Powered Academic Intelligence System**

**20. Would you find it useful to have a system that analyzes your academic records and estimates your future academic performance?**

- ○  Very useful
- ○  Useful
- ○  Moderately useful
- ○  Slightly useful
- ○  Not useful

**21. Which features would you expect from such a system?**

- □  Academic performance prediction
- □  Early warning about possible academic difficulties
- □  Academic progress monitoring
- □  Course combination and workload analysis
- □  Identification of overlapping examination schedules
- □  Identification of overlapping assignment deadlines
- □  Personalized study planning
- □  Academic advising and recommendations
- □  Course prerequisite checking
- □  Graduation progress monitoring
- □  Academic reports and visual dashboards
- □  Notifications and reminders
- □  Other

**22. Would you like the system to explain why it predicts that you may experience difficulties in a particular course?**

- ○  Yes, explanations are very important
- ○  Yes, explanations would be useful
- ○  Not necessary
- ○  Not sure

**23. How comfortable would you be with an AI-powered system analyzing your academic records to provide personalized academic recommendations?**

- ○  Very comfortable
- ○  Comfortable
- ○  Neutral
- ○  Uncomfortable
- ○  Very uncomfortable

**24. Would you trust an AI-generated academic recommendation if it included an explanation and could be reviewed by an academic advisor?**

- ○  Yes
- ○  No
- ○  Maybe

**25. Do you think an intelligent academic support system could help students identify academic problems earlier and take corrective action?**

- ○  Strongly agree
- ○  Agree
- ○  Neutral
- ○  Disagree
- ○  Strongly disagree

**Section 6: Additional Suggestions**

**26. In your opinion, what is the biggest problem students face when managing their academic activities?**

____________________________________________________________ (optional)

**27. What additional features or improvements would you recommend for the proposed academic intelligence system?**

____________________________________________________________ (optional)

**28. Is there anything else you would like to share about academic advising, course workload, study planning, or academic performance monitoring?**

____________________________________________________________ (optional)

Thank you for taking the time to complete this questionnaire. Your contribution is valuable to this research.

