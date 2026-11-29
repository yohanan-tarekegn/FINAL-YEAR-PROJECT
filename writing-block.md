# CHAPTER ONE

# INTRODUCTION

## 1.1 Background of the Study

The advancement of information and communication technology has created opportunities to improve the way educational institutions manage academic information, monitor student progress, and support academic decision-making. Universities generate considerable amounts of academic data through student registration, course enrollment, assessment results, attendance records, semester grades, and academic progression. When properly collected and analyzed, these data can provide useful information about students' academic performance and help institutions make informed decisions.

Student academic performance is one of the major indicators used to assess the progress of students in higher education institutions. It is influenced by different factors, including previous academic achievement, performance in individual courses, attendance, assessment results, course workload, and students' learning activities. Understanding these factors can help students identify academic difficulties early and allow academic advisors and university departments to provide appropriate support.

Traditionally, academic performance monitoring has largely depended on examination results, semester grades, cumulative grade point averages (CGPA), and discussions between students and academic advisors. Although these approaches provide important information, they may not always provide an early indication of possible academic difficulties. For example, a student may experience challenges in several courses during a semester, but the seriousness of the situation may not become clear until examination results are released. Similarly, academic advisors may need to examine different academic records manually before identifying students who require additional support.

Educational Data Mining (EDM) and Learning Analytics have introduced methods for extracting meaningful information from educational data. Educational Data Mining applies data mining and machine learning techniques to educational information in order to identify patterns and support educational decision-making. Learning analytics focuses on collecting, measuring, analyzing, and interpreting data about learners and their learning environments to understand and improve learning processes (Baker & Inventado, 2014; Romero & Ventura, 2020).

Machine learning techniques can be applied to historical academic records to identify patterns associated with student performance. Classification algorithms can, for example, estimate whether a student is likely to pass or fail a particular course, while regression algorithms can be used to estimate numerical academic outcomes when suitable data are available. Such predictions can support early identification of students who may need academic assistance. However, predictions should be treated as estimates rather than guaranteed outcomes.

Beyond performance prediction, academic decision-making involves several related activities. Students must select courses that satisfy their program requirements, consider prerequisite courses, manage semester credit loads, and plan their study activities. They may also experience difficulties when examination dates, assignment deadlines, and other academic activities occur close together. These issues indicate that academic support should not be limited to predicting grades; it should also help students understand their academic progress and make informed decisions.

Artificial Intelligence (AI) can support these activities by combining machine learning, rule-based processing, scheduling techniques, and natural-language interaction. A system can use machine learning to estimate academic risk, institutional academic rules to check course eligibility and degree requirements, and scheduling logic to identify timetable or assessment conflicts. An AI-assisted advisory component can then present the results in understandable language and provide recommendations based on the available academic information.

At Hawassa University, students follow academic programs that require them to complete specified courses and satisfy academic requirements throughout their studies. Students may need guidance when selecting courses, managing semester workloads, understanding their academic standing, and planning their progress toward graduation. The availability, organization, and accessibility of relevant academic information are therefore important considerations when developing a system to support these activities. The specific procedures and information currently used by the concerned department will be examined during the requirements-gathering stage of this project.

This project proposes the development of an **AI-Powered Academic Intelligence and Student Performance Prediction System**. The proposed system will use available academic information to predict student performance, identify possible academic risks, support academic advising, analyze semester workload, and assist students in preparing feasible study plans. It will also provide academic progress information and recommendations based on applicable program requirements.

The system is intended to serve as a decision-support tool for students, lecturers, and authorized academic advisors. It will not replace academic advisors or make final academic decisions on behalf of the university. Instead, it will provide relevant information and explainable recommendations that can support students and academic staff in making better-informed decisions.

## 1.2 Statement of the Problem

Universities maintain academic records to monitor student performance and determine academic progression. However, academic information is not always sufficient by itself to provide timely guidance about students who may be experiencing difficulties. When academic performance is mainly reviewed after assessments or at the end of a semester, students who are struggling may not receive support early enough. Furthermore, students may find it difficult to evaluate their course combinations, understand prerequisite requirements, manage semester workloads, and organize their study activities effectively.

The general problem addressed by this project is the limited availability of integrated, data-driven academic decision support that combines student performance analysis with practical academic guidance. Although academic records can reveal patterns in student achievement, these patterns may require additional analysis before they can be translated into useful recommendations for students and academic advisors.

More specifically, students may have difficulty identifying courses in which they are at academic risk, understanding how their previous performance relates to their current academic progress, and determining whether their planned course load is manageable. Academic advisors may also need to examine multiple records and institutional requirements when advising students about course registration, prerequisite completion, academic progression, and possible graduation delays. In addition, conflicts between examination dates, assignment deadlines, and other academic activities can make semester planning more difficult.

Therefore, there is a need for a system that can analyze available academic records, estimate student performance, identify potential academic risks, and provide relevant recommendations. The proposed AI-Powered Academic Intelligence and Student Performance Prediction System will address these problems by integrating predictive analysis, academic rule checking, workload analysis, study planning, and AI-assisted academic advising within a single web-based platform.

The actual extent of these problems at the selected department will be investigated through interviews, observation, and examination of available academic documents and records. The system will be designed according to the requirements identified during this investigation.

## 1.3 Objectives of the Project

### 1.3.1 General Objective

The general objective of this project is to design and develop an AI-Powered Academic Intelligence and Student Performance Prediction System that analyzes available academic data to predict student performance, identify potential academic risks, and provide personalized academic recommendations to support students and academic advisors at Hawassa University.

### 1.3.2 Specific Objectives

The specific objectives of the project are:

1. To investigate the existing academic information management and student advising processes within the selected academic department.
2. To identify and collect relevant academic data, including historical student performance, course information, assessment results, and academic program requirements, subject to institutional approval and availability.
3. To analyze and preprocess collected academic data to prepare suitable datasets for machine learning and academic analysis.
4. To develop and evaluate a machine learning model that predicts student performance in selected courses based on available historical and current academic information.
5. To identify students who may be at risk of poor academic performance and provide early-warning information based on model predictions.
6. To develop an academic advising component that checks course prerequisites, registration eligibility, academic progress, and applicable degree requirements.
7. To develop a semester workload analysis component that examines course combinations, credit loads, and available assessment schedules.
8. To develop a study planning component that helps students organize their available study time according to course requirements and identified academic risks.
9. To integrate an AI-assisted advisory interface that explains academic analysis results and provides recommendations using verified academic information.
10. To design and implement dashboards and reports that allow authorized users to monitor student academic progress and relevant performance patterns.
11. To test and evaluate the developed system in terms of functionality, usability, prediction performance, reliability, and security.

## 1.4 Scope of the Study

The scope of this project defines the academic environment, users, data, and system functionalities that will be addressed during development. The project will focus on building a practical prototype rather than attempting to develop a complete university-wide academic management system.

### 1.4.1 Geographical and Institutional Scope

The project will be conducted with reference to Hawassa University, Institute of Technology, School of Informatics. The initial implementation will focus on the selected undergraduate academic program or department for which the project team can obtain sufficient and authorized academic information.

The system will be designed so that its structure can potentially be extended to other departments in the future. However, the initial implementation and evaluation will be limited to the selected academic context.

### 1.4.2 Functional Scope

The proposed system will include the following major functional components.

**1. Student Performance Prediction**

The system will analyze available academic records to estimate student performance in selected courses. Candidate input variables may include previous semester GPA, CGPA, previous course grades, current assessment scores, attendance information, credit hours, and academic performance history, depending on the availability and quality of the data.

The prediction component will identify possible academic risks and present the results in an understandable format. The model will be trained and evaluated using appropriate machine learning techniques. The final algorithms and input variables will be selected based on dataset characteristics and experimental evaluation.

**2. Academic Early-Warning System**

The system will use performance predictions and available academic indicators to identify students who may require additional academic support. It will present warning information to authorized users and provide explanations based on the available evidence.

The early-warning feature will support intervention and guidance rather than automatically classify students as unsuccessful.

**3. AI Academic Advisor**

The academic advising component will help students understand their academic progress and make informed course-related decisions. It will provide support for:

- Checking course prerequisites.
- Checking course registration eligibility based on available academic rules.
- Reviewing completed and remaining degree requirements.
- Identifying courses that may need to be repeated.
- Reviewing academic progress toward graduation.
- Estimating possible graduation delays when sufficient program information is available.
- Recommending suitable course selections based on academic history and institutional requirements.

The advising component will use verified academic rules and program information. Recommendations will be advisory and will not replace decisions made by authorized university personnel.

**4. Semester Workload Intelligence**

The system will analyze the academic workload associated with a student's selected courses. It will consider available information such as course credit hours, assessment schedules, assignment deadlines, and examination dates.

The component will identify potentially demanding course combinations and highlight situations where multiple assessments occur within a short period. Where timetable and assessment information is available, it will also identify scheduling conflicts.

**5. Personalized Study Planner**

The system will assist students in preparing weekly study plans based on their enrolled courses, available study hours, academic priorities, and identified performance risks.

Students will be able to provide their available study time and review suggested study allocations. Where implemented, students will also be able to track planned and completed study activities.

The study planner will provide guidance rather than guarantee academic improvement.

**6. Academic Progress Dashboard and Reports**

The system will provide dashboards and reports that summarize relevant academic information. These may include:

- Student performance history.
- Course-level performance information.
- Predicted academic risk.
- Semester workload information.
- Degree completion progress.
- Study-plan progress.
- Academic recommendations.

Access to individual student records will be restricted according to user roles and permissions.

**7. Limited Department and Degree Recommendation**

Where reliable program information and approved student information are available, the system may provide a limited advisory feature to help eligible students compare available academic departments or degree programs.

The recommendation may consider relevant subject performance, student interests, program requirements, and eligibility conditions. It will present suitable options with explanations rather than declaring one program to be the only correct choice.

This feature will be limited to the program options for which reliable information is available. It will not attempt to predict a student's entire future career success. If adequate data cannot be obtained, the feature will be implemented using transparent program requirements and multi-criteria rules rather than unsupported machine learning predictions.

### 1.4.3 User Scope

The proposed system will support the following categories of users:

- **Students:** Access their academic information, view performance predictions, receive academic recommendations, analyze semester workload, and prepare study plans.
- **Lecturers:** Access permitted academic information and review relevant course performance summaries.
- **Academic Advisors:** Review assigned students' academic progress, examine early-warning information, and provide academic guidance.
- **Department Heads or Authorized Administrators:** Manage relevant academic information, monitor permitted academic reports, and oversee system users and configurations.

The exact roles and permissions will be finalized during requirements analysis.

### 1.4.4 Data Scope

The system will use relevant data that can be obtained through authorized institutional access. The expected data categories include:

- Student academic records.
- Previous semester GPA and CGPA.
- Previous course grades.
- Current assessment results, where available.
- Course information and credit hours.
- Course prerequisite information.
- Academic program and curriculum requirements.
- Course registration information.
- Examination schedules and assignment deadlines, where available.
- Student study availability and study-plan information, where voluntarily provided.

Not all data categories are guaranteed to be available. The final dataset and system functions will depend on data accessibility, quality, completeness, and institutional approval.

### 1.4.5 Technological Scope

The proposed system will be developed as a responsive web-based application. It will combine a web application interface, backend services, a database, machine learning components, and academic rule-processing mechanisms.

The system will use machine learning for performance prediction, rule-based processing for academic eligibility and degree requirements, scheduling logic for workload and conflict analysis, and an AI-assisted interface for explaining results and recommendations.

## 1.5 Significance of the Project

The proposed system is expected to provide benefits to students, academic advisors, lecturers, the selected academic department, and future researchers.

### 1.5.1 Students

The system will help students understand their academic progress and identify courses in which they may experience difficulties. It will provide information about possible academic risks, course eligibility, workload, and study planning. This may help students make better-informed academic decisions and seek assistance earlier.

### 1.5.2 Academic Advisors

The system will provide academic advisors with organized information about student performance, academic risks, and degree progress. It will help reduce the effort required to examine different academic records manually and provide information that can support more informed advising sessions.

### 1.5.3 Lecturers

Lecturers may benefit from summarized course performance information that helps them understand general student performance patterns. Such information can support academic discussions and identify areas that may require additional attention. The system will not use course results alone to judge individual lecturer effectiveness.

### 1.5.4 Department and University

The system may support academic monitoring and planning by providing relevant reports about student performance, course outcomes, and academic progression. It may also help authorized academic personnel identify areas where additional student support is required.

### 1.5.5 Future Researchers and Developers

The project may serve as a reference for future research and development in educational data mining, learning analytics, student performance prediction, AI-assisted academic advising, and academic decision-support systems.

It may also provide a foundation for extending the system to additional departments or integrating it with existing university information systems in future work.

## 1.6 Limitations of the Study

Although the proposed system is designed to address several academic support needs, the project may face limitations during data collection, development, and evaluation.

The anticipated limitations include:

1. **Limited access to academic records:** Access to student academic information may require formal institutional approval. Restrictions may limit the number of records or semesters available for model development.

2. **Data quality and completeness:** Historical records may contain missing values, inconsistent formats, or incomplete assessment information. These issues may affect the quality of the dataset and the performance of the prediction model.

3. **Limited training data:** The selected department may not have sufficient historical records for every course or student category. This may restrict the machine learning algorithms that can be applied and the reliability of some predictions.

4. **Limited generalization:** A model trained using data from one academic department or program may not perform equally well in other departments or universities. Therefore, the initial system will not claim nationwide applicability.

5. **Availability of workload information:** Accurate timetable, assignment, and examination information may not always be available in a structured format. Consequently, some workload analysis features may be limited to the information that can be collected.

6. **Self-reported study information:** Study hours, study habits, and personal availability may be provided by students themselves. Such information may not always be accurate or independently verifiable.

7. **Time and resource constraints:** The project must be completed within the academic project period and available resources. Therefore, some advanced features may be simplified or left for future development.

8. **Prediction uncertainty:** Machine learning predictions are estimates based on available historical information. Student performance can also be influenced by factors that are not included in the dataset. The system cannot guarantee a particular academic result.

These limitations will be considered during system design and evaluation. Where a required data source is unavailable, the related feature will be adjusted rather than supported by invented or unreliable information.

## 1.7 Methodology

The project will follow a systematic software development methodology to investigate the existing academic processes, determine system requirements, design the proposed solution, implement its components, and evaluate the completed prototype.

An iterative and incremental development approach will be used. This approach allows the system to be developed in manageable components, tested progressively, and improved based on feedback from the project advisor and relevant stakeholders.

The methodology will cover data collection, system analysis and design, system implementation, machine learning model development, testing, and deployment.

### 1.7.1 Data Collection Methodology

Relevant information will be collected from primary and secondary sources to understand the existing academic processes and determine the requirements of the proposed system.

The following data collection techniques will be considered.

**1. Interviews**

Interviews will be conducted with selected academic advisors, lecturers, department personnel, and other relevant stakeholders. The interviews will help identify existing academic advising procedures, student performance monitoring practices, challenges in academic decision-making, and expectations for the proposed system.

Both structured and semi-structured questions may be used depending on the information required.

**2. Observation**

Observation will be used to understand relevant academic activities and procedures within the selected department. This may include observing how students obtain academic guidance, how course-related information is communicated, and how academic records are reviewed, subject to permission.

**3. Document and Record Analysis**

Relevant academic documents and records will be examined to identify the information required by the system. These may include:

- Academic curricula and course catalogs.
- Course prerequisite documents.
- Student academic records.
- Semester grade reports.
- Course registration information.
- Examination schedules.
- Academic regulations and guidelines.

Student academic records will only be accessed and used with appropriate institutional authorization. Personal identifiers will be removed or replaced with coded identifiers where possible.

**4. Questionnaires**

Questionnaires may be distributed to selected students to understand their experiences with academic advising, workload management, and study planning. The collected responses will help identify user expectations and determine the usability requirements of the proposed system.

**5. Secondary Data Sources**

Existing academic research, books, journal articles, conference papers, and other relevant publications will be reviewed to understand the application of machine learning, educational data mining, learning analytics, and AI-assisted academic advising.

### 1.7.2 System Analysis and Design Methodology

The project will follow the main activities of the Software Development Life Cycle (SDLC), including planning, requirements analysis, system design, implementation, testing, and deployment.

During the analysis phase, the project team will examine the existing academic processes and identify the functional and non-functional requirements of the proposed system.

The design phase will translate the identified requirements into technical models and system structures. The following design activities will be performed:

- Identification of system actors and their responsibilities.
- Preparation of use-case diagrams and descriptions.
- Development of activity diagrams to represent important workflows.
- Development of sequence diagrams to describe interactions between system components.
- Preparation of class diagrams to represent the main system entities and relationships.
- Design of the database structure.
- Design of the system architecture.
- Design of user interfaces and dashboards.

An object-oriented design approach will be considered for the application components. UML diagrams will be used where appropriate to represent the structure and behavior of the proposed system.

### 1.7.3 System Implementation Methodology

The system will be implemented using a modular development approach. Each major component will be developed and tested separately before being integrated into the complete application.

The implementation will cover the following activities:

1. Developing the user interface for students and academic personnel.
2. Developing authentication and role-based access control.
3. Designing and implementing the academic database.
4. Developing the backend services for academic information management.
5. Implementing data preprocessing and machine learning functionality.
6. Implementing academic rule checking for prerequisites and registration eligibility.
7. Developing workload analysis and scheduling functionality.
8. Implementing the personalized study planning component.
9. Integrating the AI-assisted academic advisory interface.
10. Developing dashboards and reports.
11. Integrating and testing the complete system.

The machine learning component will follow a separate data preparation and model evaluation process. This will include data cleaning, handling missing values, feature selection, model training, and model evaluation.

Candidate machine learning algorithms may include Logistic Regression, Decision Tree, Random Forest, and other suitable algorithms. The final model will be selected based on experimental results rather than assuming that one algorithm will always perform best.

Where sufficient data are available, the dataset will be divided into training and testing subsets. A chronological or cohort-based evaluation approach will be considered when appropriate to reduce the risk of using future academic information to predict earlier outcomes.

The project will also apply appropriate evaluation measures, such as accuracy, precision, recall, F1-score, and confusion matrices for classification tasks. Additional measures may be used depending on the prediction target and dataset characteristics.

The system will use different processing approaches for different tasks:

- Machine learning models will be used for student performance prediction.
- Rule-based processing will be used for prerequisite checking, registration eligibility, and degree requirements.
- Scheduling and constraint-based logic will be used for workload and assessment conflict analysis.
- Study-planning logic will be used to allocate available study time.
- The AI-assisted advisory interface will explain system results using verified academic information.

This separation will help ensure that important academic decisions are based on approved institutional rules rather than unsupported AI-generated responses.

### 1.7.4 Testing and Deployment Methodology

Testing will be conducted throughout the development process to verify that the system meets its functional and non-functional requirements.

The following testing methods will be considered:

**1. Unit Testing**

Individual functions and modules will be tested independently. Examples include authentication, academic rule checking, workload calculations, data preprocessing, and prediction functions.

**2. Integration Testing**

Integration testing will verify that different components communicate and operate correctly. For example, it will examine whether the prediction component can retrieve the required academic data from the database and whether the advisory interface can present the resulting information correctly.

**3. System Testing**

The complete application will be tested to verify that its major functionalities operate as expected. This will include student access, academic advising, performance prediction, workload analysis, study planning, dashboards, and administrative functions.

**4. User Acceptance Testing**

Selected users or representatives will be invited to evaluate whether the system meets the identified requirements and is understandable and usable. Feedback will be collected and used to improve the prototype.

**5. Machine Learning Model Evaluation**

The prediction model will be evaluated using appropriate test data that were not used during model training. Its performance will be compared with suitable baseline models. The evaluation will consider class imbalance, prediction errors, and the possibility of data leakage.

The system will initially be deployed in a controlled demonstration or testing environment. If institutional approval and infrastructure are available, it may later be deployed for evaluation within the selected academic environment.

## 1.8 Development Environment

The development environment consists of the hardware and software resources required to design, implement, test, and run the proposed system.

The following tools and technologies are proposed. Final selections may be adjusted based on technical requirements, team skills, and project advisor approval.

### 1.8.1 Software Requirements

| Component                | Proposed Technology                                                   | Purpose                                              |
| ------------------------ | --------------------------------------------------------------------- | ---------------------------------------------------- |
| Operating system         | Linux or Windows                                                      | Development and execution environment                |
| Frontend                 | HTML, CSS, JavaScript, React                                          | Development of the web interface                     |
| Backend                  | Python with Django or FastAPI                                         | Application logic and backend services               |
| Programming language     | Python                                                                | Backend and machine learning development             |
| Machine learning library | Scikit-learn                                                          | Data preprocessing, model training, and evaluation   |
| Data analysis            | Pandas and NumPy                                                      | Data manipulation and analysis                       |
| Database                 | PostgreSQL                                                            | Storage of academic and system information           |
| Data visualization       | Matplotlib or appropriate web charting library                        | Presentation of analysis results                     |
| AI integration           | An approved language-model API or controlled local model, if feasible | Natural-language explanation and academic assistance |
| Development environment  | Visual Studio Code or another suitable IDE                            | Writing and managing source code                     |
| Modeling tool            | Draw\.io or another UML modeling tool                                 | System diagrams and design                           |
| Version control          | Git and GitHub                                                        | Source-code management and collaboration             |
| Web browser              | Chrome, Firefox, or equivalent                                        | Application testing                                  |

The AI-assisted advisory component will be connected to verified academic information and system outputs. It will not be allowed to invent university regulations or independently make final academic eligibility decisions.

### 1.8.2 Hardware Requirements

The project will use available personal computer resources for development and testing.

The expected hardware requirements are:

| Hardware Component | Minimum Proposed Requirement                                  |
| ------------------ | ------------------------------------------------------------- |
| Processor          | Dual-core processor or better                                 |
| RAM                | 8 GB                                                          |
| Storage            | 20 GB of available storage for development resources          |
| Display            | Standard laptop or desktop display                            |
| Network            | Internet or local network connection, depending on deployment |
| Backup storage     | External storage or secure cloud backup where available       |

The final requirements will depend on the size of the dataset, the selected software components, and the deployment environment.

## 1.9 System Requirements

System requirements describe the functional capabilities and quality characteristics expected from the proposed application.

### 1.9.1 Functional Requirements

The proposed system is expected to provide the following functional requirements:

1. The system shall allow authorized users to log in and log out.
2. The system shall provide role-based access for students, lecturers, academic advisors, and administrators.
3. The system shall allow authorized administrators to manage relevant user accounts.
4. The system shall allow authorized users to manage student, course, and academic program information.
5. The system shall store and retrieve relevant academic records.
6. The system shall preprocess available academic data for analysis and prediction.
7. The system shall predict student performance in selected courses using the trained machine learning model.
8. The system shall identify potential academic risks based on available academic information.
9. The system shall present prediction results and relevant explanations to authorized users.
10. The system shall check course prerequisites and registration eligibility using configured academic rules.
11. The system shall display student academic progress and remaining degree requirements where the required information is available.
12. The system shall analyze course combinations and semester workload.
13. The system shall identify timetable, examination, or assignment conflicts where relevant schedule data are available.
14. The system shall assist students in preparing personalized study plans.
15. The system shall provide an AI-assisted academic advisory interface based on verified system information.
16. The system shall generate relevant academic dashboards and reports.
17. The system shall restrict access to student academic information according to user permissions.
18. The system shall allow authorized users to update relevant academic information.

### 1.9.2 Non-Functional Requirements

**1. Usability:** The system shall provide a clear and understandable interface that can be used by students and academic personnel with basic computer skills.

**2. Performance:** The system should respond within a reasonable time when users access dashboards, retrieve academic records, or request predictions under the expected prototype workload.

**3. Security:** The system shall use authentication, role-based authorization, and appropriate protection mechanisms to prevent unauthorized access to academic information.

**4. Reliability:** The system should process available academic information consistently and provide appropriate error messages when invalid or incomplete information is supplied.

**5. Maintainability:** The system shall be organized into modules so that individual components can be modified, tested, and extended without unnecessarily affecting other components.

**6. Scalability:** The system should be designed in a way that allows future extension to additional academic programs and larger datasets.

**7. Compatibility:** The web application should operate on commonly used modern web browsers and support different screen sizes.

**8. Data Privacy:** The system shall protect student academic information and restrict its use to authorized project and academic purposes.

**9. Explainability:** The system should provide understandable reasons or relevant indicators behind performance predictions and recommendations wherever technically possible.

**10. Availability:** The application should be accessible whenever the deployment environment and required network or server resources are available.

## 1.10 Feasibility Study

A feasibility study is conducted to determine whether the proposed project can be successfully completed using available technical, operational, and financial resources. The study considers the expected benefits, potential difficulties, and resources required to develop the system.

### 1.10.1 Technical Feasibility

The proposed project is technically feasible because it can be developed using commonly available software development tools, open-source libraries, and standard computer hardware.

Python provides libraries for data analysis and machine learning, including Pandas, NumPy, and Scikit-learn. Web development frameworks such as Django and FastAPI can be used to implement backend services, while React and standard web technologies can be used to develop the user interface.

PostgreSQL can be used to store academic information, and suitable visualization libraries can present performance analysis and dashboards.

The system does not require specialized hardware for its initial prototype. Model development and testing can be conducted using available computer resources, provided that the dataset and model size remain within the capabilities of the hardware.

However, the successful implementation of the prediction and advising components depends on obtaining sufficiently reliable academic data and accurate program requirements. If institutional records are unavailable, a limited prototype may use public or synthetic data for technical demonstration, but such a prototype cannot establish real-world predictive performance at Hawassa University.

Therefore, the project is considered technically feasible, subject to the availability of the required data and development resources.

### 1.10.2 Operational Feasibility

The proposed system is intended to support existing academic activities rather than replace the university's academic administration processes.

Students will use the system to review their academic information, understand possible performance risks, and obtain study-planning recommendations. Academic advisors and authorized lecturers will use relevant dashboards and reports to support academic guidance.

The system is expected to improve access to organized academic information and reduce some of the manual effort involved in reviewing student academic progress.

The application will be designed with a user-friendly interface and role-based access so that different users can access only the information relevant to their responsibilities.

Operational feasibility will also depend on user acceptance, the accuracy of academic rules entered into the system, and the willingness of relevant stakeholders to provide feedback during testing.

The system will not automatically change student registration status, assign students to departments, or make official academic decisions. Final decisions will remain under the authority of the university and its authorized personnel.

### 1.10.3 Economic Feasibility

The project is economically feasible because most of the proposed development tools and libraries are available as open-source software. The project can be developed using existing computer resources without purchasing expensive specialized hardware or software licenses.

The main expected costs are related to internet access, printing, documentation, transportation for data collection, and other project-related expenses.

The expected benefits include:

- Reduced manual effort in reviewing academic information.
- Improved access to student performance information.
- Better organization of academic advising information.
- Early identification of students who may require academic support.
- More informed semester workload and study planning.
- Potential improvement in academic monitoring and decision-making.

The project is expected to require a relatively low development budget compared with a large commercial academic information system. However, the actual cost will depend on the resources already available and the expenses incurred during development.

### 1.10.4 Schedule Feasibility

The project is planned to be completed within the available academic project period. Development activities will be divided into manageable stages, beginning with requirements gathering and ending with testing, deployment, and documentation.

The project will prioritize the core components: student performance prediction, academic advising, workload analysis, and study planning. Additional features will be implemented according to available time and data.

A development schedule will be prepared to ensure that the activities are completed within the project deadline. The proposed schedule is presented in Section 1.12.

## 1.11 Cost Estimation and Schedule Breakdown

### 1.11.1 Cost Estimation

Cost estimation identifies the financial resources required to complete the project. Since the project will use existing computer resources and mostly open-source technologies, the main expected expenses will be related to data collection, communication, documentation, and project presentation.

The following table provides a preliminary cost estimation structure. Actual amounts should be completed using the prices and expenses applicable during the project period.

| No. | Item                      | Description                                          | Estimated Cost (ETB) |
| --- | ------------------------- | ---------------------------------------------------- | -------------------: |
| 1   | Computer hardware         | Existing personal computer                           |                    0 |
| 2   | Software tools            | Open-source development tools and libraries          |                    0 |
| 3   | Internet access           | Internet access during development and research      |      To be estimated |
| 4   | Transportation            | Travel for interviews and authorized data collection |      To be estimated |
| 5   | Printing and photocopying | Printing project documents and questionnaires        |      To be estimated |
| 6   | Documentation             | Binding and final report preparation                 |      To be estimated |
| 7   | Presentation              | Project demonstration and presentation materials     |      To be estimated |
| 8   | Contingency               | Unexpected project-related expenses                  |      To be estimated |
|     | **Total**                 |                                                      | **To be calculated** |

The use of existing hardware and open-source technologies is expected to reduce the overall development cost. The final budget will be calculated after confirming the actual expenses.

### 1.11.2 Schedule Breakdown

The project will be completed through a series of activities arranged according to their dependencies and importance. The proposed schedule is presented below as a 16-week planning example. The dates and duration can be adjusted according to the official project calendar and advisor feedback.

| No. | Project Activity                                         | Duration    |
| --- | -------------------------------------------------------- | ----------- |
| 1   | Topic refinement and project planning                    | Week 1      |
| 2   | Background study and literature review                   | Weeks 1–3   |
| 3   | Requirements gathering and existing-system investigation | Weeks 2–4   |
| 4   | Data access approval and data collection                 | Weeks 3–6   |
| 5   | Data cleaning, preprocessing, and analysis               | Weeks 5–7   |
| 6   | System requirements analysis and modeling                | Weeks 5–7   |
| 7   | System architecture and database design                  | Weeks 7–8   |
| 8   | User interface and prototype development                 | Weeks 8–10  |
| 9   | Backend and database implementation                      | Weeks 8–11  |
| 10  | Machine learning model development and evaluation        | Weeks 8–12  |
| 11  | Academic advising and workload components                | Weeks 10–13 |
| 12  | Study planner and AI advisory integration                | Weeks 11–14 |
| 13  | System integration and testing                           | Weeks 13–15 |
| 14  | User evaluation and system improvement                   | Week 15     |
| 15  | Final documentation and presentation preparation         | Weeks 14–16 |

The schedule will be monitored throughout the development process. Activities may overlap where appropriate, but important dependencies such as data collection and requirements analysis must be addressed before implementing the components that depend on them.

### 1.11.3 Proposed Gantt Chart

The following table illustrates the proposed project schedule. A check mark indicates the period during which the activity is expected to be performed.

| Activity                               | W1–2 | W3–4 | W5–6 | W7–8 | W9–10 | W11–12 | W13–14 | W15–16 |
| -------------------------------------- | :--: | :--: | :--: | :--: | :---: | :----: | :----: | :----: |
| Project planning                       |   ✓  |      |      |      |       |        |        |        |
| Background study and literature review |   ✓  |   ✓  |      |      |       |        |        |        |
| Requirements gathering                 |      |   ✓  |   ✓  |      |       |        |        |        |
| Data collection                        |      |   ✓  |   ✓  |      |       |        |        |        |
| Data preprocessing                     |      |      |   ✓  |   ✓  |       |        |        |        |
| System analysis and design             |      |      |      |   ✓  |       |        |        |        |
| User interface development             |      |      |      |      |   ✓   |        |        |        |
| Backend and database development       |      |      |      |   ✓  |   ✓   |    ✓   |        |        |
| Machine learning development           |      |      |      |   ✓  |   ✓   |    ✓   |        |        |
| Academic advising and workload modules |      |      |      |      |   ✓   |    ✓   |    ✓   |        |
| AI advisory and study planner          |      |      |      |      |       |    ✓   |    ✓   |        |
| Integration and testing                |      |      |      |      |       |        |    ✓   |    ✓   |
| Documentation and presentation         |      |      |      |      |       |        |    ✓   |    ✓   |

The Gantt chart will be updated as the project progresses to reflect actual completion dates and any changes approved by the project advisor.

## 1.12 Organization of the Project Report

The final project report will be organized into five chapters.

**Chapter One: Introduction**

This chapter presents the background of the study, statement of the problem, project objectives, scope, significance, limitations, methodology, development environment, system requirements, feasibility study, cost estimation, and project schedule.

**Chapter Two: Description of the Existing System**

This chapter examines the existing academic information management and advising processes within the selected academic context. It describes the current system, its strengths and weaknesses, and the proposed system's approach to addressing the identified problems.

**Chapter Three: System Features and Analysis**

This chapter presents the functional and non-functional requirements of the proposed system. It also describes the system actors, use cases, activity diagrams, sequence diagrams, class diagrams, and user interface prototypes.

**Chapter Four: System Design and Implementation**

This chapter presents the system architecture, database design, component design, implementation technologies, machine learning model development, and integration of the different system components.

**Chapter Five: Conclusion and Recommendation**

This chapter summarizes the completed project, discusses the achieved objectives and limitations, and provides recommendations for future improvements and possible system extensions.
