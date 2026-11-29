# CHAPTER TWO
# DESCRIPTION OF THE EXISTING SYSTEM

## 2.1 Introduction

Academic advising and performance monitoring help university students understand their progress, address academic difficulties, and make informed decisions. These services may be provided through direct consultation with academic advisors or through digital systems that analyze student information.

This chapter examines two approaches identified by the project team: face-to-face academic advising and a web-based student performance prediction application. It describes their functions, users, reporting practices, strengths, and weaknesses. It also reviews related research and presents the proposed **AI-Powered Academic Intelligence & Student Performance Prediction System**.

## 2.2 Functions of the Existing System

### 2.2.1 Face-to-Face Academic Advising

Face-to-face advising involves direct communication between students and academic advisors. Students can discuss their academic progress, failed courses, learning difficulties, and study-related concerns. Advisors use available academic information and their professional judgment to guide students in making academic decisions and planning their studies.

This approach provides personal interaction and allows students to explain circumstances that may not appear in academic records. However, the exact advising procedures, meeting frequency, and record-keeping practices at Hawassa University must be confirmed through interviews, observation, or institutional documents.

### 2.2.2 Web-Based Student Performance Prediction Application

The project team's original chapter identifies a web-based application that uses machine-learning techniques to analyze student information and predict academic performance. The functions reported in that chapter include:

- Entering student information such as attendance, study hours, examination scores, assignment marks, and classroom participation.
- Analyzing academic information to identify performance patterns.
- Predicting expected student performance and identifying students who may need support.
- Presenting performance information through reports, dashboards, or visualizations.
- Providing separate access for students and teachers, with teachers managing marks and reviewing predictions and students viewing available academic information.

These functions are based on the description recorded in the original project chapter. The application’s official name, website, developer, access date, and technical documentation were not provided. These details and the listed functions should be verified before submission. The project should not claim that the application is officially deployed at Hawassa University without evidence.

## 2.3 Players of the Existing System

The main participants and their responsibilities are summarized below.

| Actor | Responsibilities |
|---|---|
| Student | Discusses academic concerns with an advisor, seeks guidance, and reviews available academic information and prediction results. |
| Academic advisor | Provides academic guidance, discusses difficulties, and helps students consider academic options and study plans. |
| Instructor/lecturer | Teaches and assesses students and provides authorized information such as marks and attendance. |
| System administrator | Manages application users, access, student information, and technical operations according to assigned permissions. |

These roles are different: instructors focus on teaching and assessment, advisors support academic planning, and administrators manage the system. The exact permissions in the identified application should be checked against its documentation or by examining the application.

## 2.4 Report Generation in the Existing System

The web-based prediction application is described as presenting examination and assignment marks, attendance information, student performance summaries, prediction results, and visual dashboards. These reports can help students and authorized staff review performance and identify students who may require attention. The actual report formats, export options, and access permissions must be verified.

During face-to-face advising, students and advisors may review course results, failed or repeated courses, and other relevant academic information. Unlike an automated application, a consultation does not necessarily produce a standardized electronic report. Whether Hawassa University formally records advising discussions and follow-up actions requires institutional confirmation.

## 2.5 Weaknesses of the Existing System

The identified approaches provide useful support, but the information available to the project team does not establish that they provide an integrated set of academic intelligence functions. Potential limitations include:

- **Dependence on consultation:** Students may need to contact an advisor to raise a concern, and consultation depends on advisor availability.
- **Limited integration:** Grades, course history, prerequisites, credit limits, assessment schedules, and degree requirements may need to be considered together when making academic decisions. The identified approaches have not been shown to combine all these information sources.
- **Prediction without intervention:** A prediction can indicate possible academic risk, but does not automatically provide a practical study plan or ensure follow-up support.
- **Limited explanation:** The available application description does not explain how individual predictions are interpreted or which factors influence them.
- **Unverified planning and workload functions:** The description does not establish that the application creates personalized study plans, analyzes course combinations, or detects assessment, timetable, and examination conflicts.
- **Unverified academic-rule checking:** It is not established whether the application checks prerequisites, registration eligibility, credit limits, or remaining degree requirements against official university rules.

These are areas for investigation and possible improvement, not proof that Hawassa University has no other services or systems addressing them. The project team should validate institution-specific findings with students, advisors, and relevant documents.

## 2.6 Strengths of the Existing System

The existing approaches have strengths that the proposed system should retain:

- Face-to-face advising provides personal interaction and professional judgment.
- Students can explain personal or academic circumstances that may not be represented in structured records.
- Academic records, marks, and attendance provide information for reviewing student progress.
- The web-based application is described as using machine learning to analyze multiple student-related variables and estimate performance.
- Dashboards and visual summaries, where available, can make performance information easier to review.
- Browser-based access can allow authorized users to view information without being physically present at the same location.
- Performance predictions may help identify students who could benefit from timely support, provided that the model is properly validated.

The proposed system will complement human advising rather than replace it. Automated predictions and recommendations should support the judgment of students and authorized academic staff.

## 2.7 Review of Related Literature and Existing Research

This section reviews selected research related to student performance prediction and digital academic advising. The studies show that these areas have been investigated in Ethiopia and elsewhere in Africa, but their findings must be interpreted in relation to their datasets, target populations, and methods.

### 2.7.1 Student Academic Performance Prediction

Nemomsa, Sharma, and Mulugeta (2020) investigated student performance analytics using educational data-mining techniques. They compared algorithms including J48, Random Forest, Naïve Bayes, BayesNet, JRip, and PART. The study reported overall accuracy above 80%, but performance was weaker for the failing-student class. This highlights why a model should be evaluated not only by overall accuracy but also by how well it identifies students who may need support.

Tsedalu (2020) studied the prediction of student performance in English and Mathematics. The study compared J48, Naïve Bayes, and Random Forest, reporting accuracies of 72.2%, 72.4%, and 69.23%, respectively. The results illustrate that model performance depends on the dataset and prediction task. Its selected-subject context differs from a university system supporting course and semester decisions.

Getachew (2020) developed an academic performance prediction model for teacher-training college students at Hawassa University. The repository abstract reports a dataset of 1,023 students from the 2018/2019 academic year and considers variables such as previous schooling, department, library use, study hours, and family support. The study provides a local research context, although its population is not necessarily representative of undergraduate Computer Science students.

Mohammed, Ayde, and Bedaso (2023) investigated undergraduate achievement prediction using Ethiopian higher-education student-management data. They compared several machine-learning algorithms, including Random Forest, K-nearest neighbors, logistic regression, support vector machines, and Naïve Bayes. The repository reports very high accuracy for some models. These results should be interpreted cautiously until the full study's validation method, feature timing, and possible data leakage are examined.

Diekuua et al. (2025) studied next-term performance prediction in degree programmes using a Ghanaian case study. Their work emphasizes longitudinal academic records and the importance of previous academic performance in predicting future results. It is relevant to the proposed use of historical records, but its findings would need validation using data from the target programme at Hawassa University.

Overall, these studies support the use of educational data for performance prediction. They also show that model selection, data quality, prediction timing, and evaluation methods matter. The proposed project should use only information available at the time a prediction is made and report class-specific precision, recall, and F1-score in addition to overall accuracy.

### 2.7.2 Academic Advising and Conversational Systems

Tsegab (2017) developed the Higher Education Students Advising System (HESAS), a dialogue-based advising system for Ethiopian public universities. The system was designed to support student interaction with academic advising services through components such as natural-language processing, dialogue management, and an advising service. The study provides a local example of conversational support for academic advising.

Alloug, Daoudi, and Oumaira (2026) reviewed 27 studies on AI-based academic advising published between 2018 and 2025. Their review discusses academic pathway recommendations, early-warning systems, and the growing use of generative AI. It also identifies concerns about transparency, evaluation, and whether recommendations can be interpreted within institutional contexts.

These studies suggest that digital advising can improve access to academic information, but recommendations must be based on accurate institutional rules. In the proposed system, the conversational assistant will explain verified information and system results. Prerequisites, registration eligibility, credit limits, and degree requirements will be checked using structured academic rules rather than generated freely by an AI assistant.

### 2.7.3 Early Warning, Workload, and Study Planning

Early-warning systems aim to identify students who may experience academic difficulty while there is still time to provide support. A model that predicts final results only after all marks are available does not necessarily provide early warning. Therefore, the proposed system will define a prediction point during the semester and use only data available at that time. A risk result will be treated as an indication for review, not a guaranteed outcome or a label of failure.

Workload analysis and personalized study planning are also relevant to academic support. Such functions can consider credit load, course demands, assessment dates, timetable information, areas of difficulty, and students' available study time. The studies reviewed above provide more direct evidence for performance prediction and digital advising than for an integrated workload and study-planning system in the Hawassa University context. Accordingly, these functions are proposed features that must be designed and evaluated rather than established research outcomes.

### 2.7.4 Comparative Summary and Identified Gap

| Study | Focus and approach | Relevance to this project |
|---|---|---|
| Nemomsa et al. (2020) | Ethiopian student performance analytics using several data-mining algorithms. | Supports performance prediction and class-specific evaluation. |
| Tsedalu (2020) | English and Mathematics prediction using J48, Naïve Bayes, and Random Forest. | Shows that results vary by dataset and task. |
| Getachew (2020) | Performance prediction for teacher-training college students at Hawassa University. | Provides a local research reference, though the population differs. |
| Tsegab (2017) | HESAS dialogue-based academic advising system. | Provides a local precedent for conversational advising. |
| Mohammed et al. (2023) | Undergraduate achievement prediction using Ethiopian student records. | Demonstrates related work using higher-education data. |
| Diekuua et al. (2025) | Next-term performance prediction in a Ghanaian degree programme. | Supports the use of longitudinal academic records. |
| Alloug et al. (2026) | Review of AI-based academic advising research. | Highlights pathway recommendations, early warning, transparency, and evaluation. |

The reviewed studies address important parts of the proposed system, particularly performance prediction and digital advising. However, they differ in their populations, datasets, and functions. The project therefore focuses on developing an integrated prototype for a defined undergraduate programme at Hawassa University. Its intended contribution is to bring together:

1. Student performance prediction and early identification of possible academic risk.
2. Academic advising supported by verified student records and university rules.
3. Course registration and degree-progress checks based on approved requirements.
4. Semester workload analysis and detection of schedule or assessment conflicts where data are available.
5. Personalized study planning based on academic priorities and available time.

This is an integration and context-specific system-development objective; it is not a claim that no related research or applications exist.

## 2.8 Description of the Proposed System

The **AI-Powered Academic Intelligence & Student Performance Prediction System** is a web-based decision-support system intended to help students monitor their academic progress, identify potential difficulties, plan their studies, and make informed academic decisions. It will also provide authorized instructors and academic advisors with relevant information to support students.

The initial implementation will focus on a selected undergraduate programme at Hawassa University, depending on access to academic records, curriculum information, and institutional approval.

### 2.8.1 Student Performance Prediction

The system will use available historical and current academic information to estimate student or course performance risk. Candidate variables include previous GPA, previous course results, current assessment marks, attendance, and course history, depending on data availability. Predictions will be presented as estimates, with explanations where feasible, rather than guaranteed outcomes.

### 2.8.2 AI Academic Advising

Students will be able to seek guidance about academic progress, course requirements, and available academic options through a conversational interface. The advising component will use verified academic information. Official rules such as prerequisites, registration eligibility, credit limits, and degree requirements will be checked by a rule-based component. Recommendations will remain advisory, and important decisions will remain subject to students and authorized university advisors.

### 2.8.3 Semester Workload Intelligence

The system will analyze registered or selected courses using available information such as credit hours, course combinations, assessment dates, examinations, and timetables. It may identify overlapping examinations or several major assessment deadlines occurring within a short period. The accuracy of this function will depend on complete and reliable schedule data.

### 2.8.4 Personalized Study Planning

The system will help students organize study activities around upcoming assessments, course demands, areas requiring attention, and their declared available time. Students will be able to review and adjust suggested plans. Self-reported study time and task completion will be treated as planning information because they may not be fully accurate.

### 2.8.5 Academic Progress Monitoring

The system will present completed courses, current performance, failed or repeated courses, and remaining degree requirements where reliable curriculum information is available. It may identify possible academic delays based on recorded progress and programme rules. Such indications will not replace official university decisions.

### 2.8.6 Limited Department and Degree Recommendation

If reliable programme information and relevant student data are available, the system may provide limited guidance when students choose among eligible departments or degree programmes. Recommendations may consider academic strengths, subject performance, interests, and published programme requirements. The feature will present options with explanations and will not make placement decisions. If suitable cross-department data are unavailable, it will use transparent criteria rather than claiming to predict future success.

### 2.8.7 Users and System Approach

The main users will be students, instructors/lecturers, academic advisors, authorized academic managers, and system administrators. Students will review their progress and plans; instructors will manage authorized course information; advisors will review student progress and provide guidance; academic managers will view permitted aggregate reports; and administrators will manage accounts and technical operations.

The system will use different techniques for different tasks: machine learning for performance prediction, rule-based checks for academic regulations, scheduling logic for timetable and assessment conflicts, workload calculations for course demands, and a conversational AI layer to explain verified information. The initial project will not attempt university-wide deployment, automated lecturer ranking, or prediction of a student's entire academic future. Access to student information will be role-based and limited to data the project is authorized to process.

## References

Alloug, I., Daoudi, M., & Oumaira, I. (2026). AI-based academic advising across the student lifecycle: A systematic literature review. *Information, 17*(4), Article 335. https://doi.org/10.3390/info17040335

Diekuua, J.-B., Mekalaa, M. S., Abonie, U. S., Isaacs, J., & Elyan, E. (2025). Predicting student next-term performance in degree programs using AI-based approach: A case study from Ghana. *Cogent Education, 12*(1), Article 2481000. https://doi.org/10.1080/2331186X.2025.2481000

Getachew, F. (2020). *Academic performance prediction model for teacher's training colleges using machine learning approach* [Master's thesis, Hawassa University]. Hawassa University Institutional Repository. https://etd.hu.edu.et/items/b4feabc9-5981-47b2-96b6-81096fd0a315

Mohammed, J., Ayde, A., & Bedaso, M. (2023). *Predicting undergraduate students' achievement in Ethiopian higher learning institutions by employing a machine learning approach*. Jimma University Repository. https://repository.ju.edu.et/handle/123456789/8136

Nemomsa, G., Sharma, D. P., & Mulugeta, A. (2020). *Predictive modeling for student performance analytics through data mining techniques*. Arba Minch University Institutional Repository. http://hdl.handle.net/123456789/1564

Tsegab, D. (2017). *Dialogue system for advising Ethiopian public universities students* [Master's thesis, Addis Ababa University]. Addis Ababa University Institutional Repository. https://etd.aau.edu.et/items/6147c7db-dcd2-4ad2-b80c-93b31c50d8ee

Tsedalu, T. (2020). *Mining educational data to predict students' academic performance: In the case of selected subjects* [Thesis, Bahir Dar University]. Bahir Dar University Institutional Repository. http://hdl.handle.net/123456789/10893
