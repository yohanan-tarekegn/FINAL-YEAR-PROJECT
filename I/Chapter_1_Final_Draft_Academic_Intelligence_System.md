# CHAPTER ONE
# INTRODUCTION

## 1.1 Background of the Study

Higher education institutions perform several connected academic activities to support students from admission and programme selection through course registration, learning, assessment, academic progression, and graduation. These activities generate and depend on information such as student profiles, programme and curriculum structures, course registrations, assessment results, semester grades, academic standing, and graduation requirements. When this information is managed and interpreted effectively, it can support students in making informed academic decisions and help academic staff identify students who may need guidance or intervention.

Student academic performance is influenced by multiple factors. Previous academic achievement, understanding of prerequisite concepts, engagement with learning activities, assessment performance, attendance where recorded, course demands, and the way students organize their study time can all be relevant to academic progress. However, these factors do not operate identically for every student or course. A student may perform well in one subject and experience difficulty in another; a demanding combination of courses may create pressure even when each course is manageable individually. Consequently, academic support should consider both a student's academic history and the requirements and workload of the courses being taken.

Academic advising is one way higher education institutions help students understand academic requirements, plan their studies, respond to academic difficulties, and make decisions about their educational pathways. Advising can involve explaining programme requirements, checking prerequisites, reviewing academic progress, discussing course choices, and identifying possible actions when a student is struggling. These activities require accurate academic information and an understanding of institutional rules. When relevant information is distributed across records, offices, documents, or individual staff members, students may find it difficult to obtain a timely and consistent view of their academic position. An information system can support this work by organizing academic information and presenting it in a form that is easier for students and authorized staff to interpret. Such a system should support, rather than replace, the professional judgment of academic advisors and the authority of the university.

### Domain and institutional context

This project is situated in the domain of higher education information systems, educational data mining, learning analytics, academic advising, and decision-support systems. The project focuses on Hawassa University, Institute of Technology, School of Informatics, particularly the Faculty of Informatics and its three departments: Computer Science (CS), Information Technology (IT), and Information Systems (IS). The proposed platform is intended to serve these departments through one integrated system. Its feature coverage is deliberately differentiated: Computer Science is the primary implementation focus for the full set of core and advanced analytical functions, while Information Technology and Information Systems are intended to receive a defined set of basic academic information, progress-monitoring, shared-course, and rule-grounded advising functions.

The project also considers students at an earlier stage of academic progression: Natural Science freshman students who must make an academic field choice, and students who proceed to Engineering and subsequently face a choice among engineering departments or programmes. The project understanding is that students first complete a common freshman period and are later presented with available academic-field options; students who enter the Engineering pathway may then choose among engineering fields, including Computer Science, Information Technology, and Information Systems. The exact placement stages, available fields, eligibility rules, selection criteria, and timing must be verified against the university's current official procedures before the guidance component is implemented. The proposed system will provide decision support based on verified requirements, academic information, interests, and stated preferences. It will not make official placement decisions, guarantee admission to a field, or override university placement policies.

### Evolution of technology in the domain

Academic information management has evolved from paper-based files and manually prepared reports toward computerized student information systems and integrated university management platforms. Digital systems can store student profiles, course catalogues, registrations, grades, and programme requirements in structured databases. Web applications make these records accessible through a common interface to authorized users, subject to authentication and access permissions. Relational database management systems support consistent storage and relationships among students, departments, courses, curricula, registrations, and results. These technologies provide the information foundation on which more advanced academic support functions can be built.

As educational institutions accumulated digital academic records and learning-platform data, research developed in educational data mining (EDM) and learning analytics (LA). Educational data mining applies data analysis and computational techniques to educational data to discover patterns and support educational questions. Learning analytics focuses on collecting, measuring, analysing, and interpreting data about learners and their contexts to understand and improve learning and the environments in which it occurs. Research reviews show that educational analytics has increasingly used statistical and machine-learning approaches to examine student performance, identify patterns, and support decision-making in educational settings (Almalawi et al., 2024; Ersozlu et al., 2024; Stojanov & Daniel, 2024).

Machine learning can be used to estimate outcomes such as course performance or academic risk from suitable historical data. Classification models may estimate categories such as likely pass, at-risk, or likely fail, while regression models may estimate a numerical outcome such as a grade or GPA. These estimates can help authorized staff and students identify cases that may deserve attention earlier than end-of-semester results alone would allow. However, model performance depends on the quality, relevance, representativeness, and volume of the available data, as well as the way the model is trained and evaluated. A model that performs well on one dataset may not perform equally well for another institution, department, course, or student cohort. Reviews of student-performance prediction research emphasize the diversity of datasets, predictors, algorithms, and validation practices, and the need to interpret model results carefully (Almalawi et al., 2024; Ersozlu et al., 2024).

Research in Ethiopia has also explored the use of data mining and machine learning for student academic performance analysis. Nemomsa, Sharma, and Mulugeta (2020) examined classification techniques for student performance categories and reported differences in performance across the predicted classes. Mohammed, Ayde, and Bedaso (2023) investigated machine-learning approaches using student-management data from Ethiopian higher learning institutions. These studies demonstrate local research interest in applying educational data to performance analysis. Their reported results should not, however, be assumed to transfer directly to Hawassa University's Faculty of Informatics; a model for this project must be evaluated using appropriately authorized and relevant local data.

More recent work has considered AI-supported academic advising and recommendation systems. These systems may combine academic records, programme rules, recommendation logic, and interactive interfaces to help students explore options and receive explanations. A recent review of AI-based academic advising describes applications across student pathways, early-warning functions, recommendations, and conversational support, while also identifying continuing concerns about transparency and evaluation (Alloug et al., 2026). For this project, AI is therefore treated as a collection of carefully selected techniques rather than as a single solution for every task. Machine learning is considered for performance prediction when adequate historical data are available; deterministic rules are more appropriate for checking prerequisites and official programme requirements; workload and timetable analysis require structured comparisons and constraint checks; and any conversational interface must be grounded in verified institutional information.

The proposed project brings these capabilities together in a web-based academic intelligence and decision-support platform. It aims to connect academic information management with performance analysis, workload awareness, academic guidance, and student planning. It also extends guidance to the transition points at which Natural Science freshmen consider academic fields and eligible students consider engineering departments. By combining structured institutional rules with analytical functions and understandable explanations, the system is intended to help students make better-informed decisions while preserving the authority of university officials and academic advisors.

## 1.2 Problem Statement

Students make academic decisions throughout their university studies. These decisions include understanding programme requirements, selecting courses, managing semester workload, monitoring academic progress, responding to weak performance, and planning the remaining requirements for graduation. Students entering a university pathway may also need to choose an academic field or department from several available options. These decisions can be difficult when students do not have a consolidated view of their academic records, the requirements of different programmes, the demands of course combinations, or the implications of their choices.

In a conventional academic support process, students may obtain information from academic advisors, lecturers, department representatives, course documents, notice boards, student records, and other institutional sources. Each source can provide useful information, but the information may not always be presented together in one student-oriented view. Students may need to consult different people or documents to understand prerequisites, course availability, academic standing, remaining requirements, or possible consequences of a course choice. Where advising depends heavily on individual appointments and manually reviewed records, the availability and timing of support may also vary. These are general process risks that the project intends to investigate; the actual practices, systems, delays, and difficulties at Hawassa University must be established through interviews, questionnaires, observation, and institutional document analysis rather than assumed.

A further challenge is that academic performance information is often most useful when it is interpreted before a problem becomes difficult to address. Reviewing final grades after a semester provides a record of what has already happened, but it may not provide an early indication that a student is experiencing difficulty during the semester. Without appropriate analysis of historical and current academic information, students and advisors may have limited support for identifying patterns that could indicate a need for additional preparation or academic intervention. At the same time, performance prediction cannot be reliable merely because an AI model is available. It requires relevant historical records, appropriate target definitions, sufficient data quality, careful validation, and explanations that users can understand.

Course selection and workload management create another decision challenge. Considering each course independently may not reveal the combined demands of a semester. Several courses may have closely timed assessments, overlapping assignment deadlines, demanding prerequisite content, or examination schedules that create pressure for a student. A student repeating a course while taking new courses may face a different workload from a student taking only new courses. A useful academic support system should therefore consider course combinations and scheduling constraints where the necessary course, assessment, and timetable information is available. It should not label a course or lecturer as problematic without reliable evidence and appropriate institutional review.

Students at academic transition points face a related but distinct challenge. Natural Science freshmen may need to compare available academic fields, while students who proceed to Engineering may need to compare departments or programmes such as Civil, Chemical, Mechanical, Electrical, Computer Science, Information Technology, and Information Systems, depending on the university's approved offerings. A decision based only on general impressions may not adequately consider a student's academic strengths, interests, preferences, and the official eligibility requirements of each option. Guidance should therefore explain the basis of its recommendations and distinguish between a suitable option, an eligibility requirement, and an official placement decision. The university's current placement policy and available options must be verified before this function is operationalized.

These challenges affect students, academic advisors, lecturers, departments, and faculty management. Students may have difficulty monitoring progress or making informed choices; advisors may need to gather information from several sources before advising; and authorized academic managers may lack a consolidated analytical view for monitoring trends. Existing student information systems, where available, are important for storing and processing official academic records, but record management alone does not necessarily provide integrated performance prediction, course-combination workload analysis, personalized study planning, or explainable field and department guidance. The project does not assume that Hawassa University has no existing digital systems. Instead, it will examine the systems and processes actually in use and identify the specific gaps that can be addressed within the project's scope.

To address these issues, the project proposes the design and implementation of the **AI-Powered Academic Intelligence & Student Performance Prediction System**, a web-based decision-support platform for the Faculty of Informatics at Hawassa University. The platform will provide a unified view of relevant academic information and support academic progress monitoring, rule-based academic guidance, and reporting. For Computer Science, the planned advanced functions include academic performance prediction and early warning, course-combination and workload analysis, and personalized study planning, subject to the availability and validation of suitable data. For Information Technology and Information Systems, the initial implementation will focus on student profiles, academic records, shared course information, basic progress monitoring, and limited advising based on verified common-course and programme requirements. A separate guidance function will support Natural Science freshmen in exploring available academic fields and eligible students in comparing engineering departments, using verified university rules and student-provided interests and preferences. The system will provide recommendations and explanations, not binding academic or placement decisions.

## 1.3 Objectives of the Project

### 1.3.1 General Objective

To design and implement a web-based AI-powered academic intelligence and decision-support system for Hawassa University's Faculty of Informatics that supports student academic information management, academic progress monitoring, performance analysis, workload management, academic advising, personalized study planning, and academic field and department selection guidance.

### 1.3.2 Specific Objectives

The specific objectives of the project are:

1. To review relevant literature, existing academic information systems, educational data mining approaches, learning analytics applications, and AI-supported academic advising systems.
2. To investigate the existing academic information management, advising, course-selection, and student-placement processes relevant to the project through questionnaires, interviews, observation, and document analysis.
3. To identify and model the functional and non-functional requirements of the proposed system in consultation with relevant stakeholders.
4. To design an integrated system architecture, database structure, user interfaces, and system models that support the Faculty of Informatics and the defined freshman guidance function.
5. To develop user authentication and role-based access control for students, lecturers or instructors, academic advisors, department-level users, and system administrators according to approved responsibilities.
6. To implement student academic profile, department, programme, course, curriculum, registration, assessment, and academic-result information management functions within the agreed project boundaries.
7. To implement academic progress monitoring and rule-based checks for verified prerequisites, programme requirements, and academic progression conditions.
8. To develop a field-selection guidance function for Natural Science freshmen and an engineering department-selection guidance function for eligible students, using verified institutional criteria together with students' academic information, interests, and preferences.
9. To develop academic performance prediction and early-warning functions for Computer Science students, provided that sufficient authorized historical data are available and the resulting models can be appropriately evaluated.
10. To implement course-combination workload analysis and relevant timetable, examination, and assessment-deadline conflict checks for the Computer Science feature scope, subject to the availability of reliable scheduling data.
11. To implement personalized study-planning support for Computer Science students based on course demands, academic priorities, and student-identified available study time.
12. To provide AI-assisted academic advising support that presents understandable recommendations and allows authorized academic advisors to review and make decisions.
13. To develop reporting, dashboard, and notification functions for authorized users.
14. To test the system through unit, integration, system, security-related, and user-acceptance testing, and evaluate whether the implemented functions satisfy the identified requirements.

## 1.4 Scope and Limitations

### 1.4.1 Scope (In-Scope)

#### Geographical and institutional scope

The project is limited to Hawassa University, Institute of Technology, School of Informatics, with primary academic coverage of the Faculty of Informatics and its three departments:

- Computer Science (CS)
- Information Technology (IT)
- Information Systems (IS)

The system will be developed as one integrated platform rather than as three independent departmental applications. The project also includes a focused guidance function for Natural Science freshmen and eligible students considering engineering departments. It does not attempt to manage all academic services of every faculty at Hawassa University.

#### Target users

The intended users and stakeholders are:

- **Students:** access their permitted academic information, monitor progress, receive relevant guidance, and use the functions available to their department and academic stage.
- **Lecturers/instructors:** access and manage course or assessment information only where such responsibilities are authorized by the institution.
- **Academic advisors:** review student academic information, examine system-generated guidance, and record or provide academic advice.
- **Department heads or authorized department representatives:** access appropriate departmental summaries and reports.
- **System administrators:** manage user accounts, roles, system configurations, and technical operations.
- **Authorized academic-record personnel:** may provide, verify, or maintain official academic information if the university approves their participation and access.
- **Natural Science freshmen and eligible Engineering-pathway students:** use the field and department guidance function, subject to verified placement rules and the availability of approved information.

The exact roles and permissions will be finalized during requirements gathering with the university.

#### Functional scope

The proposed system includes the following functional areas:

**1. User authentication and access management**

- User login and logout.
- Role-based access control.
- User account and role administration.
- Access restrictions based on authorized responsibilities.
- Audit records for relevant system activities.

**2. Academic information management**

- Student academic profiles.
- Department and academic programme information.
- Course and curriculum information.
- Course prerequisites and programme requirements, where officially verified.
- Course offerings, registrations, assessment information, and academic results, subject to approved data access.
- Academic-period and semester information.

**3. Academic progress monitoring**

- Display of available semester and cumulative academic performance information.
- Monitoring of completed and outstanding courses and credits where the required records are available.
- Identification of repeated or failed courses from verified records.
- Rule-based checks against approved curriculum and programme requirements.
- Basic progress monitoring for CS, IT, and IS.

**4. Academic performance prediction and early warning**

- Performance prediction for Computer Science students as the primary initial machine-learning scope.
- Use of relevant historical academic records and permitted current indicators.
- Presentation of prediction results with appropriate explanations and limitations.
- Early-warning indicators intended to help students and advisors identify possible academic difficulties.
- Model evaluation using suitable validation methods and performance measures.

Prediction for IT and IS is not included in the initial machine-learning scope unless sufficient relevant data become available and separate validation demonstrates that such prediction is appropriate.

**5. Academic workload and course-combination analysis**

- Analysis of the combined workload of selected courses for the Computer Science scope.
- Consideration of course credit values and other verified workload indicators.
- Identification of timetable, examination, or assessment-deadline conflicts where reliable scheduling data are available.
- Identification of potentially demanding course combinations for student and advisor review.

**6. Personalized study planning**

- Support for preparing a study plan based on registered courses, academic priorities, and available study time.
- Allocation of study tasks to planned periods.
- Monitoring of student-reported study-plan progress.
- Adjustment of plans by students according to their circumstances.

**7. Academic advising support**

- Presentation of relevant academic records and progress information to students and authorized advisors.
- Rule-grounded recommendations based on verified prerequisites and programme requirements.
- Explanations for recommendations and warnings.
- Recording of advising information where authorized.
- Human review of recommendations before any consequential academic decision.

**8. Academic field and department selection guidance**

This function covers two guidance stages:

- **Natural Science field selection:** help Natural Science freshmen compare the academic fields officially available to them, based on verified eligibility information, academic strengths, interests, and preferences.
- **Engineering department selection:** help students who are eligible for the Engineering pathway compare available engineering departments or programmes. The available options may include Civil Engineering, Chemical Engineering, Mechanical Engineering, Electrical Engineering, Computer Science, Information Technology, and Information Systems, but the final list must match the university's approved placement options for the relevant academic year.

The guidance will provide explanations and comparisons. It will not assign students to fields, determine official eligibility independently of university rules, or guarantee placement.

**9. Reporting, dashboards, and notifications**

- Student-oriented academic summaries.
- Department-level reports for authorized users.
- Performance and progress summaries within the available data scope.
- Relevant alerts and notifications.
- Reports that respect user roles and data-access permissions.

#### Platform and deployment boundary

The proposed product is a responsive web application accessible through supported modern web browsers on desktop and mobile devices. The initial project is limited to the web platform. A separate native Android or iOS application is not included. The deployment environment will be selected based on available university infrastructure, project resources, security requirements, and supervisor or institutional direction.

#### Department-specific feature coverage

| Feature area | Computer Science | Information Technology | Information Systems | Natural Science freshmen / Engineering pathway |
|---|---|---|---|---|
| Student profile and permitted academic information | Included | Included | Included | Only information required for guidance |
| Shared course and curriculum information | Included | Included | Included | Relevant programme/field information |
| Basic academic progress monitoring | Included | Included | Included | Not applicable as a department progress function |
| Rule-based prerequisite and programme checks | Included | Limited, for verified rules | Limited, for verified rules | Eligibility checks using verified placement rules |
| Advanced ML performance prediction | Primary implementation scope, data-dependent | Excluded initially | Excluded initially | Excluded |
| Advanced workload and course-combination analysis | Included, data-dependent | Excluded initially | Excluded initially | Excluded |
| Personalized study planning | Included | Excluded initially | Excluded initially | Excluded |
| Basic academic advising support | Included | Limited | Limited | Field/department guidance |
| Field and engineering department selection guidance | Not applicable as a freshman function | Not applicable as a freshman function | Not applicable as a freshman function | Included for the defined stages |
| Reports and dashboards | Included according to role | Basic/selected reports | Basic/selected reports | Guidance outputs only |

The platform will use a shared course information model. A course that is genuinely common to multiple departments will be represented once in the central course catalogue and linked to the relevant department curricula or programme structures. Student registrations and results will remain associated with the individual student and the applicable academic programme or offering. Course equivalence will be verified using approved course codes, credits, content, and curriculum information before courses are treated as common.

### 1.4.2 Limitations (Out-of-Scope)

The following limitations define what the project will not claim to deliver within its initial implementation:

1. **University-wide academic management:** The system will not replace or implement the complete student information or enterprise resource planning system of Hawassa University.
2. **Official student placement:** The system will not make, approve, or guarantee official placement decisions for Natural Science freshmen or Engineering students. Final placement remains under the authority of the university.
3. **Unsupported machine-learning predictions:** The system will not provide performance predictions for IT, IS, or freshman field selection merely because an algorithm can be trained. Such predictions require appropriate data, a defined prediction target, and separate validation.
4. **Replacement of academic advisors:** The system will not replace human academic advisors, department authorities, registrars, or other authorized university decision-makers.
5. **Automatic changes to official academic records:** The system will not independently change official grades, registrations, academic standing, graduation eligibility, or placement records. Such changes remain subject to authorized institutional procedures.
6. **Unverified institutional rules:** The system will not treat assumed prerequisites, placement criteria, course equivalencies, credit limits, or graduation requirements as official. Only verified rules will be used.
7. **Guaranteed prediction accuracy:** The project will not promise a particular prediction accuracy before testing on appropriate data. If the available data are inadequate, the relevant prediction feature will be restricted to a prototype or excluded from operational use.
8. **Unapproved external integrations:** Integration with external university databases, national education systems, SMS gateways, or third-party services will not be assumed. It will depend on authorization, technical access, and available resources.
9. **Native mobile applications:** Separate Android and iOS applications are outside the initial scope; mobile access will be through the responsive web interface.
10. **Automated lecturer or course quality ranking:** The system will not automatically rank lecturers or declare a course to be ineffective based on student results or limited feedback.
11. **Unverified career or labour-market predictions:** The system may present verified general programme information, but it will not guarantee employment outcomes or predict individual career success.
12. **Full coverage of other faculties:** The system will not provide full academic management or advising functionality for Health Sciences, other Natural Science programmes, or other university faculties. The freshman guidance function is limited to comparing approved available options at the relevant transition stages.

The practical extent of implementation will also depend on access to authorized academic records, official curriculum and placement documents, stakeholder participation, development time, and available computing and hosting resources.

## 1.5 Significance of the Project

The proposed system is expected to provide practical value to several stakeholders.

### Students

- Provides a consolidated view of permitted academic information and progress.
- Helps students understand completed courses, outstanding requirements, and academic standing.
- Offers early-warning information when validated analysis indicates possible academic difficulty.
- Helps Computer Science students review course combinations and plan study activities.
- Provides Natural Science freshmen and eligible Engineering-pathway students with structured comparisons of available fields or departments.
- Explains the basis of recommendations so students can make more informed decisions.
- Improves access to academic information through a web-based interface.

### Academic advisors

- Provides a structured view of relevant student academic information.
- Helps advisors identify students who may require additional attention.
- Presents rule-based and data-supported recommendations for review.
- Supports more consistent advising by making verified programme requirements and academic history easier to consult.
- Preserves the advisor's responsibility to interpret the student's circumstances and make professional judgments.

### Lecturers and instructors

- Where authorized, supports access to relevant course and assessment information.
- May help identify patterns in course-level performance for academic review.
- Provides structured information that can support discussions about student learning needs.
- Does not automatically evaluate or rank lecturers.

### Department heads and authorized academic managers

- Provides appropriate summaries of academic progress and performance.
- Supports monitoring of department-level trends where data access is authorized.
- Helps identify areas that may require academic attention or further investigation.
- Supports evidence-informed planning without replacing official reporting and decision-making processes.

### Faculty and university

- Demonstrates how academic information, rule-based decision support, and educational analytics can be integrated in a faculty-focused web platform.
- May reduce the effort required to gather information from separate sources for selected advising tasks.
- Provides a basis for evaluating the usefulness and feasibility of academic intelligence functions in the local institutional context.
- Encourages more systematic use of authorized academic data while recognizing privacy, security, and governance responsibilities.

### Academic and research community

- Provides a practical case study of applying educational data mining, learning analytics, decision-support rules, and web technologies in a higher education context.
- May provide a foundation for future research on explainable academic prediction, workload analysis, and academic pathway guidance.
- Highlights the importance of evaluating analytical models using institution-specific data rather than assuming that results from other datasets will generalize.

## 1.6 Feasibility of the Project

The feasibility of the proposed project is considered in terms of technical, economic, operational, and schedule feasibility. These are preliminary assessments and must be confirmed as the project team verifies available data, institutional permissions, infrastructure, and the project calendar.

### 1.6.1 Technical Feasibility

The proposed system is technically feasible as a web-based application using established software development technologies. A browser-based frontend, server-side application, relational database, and separate analytical components can be integrated through defined interfaces. Python-based tools can support data preparation and machine-learning experiments, while a relational database can store structured academic information and application records.

The proposed technical approach separates different types of decision logic:

- Machine-learning models will be considered for Computer Science performance prediction only when sufficient authorized historical data and clearly defined prediction targets are available.
- Rule-based logic will check prerequisites, curriculum requirements, eligibility conditions, and other official academic rules.
- Workload analysis will use structured course, credit, timetable, examination, and assessment information to identify combinations or conflicts.
- Study planning will use scheduling and constraint logic to help students organize study tasks around available time and academic priorities.
- AI-assisted advising, if included in the implemented interface, will be grounded in verified institutional rules and system information rather than being allowed to invent official requirements.

The technical design can be developed incrementally, beginning with authentication, academic information management, and basic progress monitoring before advanced analytics are integrated. This reduces the risk of making the entire system dependent on the availability of machine-learning data.

Technical feasibility depends on obtaining approved access to relevant academic records and official documents. It also depends on confirming the university's placement rules for the freshman guidance component, the availability and reliability of course and timetable information, and the hardware or hosting environment in which the system will be tested or deployed. If historical records are unavailable or insufficient, the team can demonstrate the analytical workflow with clearly labelled sample or synthetic data, but such data cannot be used to claim validated prediction performance for Hawassa University students.

### 1.6.2 Economic Feasibility

The project is expected to be economically feasible as an academic software-development project because it can be built primarily with open-source technologies and existing development equipment. Candidate tools such as Python, Django, PostgreSQL, scikit-learn, Git, and commonly available code editors do not require commercial software licences for ordinary development use. The use of open-source software can reduce direct licensing expenses.

Potential costs may include internet access, electricity, printing and documentation, data collection, transport for interviews or institutional visits, and hosting or deployment if university infrastructure is not available. The project may also require access to suitable computers for development and testing. The actual cost will depend on resources already available to the project team and the university.

A detailed monetary budget should be prepared using actual local prices and the resources available to the team. No exact cost total is asserted in this chapter because current quotations, transport requirements, hosting arrangements, and available equipment have not yet been confirmed.

### 1.6.3 Operational Feasibility

The proposed system is intended to support existing academic activities rather than replace institutional processes. Students can use the platform to view permitted information and receive guidance, while advisors and other authorized personnel can use it to review relevant information and recommendations. Role-based access will limit users to functions and records appropriate to their responsibilities.

The system's operational usefulness depends on several conditions:

- Students and academic staff must be willing and able to use the web application.
- Academic records and curriculum information must be accurate and maintained by authorized personnel.
- Official programme, prerequisite, and placement rules must be provided and validated by the relevant university offices.
- The system's recommendations must be understandable and must not be treated as official decisions.
- Users must receive basic orientation or instructions.
- Privacy, confidentiality, and institutional data-handling requirements must be followed.

The project will investigate these conditions through stakeholder consultation. Operational feasibility will be strengthened by designing the system around actual user roles and existing university procedures.

### 1.6.4 Schedule Feasibility

The project can be organized into sequential but overlapping phases: requirements investigation, analysis, design, implementation, testing, documentation, and demonstration. A staged development approach allows the team to complete essential academic information and access-management functions before attempting advanced analytical features.

The indicative work plan in Section 1.7 provides a proposed sequence of activities. The final schedule must be aligned with the official project calendar, supervisor feedback, access to university data, and the time required for institutional approvals. The most significant schedule risks are delays in obtaining academic records or placement documents, changes to requirements after stakeholder consultation, and the time needed to clean and validate data for machine-learning experiments. The project will manage these risks by prioritizing core functions and treating advanced prediction as conditional on data readiness.

## 1.7 Methodology and Work Plan

### 1.7.1 Software Process Model

The project will use an iterative and incremental software development approach, supported by prototyping and regular supervisor and stakeholder feedback. This approach is suitable because the system contains several related modules, and some requirements—particularly academic placement rules, data availability, and user permissions—must be confirmed through consultation with the university.

The work will be organized into the following activities:

1. **Planning and requirements investigation:** define the project boundaries, identify stakeholders, examine available documents, and collect requirements.
2. **System analysis:** model user roles, workflows, functional requirements, non-functional requirements, and relevant academic rules.
3. **System design:** prepare the system architecture, database design, user-interface prototypes, and system models.
4. **Incremental implementation:** develop the application in modules, beginning with authentication and academic information management, followed by progress monitoring, guidance, and the advanced functions that are feasible.
5. **Testing and evaluation:** conduct unit, integration, system, and user-acceptance testing; evaluate analytical models separately where data are available.
6. **Deployment preparation and documentation:** prepare the demonstration or deployment environment, complete technical documentation, and present the project.

The team will review progress with the supervisor at the end of each major iteration. Changes to requirements will be documented and assessed against the approved project scope.

### 1.7.2 Data Collection Methods

The project will use primary and secondary data collection methods to understand existing practices and identify system requirements.

**Questionnaires:** A structured questionnaire will be distributed to students from Computer Science, Information Technology, and Information Systems. It will collect information about academic challenges, course workload, study planning, academic progress monitoring, advising experiences, and expectations for the proposed system. A separate set of questions may be used for Natural Science freshmen or students who have recently completed the relevant field-selection process, where access to such participants is approved. Participation will be voluntary, and the questionnaire will avoid collecting unnecessary personal identifiers.

**Interviews:** Semi-structured interviews will be conducted with relevant academic advisors, lecturers or instructors, department representatives, and authorized academic-record personnel, subject to their availability and institutional approval. Interviews will explore current advising workflows, academic record handling, course and curriculum information, placement procedures, reporting needs, and institutional rules.

**Document analysis:** Relevant official documents will be examined where access is authorized. These may include curriculum documents, course catalogues, prerequisite lists, academic regulations, placement guidelines, registration procedures, and report formats. These documents will be used to identify rules that can be represented in the system. Unverified information will not be encoded as an official rule.

**Direct observation:** Where permission is granted, relevant academic information and advising processes may be observed to understand how users obtain information, perform tasks, and communicate academic decisions.

**Academic-record analysis:** If the university authorizes access, historical academic records will be examined for the Computer Science performance-prediction component. Data preparation will include checking completeness, consistency, duplicate records, missing values, and the suitability of candidate variables. Personal identifiers will be minimized or removed for analysis where appropriate. The team will not use official records without the required institutional permission.

The collected information will be analysed to identify recurring problems, user expectations, business rules, and system requirements. Questionnaire responses will primarily support requirements analysis and prioritization; they will not automatically constitute a suitable machine-learning training dataset. Prediction models require an appropriately structured historical academic dataset with defined outcomes.

### 1.7.3 Tools and Technologies

The following technologies are proposed for implementation. They form a coherent candidate stack for the project and should be confirmed by the project team and supervisor before implementation begins.

| Area | Proposed technology | Intended use |
|---|---|---|
| Frontend | HTML5, CSS3, JavaScript, Bootstrap | Responsive user interface |
| Backend | Python with Django | Application logic, authentication, role-based access, and web services |
| Database | PostgreSQL | Structured storage of academic and application data |
| Data analysis | Python, Pandas, NumPy | Data cleaning, preparation, and analysis |
| Machine learning | Scikit-learn | Model development and evaluation for eligible prediction tasks |
| Visualization | Chart.js or equivalent JavaScript charting library | Academic dashboards and analytical summaries |
| Development environment | Visual Studio Code or another available code editor | Source-code development |
| Version control | Git | Source-code management and collaboration |
| Diagramming and modelling | Draw.io / diagrams.net | Use-case, activity, sequence, architecture, and database diagrams |
| Testing | Django testing tools and appropriate API/browser testing tools | Unit, integration, and system testing |
| Operating environment | Linux or Windows development environment; deployment environment to be confirmed | Development, testing, and deployment |

The proposed stack may be adjusted if technical constraints, supervisor direction, team experience, or university infrastructure require a change. Any change should be documented so that the technology choices remain consistent across the implementation and final documentation.

### 1.7.4 System Implementation and Analytical Approach

The system will be implemented as an integrated web application with modules that share a common academic data model. The central data model will represent departments, programmes, courses, curriculum versions, course offerings, student registrations, assessments, and results. A course may be linked to more than one department curriculum when the institution confirms that the courses are equivalent. Student registrations and results will remain linked to the relevant student and academic offering.

The implementation will distinguish among four types of system logic:

1. **Administrative and information-management logic:** handles accounts, permissions, academic profiles, courses, curricula, registrations, assessments, and records.
2. **Rule-based academic logic:** checks verified prerequisites, programme requirements, placement eligibility rules, and academic progression conditions.
3. **Analytical logic:** examines workload and scheduling information and, where data permit, uses machine learning to estimate Computer Science student performance.
4. **Guidance and planning logic:** presents field and department comparisons, academic recommendations, and study plans with explanations and human review where required.

For machine-learning experiments, the team will define the prediction target before selecting features. Variables that reveal the outcome after it has occurred will be excluded to reduce target leakage. Where the dataset permits, chronological or cohort-based separation will be considered so that evaluation reflects prediction on later or unseen student records. Performance will be assessed using suitable measures such as precision, recall, F1-score, confusion matrix, and accuracy; additional measures may be used where class imbalance makes them appropriate. A simple baseline will be included for comparison. No prediction model will be described as reliable solely on the basis of a high accuracy figure.

### 1.7.5 Testing and Evaluation Methods

Testing will be conducted at several levels:

- **Unit testing:** verifies individual functions such as authentication checks, prerequisite validation, workload calculations, and data-processing routines.
- **Integration testing:** verifies communication among the frontend, backend, database, and analytical components.
- **System testing:** checks that complete workflows operate according to the functional and non-functional requirements.
- **Security-related testing:** examines access restrictions, input validation, session handling, and protection against unauthorized access to academic records.
- **User-acceptance testing:** obtains feedback from representative users, subject to their availability and approval, to assess whether the implemented workflows are understandable and meet the agreed requirements.
- **Model evaluation:** evaluates any machine-learning model using a suitable held-out or chronological test set and appropriate classification or regression metrics. This evaluation is separate from ordinary software testing.

Errors identified during testing will be recorded, prioritized, corrected, and retested. User feedback will be used to refine the interface and workflows where changes remain within the approved scope.

### 1.7.6 Schedule and Milestones

The following is an indicative 16-week work plan for organizing the project. It is a planning proposal, not a confirmed university deadline. The weeks must be adjusted to the official academic calendar and supervisor-approved milestones.

| No. | Activity | Indicative period | Expected milestone/output |
|---:|---|---|---|
| 1 | Review project guidelines, literature, and comparable systems | Weeks 1–2 | Literature and project-context review |
| 2 | Prepare instruments and obtain required permissions | Weeks 1–2 | Questionnaire, interview guide, and permission requests |
| 3 | Collect requirements through questionnaires, interviews, observation, and document analysis | Weeks 3–4 | Requirements and findings summary |
| 4 | Analyse workflows, actors, business rules, and system requirements | Weeks 4–5 | Approved requirements specification |
| 5 | Design architecture, database, interfaces, and system models | Weeks 5–7 | Design diagrams and interface prototypes |
| 6 | Implement authentication, roles, and academic information management | Weeks 8–9 | Working core application |
| 7 | Implement progress monitoring and rule-based academic guidance | Weeks 9–10 | Progress and rule-checking modules |
| 8 | Implement freshman field and Engineering department guidance | Weeks 10–11 | Guidance module using verified rules |
| 9 | Implement CS workload analysis and study-planning functions | Weeks 11–12 | Workload and study-planning modules |
| 10 | Prepare data and implement/evaluate CS performance prediction if data are approved and adequate | Weeks 10–13 | Evaluated model or documented data-readiness limitation |
| 11 | Integrate modules and implement reports and notifications | Weeks 13–14 | Integrated application |
| 12 | Conduct unit, integration, system, security-related, and user-acceptance testing | Weeks 14–15 | Test results and corrected system |
| 13 | Complete documentation, prepare demonstration, and submit | Week 16 | Final report and project demonstration |

The schedule allows some activities to overlap. For example, data preparation may begin while core application modules are being developed, provided that the required data access has been approved. If academic-record access is delayed or the data are insufficient, the team will prioritize the core system and document the limitation rather than make unsupported claims about prediction performance.

---

## Chapter One Summary

This chapter introduced the higher education information-management and academic-support domain, described the evolution from computerized academic records toward educational data mining, learning analytics, machine learning, and AI-supported advising, and presented the institutional context of the proposed project. It identified challenges associated with academic information access, performance monitoring, course workload, advising, and academic field or department selection. The chapter then stated the project's general and specific objectives, defined the institutional and functional scope, identified limitations, discussed the project's significance and preliminary feasibility, and presented the proposed development methodology, tools, testing approach, and indicative work plan.

The next chapter examines the existing academic processes and systems relevant to the project, including their functions, users, reporting practices, strengths, weaknesses, and the proposed system's response to the identified gaps.

---

## References

Almalawi, A., Soh, B., Li, A., & Samra, H. (2024). Predictive models for educational purposes: A systematic review. *Big Data and Cognitive Computing, 8*(12), Article 187. https://doi.org/10.3390/bdcc8120187

Alloug, I., Daoudi, M., & Oumaira, I. (2026). AI-based academic advising across the student lifecycle: A systematic literature review. *Information, 17*(4), Article 335. https://doi.org/10.3390/info17040335

Ersozlu, Z., Taheri, S., & Koch, I. (2024). A review of machine learning methods used for educational data. *Education and Information Technologies, 29*, 22125–22145. https://doi.org/10.1007/s10639-024-12704-0

Mohammed, J., Ayde, A., & Bedaso, M. (2023). *Predicting undergraduate students' achievement in Ethiopian higher learning institutions by employing a machine learning approach*. Jimma University Repository. https://repository.ju.edu.et/handle/123456789/8136

Nemomsa, G., Sharma, D. P., & Mulugeta, A. (2020). Predictive modeling for student performance analytics through data mining techniques. *[Publication details should be checked against the original repository record]*. Arba Minch University Institutional Repository. http://hdl.handle.net/123456789/1564

Stojanov, A., & Daniel, B. K. (2024). A decade of research into the application of big data and analytics in higher education: A systematic review of the literature. *Education and Information Technologies, 29*, 5807–5831. https://doi.org/10.1007/s10639-023-12033-8
