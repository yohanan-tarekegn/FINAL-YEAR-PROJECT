# CHAPTER TWO

# DESCRIPTION OF THE EXISTING SYSTEM

## 2.1 Introduction

Academic advising and performance monitoring help students understand their progress, respond to difficulties, and make informed decisions. Advisors and instructors also rely on academic records and institutional rules when supporting students.

This chapter examines two elements of the existing academic-support context: academic information and record handling, and guidance provided through interaction with university personnel. It does not assume the use or absence of a particular digital platform. Specific systems, procedures, and reporting practices will be described only when confirmed through authorized institutional investigation.

The chapter outlines the existing context, its participants, reporting, strengths, and possible limitations; reviews related research; and presents the proposed **AI-Powered Academic Intelligence & Student Performance Prediction System**.

## 2.2 Functions of the Existing System

The existing academic-support context includes academic record handling and direct academic advising. The exact tools and procedures used by the university must be verified through interviews, observation, and approved documents.

### 2.2.1 Academic Information and Record Handling

Universities maintain student details, programme and curriculum information, course registrations, assessment results, semester grades, and academic-standing records. These support student-record maintenance, course administration, registration and result processing, progress review, and administrative reporting. The responsible offices, systems, and degree of automation at Hawassa University will be confirmed during requirements investigation.

### 2.2.2 Face-to-Face Academic Advising

Students may consult academic advisors to discuss progress, course choices, programme requirements, failed or repeated courses, study difficulties, and possible actions. Advisors apply professional judgment and relevant university rules. The frequency of consultations, records maintained, and follow-up procedures will be established through stakeholder consultation.

## 2.3 Players of the Existing System

The main participants in the academic-support activities are summarized below. Their actual responsibilities and permissions will be verified against university procedures.

| Actor | Relevant responsibilities |
|---|---|
| Student | Reviews available academic information, raises concerns, consults advisors, and makes decisions under university rules. |
| Academic Advisor | Reviews progress, explains requirements, and supports students in considering academic options. |
| Instructor/Lecturer | Delivers courses and conducts or records assessment according to institutional procedures. |
| Department Head / Authorized Department Personnel | Oversees assigned departmental academic activities and reviews relevant information. |
| Registrar / Academic Records Personnel | Maintains or administers official student, registration, and result records. |

These roles describe participants relevant to the project; they do not imply that all actors use one information system.

## 2.4 Report Generating in the Existing System

Academic information used for monitoring and administration may include student profiles, registrations, course completion, assessment results, semester grades, CGPA, failed or repeated courses, academic standing, and outstanding programme requirements. Such information may be available through official records, reports prepared by responsible offices, or advising consultations.

The project will verify report formats, generation procedures, update frequency, filters, and access permissions using authorized sample reports and interviews. It does not assume that all reports are automated or accessible to every user. The proposed system will provide role-appropriate dashboards and reports using verified data and will distinguish official records from predictions and recommendations.

## 2.5 Weakness of the Existing System

The preliminary questionnaire provides limited evidence about student needs. Fourteen usable responses were received: 13 from Computer Science and one from Information Technology; one incomplete submission was excluded. Eleven respondents reported academic-management difficulties at least sometimes, and 13 reported sometimes or frequently struggling when assignments or examination preparation overlapped. The most selected challenges were understanding certain courses (6 selections) and managing study time (4). Of 13 respondents who answered the advising-access question, five had never used the service and two described access as difficult.

Early warnings and progress monitoring were each selected by ten respondents as expected features. Performance prediction, workload analysis, and personalized study planning each received nine selections. The sample is small, concentrated in CS and fourth-year students, and includes no IS responses. It cannot establish the prevalence of problems across the university or confirm deficiencies in official services.

The following are therefore investigation areas rather than confirmed institutional weaknesses:

- **Information fragmentation:** Relevant records may require users to consult more than one source or office.
- **Access to timely guidance:** Students may need additional ways to obtain guidance between consultations.
- **Early identification:** Final grades may not reveal emerging difficulties during a semester.
- **Combined workload:** Credit totals alone may not show overlapping assessments, repeated courses, or timetable conflicts.
- **Rule checking:** Manual verification of prerequisites and programme requirements may require additional effort.
- **Advising continuity:** The consistency of consultation records and follow-up practices needs verification.
- **Integrated decision support:** The project will examine whether academic records, workload information, prediction, and advising are connected or accessed separately.

These points will be investigated through further consultation, observation, and authorized document analysis. The project does not assume that Hawassa University lacks existing digital services.

## 2.6 Strength of the Existing System

The proposed system should preserve and complement the strengths of current academic processes:

- Official academic records provide the authoritative basis for reviewing registrations, results, and progress.
- Approved curricula, prerequisites, and academic regulations provide formal decision rules.
- Advisors and instructors contribute professional judgment and contextual understanding.
- Direct consultation allows students to explain concerns and ask follow-up questions.
- Institutional responsibilities and approval procedures maintain accountability.

System predictions and recommendations will remain advisory. Official academic and placement decisions will stay with authorized university personnel.

## 2.7 Description of the Proposed System

This section describes the proposed system in light of the existing practices and the related research discussed below. The literature is treated as evidence informing design choices, not as proof that a particular feature will work with Hawassa University data. Research on student performance prediction, academic advising, early-warning approaches, workload support, and study planning provides precedents for individual components. The project contribution is the integration of feasible, explainable academic support functions within the confirmed institutional scope. Reported results from other institutions will not be presented as expected performance for this system.

### 2.7.1 Related Research Foundations

The following subsections synthesize the studies and comparative findings reviewed for this project. They are included within the description of the proposed system, rather than as an additional major chapter section, to retain the seven-section structure required by the departmental documentation guideline.

This section reviews research relevant to the major areas of the
proposed system. It considers student performance prediction, academic
risk identification, academic advising dialogue systems, and
AI-supported advising. The reviewed studies provide a basis for
selecting appropriate methods and identifying areas that the proposed
system may address.

### 2.7.1.1 Student Academic Performance Prediction

Student performance prediction uses educational data to estimate outcomes such as grades, pass/fail status, performance categories, or future achievement. The target and prediction time are important: an early-warning model must use only information available before the outcome is known.

Nemomsa, Sharma, and Mulugeta (2020) compared decision-tree, Bayesian, and rule-based classifiers for student performance analytics in Ethiopia. Although overall accuracy exceeded 80%, the failing-student class was more difficult to identify, demonstrating why class-specific metrics matter. Tsedalu (2020), studying English and Mathematics, compared J48, Naïve Bayes, and Random Forest and reported different accuracies across algorithms, illustrating that results depend on the dataset and task.

Getachew (2020) developed a performance-prediction model using records from a teacher-training college at Hawassa University. Its local context is relevant, but its student population differs from the Faculty of Informatics. Mohammed, Ayde, and Bedaso (2023) examined undergraduate achievement prediction using Ethiopian student-management data and several classifiers. Reported high accuracy should be interpreted in light of target definition, feature timing, data partitioning, and possible leakage.

Other reviewed studies address next-term performance in Ghana (Diekuu et al., 2025), student attrition in Kenya (Nyawira et al., 2025) and Uganda (Mukooyo & Kasse, 2024), and mathematics performance in Tanzania (Mushi & Ngondya, 2021). These studies use different populations and targets; attrition prediction, course outcomes, and semester performance are not interchangeable.

The literature supports investigating educational data mining but does not establish that a model will transfer directly to Hawassa University. The proposed system must define separate course-level and semester-level targets, use only data available at the prediction time, compare appropriate baselines, and report class-wise precision, recall, and F1-score.

### 2.7.1.2 Academic Advising and Conversational Support Systems

Academic advising covers academic regulations, registration, course choices, academic warnings, and progress toward graduation. Digital tools can improve access to information, but they must use accurate institutional rules and preserve human support.

Tsegab (2017) developed the Higher Education Students Advising System (HESAS), a dialogue-based advising system for Ethiopian public universities. Its components included a user interface, language-processing functions, a dialogue manager, response generation, and an advising service. The study provides a local precedent for conversational advising, but a dialogue interface alone does not validate predictions, calculate workload, or check prerequisites.

Alloug, Daoudi, and Oumaira (2026) reviewed 27 studies of AI-based academic advising published between 2018 and 2025. They identify pathway recommendations, predictive early-warning systems, and growing interest in generative AI, while noting concerns about transparency, evaluation, and institutional interpretability.

These studies support an advising interface that explains validated information. Formal eligibility, prerequisite, and registration checks should be performed by rule-based components using approved academic data; a conversational assistant should explain results rather than invent requirements.

### 2.7.1.3 Academic Risk Identification and Early Warning

Early-warning systems aim to identify possible academic difficulties while there is still time for support. Their usefulness depends on prediction timing, available input variables, identification of the at-risk class, and appropriate follow-up. A model that classifies final results after all marks are known is not necessarily an early-warning model. The proposed system must define a prediction point and use only information available by that time. A risk indicator should prompt review, not label a student as certain to fail.

### 2.7.1.4 Personalized Study Planning and Workload Support

Study planning should consider course priorities, assessment dates, areas requiring attention, and the student's available study time. Workload analysis may consider credit load, assessment concentration, and timetable or examination conflicts. The proposed system will initially use transparent calculations and conflict checks rather than a complex optimizer. Student-reported availability and task completion will be treated as planning inputs, not objective measures of learning.

Matimba and Ngoma (2026) describe a constraint-based timetable and conflict-detection system in Zambia. It provides a technical precedent for checking schedule constraints, but focuses on institutional timetable rescheduling rather than individual student workload or performance prediction. The proposed system will therefore analyze only schedule information that can be verified.

### 2.7.1.5 Summary and Comparative Analysis of Related Studies

| Study | Context and focus | Relevance and limitation |
|---|---|---|
| Nemomsa et al. (2020) | Ethiopian student-performance analytics | Shows value of multiple classifiers and class-wise evaluation. |
| Tsedalu (2020) | English and Mathematics prediction | Demonstrates dataset-dependent model performance. |
| Getachew (2020) | Teacher-training college, Hawassa University | Local prediction research; population differs from Informatics students. |
| Mohammed et al. (2023) | Ethiopian undergraduate achievement | Relevant prediction study; high results require methodological scrutiny. |
| Tsegab (2017) | Ethiopian university advising dialogue system | Local precedent for conversational academic advising. |
| Diekuu et al. (2025) | Next-term prediction in Ghana | Supports use of longitudinal academic records. |
| Nyawira et al. (2025); Mukooyo and Kasse (2024) | Attrition prediction in Kenya and Uganda | Relevant to early warning, but attrition differs from course or semester outcomes. |
| Mushi and Ngondya (2021) | Mathematics performance in Tanzania | Demonstrates subject-specific educational data mining. |
| Alloug et al. (2026) | Review of AI-based academic advising | Identifies pathway recommendation, early warning, and transparency concerns. |
| Matimba and Ngoma (2026) | Timetable conflict detection in Zambia | Provides a constraint-checking precedent, not a student workload model. |

The studies cover different populations, datasets, prediction targets, and system functions. Their findings cannot be assumed to transfer directly to Hawassa University. Collectively, they support the feasibility of individual components while leaving a need to integrate them and validate them in the intended institutional setting.

### 2.7.1.6 Identified Research and System Development Gap

The reviewed studies establish precedents for performance prediction, early warning, and digital advising, but do not establish that an integrated system with the proposed scope has been validated for the target context. The project focuses on combining:

1. Separate course-level and semester-level performance prediction with defined targets and prediction times.
2. Explainable advising based on academic records and approved rules.
3. Rule-based checks for prerequisites, registration eligibility, credit limits, and programme requirements.
4. Workload summaries and transparent checks for assessment or timetable conflicts.
5. Student-editable study planning.
6. Academic progress monitoring for students and authorized advisors.
7. University-wide Stage One field-selection guidance and Stage Two Engineering-programme guidance only for students who selected Pre-Engineering.

The intended contribution is an integrated decision-support design for the Faculty of Informatics (CS, IT, and IS), alongside the separate university-wide selection guidance process. Its predictive performance and practical usefulness require evaluation using authorized data and feedback from relevant users. It will not guarantee improved grades or replace academic advisors.

### 2.7.2 Proposed System Overview

The **AI-Powered Academic Intelligence & Student Performance Prediction System** is a web-based platform intended to help students monitor progress, identify possible difficulties, plan studies, and make informed academic decisions. Authorized instructors and advisors will receive relevant information to support students.

The selection component has two distinct stages: Stage One supports all eligible participants in the university-wide field-selection process; Stage Two supports only students who selected Pre-Engineering and must choose a specific Engineering programme. Separately, academic services cover CS, IT, and IS, with advanced prediction and workload features initially focused on CS and foundational services for IT and IS. Fields, programme options, timing, and eligibility criteria must be configured from verified university policy.

### 2.7.2.1 Student Performance Prediction

Using authorized historical and current academic information, the system will support two separate tasks where data are adequate: course-level risk or outcome estimation for an individual registered CS course, and semester-level performance estimation such as semester GPA or an approved performance category. Each task requires its own target, inputs, prediction time, and evaluation. Candidate inputs may include prior results, GPA, and current assessment information, but only data available at the prediction point may be used. Outputs are estimates for review, not guaranteed outcomes or official grades.

### 2.7.2.2 Rule-Based Academic Advising and AI-Assisted Explanations

The advising component will explain academic information and verified university rules through an accessible interface. Prerequisites, registration eligibility, credit limits, and degree requirements will be checked using structured rules. Explanations and recommendations remain advisory, with students and authorized advisors retaining responsibility for important decisions.

### 2.7.2.3 Semester Workload Intelligence

Workload analysis will summarize registered courses, credit hours, assessment dates, examinations, and timetable information where available. It will identify verifiable conflicts, such as overlapping examinations or concentrated assessment deadlines. Results depend on the completeness of course and schedule data.

### 2.7.2.4 Personalized Study Planning

The system will help CS students organize study activities around academic priorities, upcoming assessments, identified difficulties, and declared available time. Students can review and edit suggested plans. Self-reported time and task completion will be treated as planning information.

### 2.7.2.5 Academic Progress Monitoring

Students and authorized advisors will be able to review completed courses, current performance, failed or repeated courses, and remaining programme requirements where reliable curriculum data exist. Any indication of possible academic delay will be advisory, not an official graduation decision.

### 2.7.2.6 Staged University-Wide Field and Pre-Engineering Programme Selection Guidance

- **Stage One:** All eligible students in the university-wide field-selection process can review fields available to their cohort and receive guidance based on preferences, interests, strengths, and verified eligibility criteria.
- **Stage Two:** Only students who selected Pre-Engineering and must choose a specific Engineering programme can review the officially available Engineering options and applicable verified criteria.

Both stages use transparent rules and current policy information. Recommendations are advisory, must identify the policy version used, and cannot guarantee admission or replace official placement decisions.

### 2.7.2.7 Users and Their Responsibilities

Students view permitted academic information and use available guidance; lecturers manage authorized course and assessment information; advisors review assigned students and provide human guidance; department heads review permitted aggregate reports; system administrators manage accounts, roles, and technical configuration; and authorized placement personnel maintain placement cycles, policies, evaluations, and official decisions. Access to student records will follow institutional permissions.

### 2.7.2.8 Proposed System Approach and Boundaries

The system combines complementary methods: machine learning for validated performance prediction; deterministic rules for academic eligibility and prerequisites; transparent calculations and constraint checks for workload; editable schedules for study planning; and an explanation interface for presenting validated information. These functions remain separate so that predictions do not replace official rules. The platform supports CS, IT, and IS with different feature depth, while the two-stage selection guidance serves the wider eligible student population. Direct integration with every university system, automated lecturer ranking, and guaranteed prediction of a student's entire academic future are outside the defined scope.

The proposed platform is intended to complement existing academic processes, support informed decisions, and preserve human oversight.

## References

Alloug, I., Daoudi, M., & Oumaira, I. (2026). AI-based academic advising
across the student lifecycle: A systematic literature review.
*Information, 17*(4), Article 335. https://doi.org/10.3390/info17040335

Diekuu, J.-B., Mekalaa, M. S., Abonie, U. S., Isaacs, J., & Elyan, E.
(2025). Predicting student next-term performance in degree programs
using AI-based approach: A case study from Ghana. *Cogent Education,
12*(1), Article 2481000. https://doi.org/10.1080/2331186X.2025.2481000

Getachew, F. (2020). *Academic performance prediction model for
teacher's training colleges using machine learning approach* \[Master's
thesis, Hawassa University\]. Hawassa University Institutional
Repository.
https://etd.hu.edu.et/items/b4feabc9-5981-47b2-96b6-81096fd0a315

Mohammed, J., Ayde, A., & Bedaso, M. (2023). *Predicting undergraduate
students' achievement in Ethiopian higher learning institutions by
employing a machine learning approach*. Jimma University Repository.
https://repository.ju.edu.et/handle/123456789/8136

Nemomsa, G., Sharma, D. P., & Mulugeta, A. (2020). *Predictive modeling
for student performance analytics through data mining techniques*. Arba
Minch University Institutional Repository.
http://hdl.handle.net/123456789/1564

Tsegab, D. (2017). *Dialogue system for advising Ethiopian public
universities students* \[Master's thesis, Addis Ababa University\].
Addis Ababa University Institutional Repository.
https://etd.aau.edu.et/items/6147c7db-dcd2-4ad2-b80c-93b31c50d8ee

Tsedalu, T. (2020). *Mining educational data to predict students'
academic performance: In the case of selected subjects* \[Thesis, Bahir
Dar University\]. Bahir Dar University Institutional Repository.
http://hdl.handle.net/123456789/10893


Alloug, I., Daoudi, M., & Oumaira, I. (2026). AI-based academic
advising across the student lifecycle: A systematic literature review.
*Information, 17*(4), Article 335.
https://doi.org/10.3390/info17040335

Diekuu, J.-B., Mekala, M. S., Abonie, U. S., Isaacs, J., & Elyan, E.
(2025). Predicting student next-term performance in degree programs
using AI-based approach: A case study from Ghana. *Cogent Education,
12*(1), Article 2481000.
https://doi.org/10.1080/2331186X.2025.2481000


Mukooyo, H., & Kasse, J. P. (2024). Towards sustainable education: A
machine learning model for early student dropout prediction in higher
education institutions. *Uganda Higher Education Review, 11*(2), 57–68.
https://doi.org/10.58653/nche.v11i2.5

Mushi, P. K., & Ngondya, D. (2021). Prediction of mathematics
performance using educational data mining techniques. *International
Journal of Advanced Computer Research, 11*(56), 83–102.
https://doi.org/10.19101/IJACR.2021.1152024

Matimba, H., & Ngoma, K. (2026). A constraint-based academic timetable
and conflict detection system for dynamic class rescheduling in a
higher education context. *International Journal of Research and
Innovation in Applied Science, 11*(6), 1465–1474.
https://doi.org/10.51584/IJRIAS.2026.11060113

Nyawira, L., Musau, O., Adem, A., & Jobunga, E. (2025). Predicting
student attrition in Kenyan universities: A comparative analysis of
machine learning algorithms. *Journal of the Kenya National Commission
for UNESCO, 5*(2).
https://doi.org/10.62049/jkncu.v5i2.313
