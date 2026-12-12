# CHAPTER TWO

# DESCRIPTION OF THE EXISTING SYSTEM

## 2.1 Introduction

Academic advising and student performance monitoring are important
activities in higher education. They help students understand their
academic progress, identify difficulties, make informed academic
decisions, and plan their studies. Universities may support these
activities through direct interaction between students and academic
advisors, student information systems, learning management systems,
performance-analysis applications, and other academic support tools.

The existing academic support approaches considered in this project are:
(1) face-to-face academic advising and (2) a web-based student
performance prediction application identified by the project team. These
approaches provide different forms of support. Face-to-face advising
allows students to discuss their circumstances with an advisor, while a
performance prediction application can analyze selected student
information and present performance-related results.

However, prediction and advising are not identical functions. A
prediction may indicate that a student is at risk, but it does not
necessarily explain the academic rules that apply to the student,
determine whether a course registration is permitted, identify workload
conflicts, or produce a feasible study plan. Similarly, direct advising
provides human judgment and personal interaction, but its effectiveness
may depend on the availability of advisors, the information available
during a meeting, and whether progress is followed up.

This chapter describes the functions, participants, reporting practices,
strengths, and weaknesses of the existing approaches. It then reviews
relevant research on student performance prediction, academic advising,
and related educational technologies before describing the proposed
**AI-Powered Academic Intelligence & Student Performance Prediction
System**.

## 2.2 Functions of the Existing System

The project team identified two existing approaches to academic support:
face-to-face academic advising and a web-based student performance
prediction application. Their functions are described separately because
they do not necessarily provide the same services or operate as one
integrated platform.

### 2.2.1 Face-to-Face Academic Advising

Face-to-face academic advising involves direct communication between a
student and an academic advisor. The student discusses academic matters
with the advisor, who uses available academic information and
professional judgment to provide guidance. Based on the project team's
current understanding of this approach, its main functions include:

-   **Academic guidance:** Advisors guide students regarding their
    academic progress, study-related concerns, and academic
    responsibilities.
-   **Discussion of academic difficulties:** Students can discuss low
    academic performance, failed courses, learning challenges, and other
    issues affecting their studies.
-   **Academic decision support:** Advisors help students consider
    academic decisions, subject to the university's academic regulations
    and the student's circumstances.
-   **Study planning:** Advisors may help students identify areas
    requiring attention and plan academic activities.
-   **Follow-up through consultation:** Students and advisors can
    discuss progress during subsequent advising interactions where such
    follow-up is arranged.

The exact procedures, frequency of meetings, records maintained, and
responsibilities of advisors at Hawassa University must be confirmed
through interviews, observation, and relevant institutional documents.
The functions above describe the advising approach as understood by the
project team; they should not be interpreted as a verified list of all
official university procedures.

### 2.2.2 Web-Based Student Performance Prediction Application

The project team also identified a web-based student performance
prediction application that is described on its website as using
machine-learning techniques to analyze student-related information and
predict academic performance. According to the information reported in
the project team's draft and the website description they examined, its
stated functions include:

-   **Student data input:** Teachers or administrators can enter
    student-related information. The draft identifies attendance, study
    hours, previous examination scores, assignment marks, and classroom
    participation among the data items.
-   **Academic performance analysis:** The application analyzes entered
    information, including assessment results and attendance, to
    identify patterns associated with student performance.
-   **Performance prediction:** The application uses machine-learning
    models to estimate students' expected academic performance.
-   **Academic risk identification:** Prediction results can help
    identify students who may require additional academic attention.
-   **Report generation:** The application presents performance-related
    information and prediction results.
-   **Performance monitoring and visualization:** The draft describes
    dashboards, attendance analysis, student progress tracking, and data
    visualization.
-   **User access:** The draft reports separate student and teacher
    portals. Students can view available prediction and academic
    information, while teachers can manage marks and review predictions.

These capabilities are reported from the description available to the
project team. The original chapter does not provide the application's
official product name, website address, developer, access date,
screenshots, or technical documentation. Therefore, the project team
should record those details and verify each stated function before final
submission. The chapter does not assume that the application is
officially deployed at Hawassa University.

## 2.3 Players of the Existing System

The participants involved in the existing academic support approaches
have different responsibilities. The following table summarizes the
roles identified in the project team's investigation and the functions
attributed to the prediction application in the website description.

  -----------------------------------------------------------------------
  Actor/Player                        Responsibilities
  ----------------------------------- -----------------------------------
  **Student**                         Discusses academic concerns with an
                                      advisor, seeks guidance about
                                      academic progress, and makes
                                      academic decisions. In the
                                      prediction application described by
                                      the project team, students can view
                                      available scores, attendance
                                      information, and prediction
                                      results.

  **Academic Advisor**                Provides academic guidance,
                                      discusses students' academic
                                      challenges, helps students consider
                                      academic decisions, and supports
                                      study planning.

  **Instructor/Lecturer**             Supports students' learning and
                                      manages or provides academic
                                      information such as assessment
                                      marks and attendance, according to
                                      the institution's procedures. The
                                      prediction application's website
                                      description, as reported in the
                                      original draft, identifies teachers
                                      as users who can enter or manage
                                      student marks and review
                                      predictions.

  **System Administrator**            Oversees application-related
                                      activities and manages authorized
                                      user or student information. The
                                      original draft identifies
                                      administrators as users who can
                                      enter student data in the
                                      prediction application.
  -----------------------------------------------------------------------

The responsibilities of an instructor, academic advisor, and system
administrator should not be treated as interchangeable. An instructor is
primarily concerned with teaching and assessment, an academic advisor
supports students in academic planning and decision-making, and a system
administrator manages technical access and application operations. The
exact permissions in the existing application should be confirmed from
its documentation or direct examination.

## 2.4 Report Generation in the Existing System

Reporting supports the review and monitoring of academic information. In
the existing approaches examined by the project team, reporting takes
two forms: performance-related information presented by the web-based
prediction application and academic information discussed during
face-to-face advising.

### 2.4.1 Reports in the Web-Based Prediction Application

According to the description recorded by the project team, the web-based
prediction application presents information related to student
performance, attendance, assessment results, and predicted academic
outcomes. The information may include:

-   Examination and assessment scores.
-   Assignment marks.
-   Attendance information or attendance rates.
-   Student performance summaries.
-   Predicted performance results.
-   Visual summaries or dashboards, where provided by the application.

Such information can help students and authorized academic staff review
academic performance and identify cases that may require further
attention. The precise report formats, export options, filtering
capabilities, and access permissions should be confirmed by examining
the actual application. They should not be assumed if they have not been
observed.

### 2.4.2 Information Used During Face-to-Face Advising

In face-to-face advising, students and advisors review relevant academic
information during consultation. This may include course results,
academic progress, failed or repeated courses, and issues raised by the
student. The advisor uses the information available at the time of
consultation to understand the student's situation and provide guidance.

Unlike an automated reporting application, a face-to-face advising
discussion does not necessarily produce a standardized electronic
report. Whether advising records, action points, or follow-up notes are
formally documented at Hawassa University must be established through
institutional investigation.

### 2.4.3 Reporting Limitations Relevant to the Proposed System

The project does not assume that every existing report is unavailable or
ineffective. Rather, the proposed system will investigate whether the
available reporting practices can be extended to support a more
connected view of student performance, course risk, semester workload,
academic progress, and advising actions. Any reports implemented in the
proposed system will be subject to role-based access so that users can
view only the student information they are authorized to access.

## 2.5 Weaknesses of the Existing System

The existing approaches provide useful support, but the project team
identified areas that may limit the availability of integrated and
proactive academic assistance. The points below distinguish between
limitations of the general approach and limitations that can be
established from the available description of the prediction
application.

-   **Dependence on students initiating advising:** In a
    consultation-based process, a student may need to contact an advisor
    to raise an academic concern. Students who do not seek assistance
    may not receive advice at the time it would be most useful. The
    extent to which this occurs at Hawassa University requires
    confirmation from students and advisors.
-   **Dependence on advisor availability:** Face-to-face consultation
    requires the student and advisor to be available at a suitable time.
    This can make immediate guidance difficult when schedules do not
    align.
-   **Limited integration of different academic information:** Academic
    decisions may require a combined view of grades, course history,
    prerequisites, credit limits, assessment schedules, and degree
    requirements. The existing approaches identified in this project
    have not been shown to provide all these functions in one integrated
    environment.
-   **Prediction does not automatically provide an intervention:** A
    predicted result or risk category can alert users to a possible
    problem, but it does not by itself provide a practical action plan,
    arrange follow-up, or ensure that the student receives appropriate
    support.
-   **Limited explanation of prediction results:** The available
    description of the prediction application does not establish how
    clearly it explains the factors contributing to an individual
    prediction. A prediction should be accompanied by understandable
    explanations and should not be interpreted as a guaranteed outcome.
-   **Unverified support for personalized study planning:** The original
    investigation does not establish that the prediction application
    creates study plans based on a student's available time, upcoming
    assessments, course demands, and areas requiring improvement.
-   **Unverified support for course and semester workload analysis:**
    The available description does not establish that the identified
    application evaluates course combinations, total semester workload,
    assessment concentration, or timetable and examination conflicts.
-   **Unverified support for rule-based academic advising:** The
    application description does not establish whether it checks course
    prerequisites, registration eligibility, credit-load limits,
    remaining degree requirements, or possible graduation delays against
    official university rules.
-   **Limited evidence of recommendation follow-up:** The available
    information does not establish whether students' actions after
    receiving recommendations are recorded and reviewed to determine
    whether further support is needed.
-   **Fragmented support across approaches:** Face-to-face advising and
    performance prediction offer different capabilities. Based on the
    information available to the project team, there is no verified
    evidence that the two identified approaches are integrated into one
    workflow combining prediction, academic-rule checking, workload
    analysis, personalized planning, and advising follow-up.

These points define areas for further investigation and system
improvement. They should not be interpreted as proof that Hawassa
University has no other systems or services addressing these needs. The
project team should validate institution-specific observations through
stakeholder consultation and document analysis.

## 2.6 Strengths of the Existing System

The existing approaches also have important strengths that should be
retained or supported by the proposed system.

-   **Direct human interaction:** Face-to-face advising allows students
    to explain their concerns, ask questions, and receive responses from
    a person who can consider context beyond recorded academic data.
-   **Personalized professional judgment:** Academic advisors can
    consider individual circumstances and institutional procedures when
    discussing academic options with students.
-   **Opportunity for academic discussion:** Students can raise concerns
    that may not be represented in grades or other structured records.
-   **Use of academic information:** Student records, assessment
    results, and attendance information provide evidence that can
    support academic review and advising.
-   **Automated performance analysis:** The web-based prediction
    application described by the project team applies machine-learning
    techniques to analyze student information and estimate academic
    performance.
-   **Use of multiple input variables:** The application description
    identifies several types of student information, including
    attendance, study hours, examination scores, assignment marks, and
    classroom participation. Considering multiple variables may provide
    a broader analysis than relying on a single assessment result,
    although the usefulness of each variable depends on data quality and
    model validation.
-   **Performance presentation and visualization:** Dashboards and
    visual summaries, where available, can make academic information
    easier for users to review.
-   **Web-based access:** A browser-based application can allow
    authorized users to access relevant information without requiring
    them to be physically present at the same location.
-   **Potential for early identification:** Performance predictions may
    help academic staff identify students who could benefit from timely
    attention, provided that the model is validated and its results are
    interpreted appropriately.

The proposed system should build on these strengths. In particular, it
should complement human academic advising rather than replace it.
Predictions and automated recommendations should support, not override,
the judgment of students and authorized university advisors.

# CHAPTER TWO

# DESCRIPTION OF THE EXISTING SYSTEM

## 2.1 Introduction

Academic advising and student performance monitoring are important activities in higher education. Students need access to accurate academic information to understand their progress, identify difficulties, make informed decisions, and plan their studies. Academic advisors and instructors also rely on relevant student records and institutional academic rules when providing guidance.

For this project, the existing academic support context is examined through two connected elements: the academic information and records maintained through university procedures, and the advising support provided through direct interaction between students and academic personnel. The project does not identify or assume the existence of a particular third-party student-performance prediction website or application. Any digital platform, reporting tool, or information system currently used by the university will be documented only after it has been confirmed through institutional investigation.

This chapter describes the functions, participants, information and reporting practices, strengths, and limitations relevant to the existing academic support context. It then discusses related research and presents the proposed **AI-Powered Academic Intelligence & Student Performance Prediction System**.

## 2.2 Functions of the Existing System

The existing academic support context relevant to this project includes the handling of academic records and the provision of academic guidance. The exact procedures and tools used by the university must be confirmed through interviews, observation, and authorized institutional documents. The functions described below identify the academic activities that form the basis of the investigation; they are not intended to assert unverified details about a particular university information system.

### 2.2.1 Academic Information and Record Handling

Universities maintain academic information required to administer teaching and monitor student progress. Depending on the applicable institutional procedures, this information may include student details, programme and curriculum information, course registrations, assessment results, semester grades, and academic standing.

These records support activities such as:

- **Student academic record maintenance:** Maintaining information about students and their academic histories.
- **Course and curriculum administration:** Using approved programme structures, course information, prerequisites, and curriculum requirements.
- **Registration and result processing:** Recording course registrations, assessment outcomes, and final grades according to institutional procedures.
- **Academic progress review:** Consulting available academic records to understand completed courses, outstanding requirements, failed or repeated courses, and overall progress.
- **Administrative reporting:** Preparing or retrieving academic information required by students and authorized university personnel.

The specific offices responsible for each activity, the systems or documents used, and the extent of automation must be verified during the project’s requirements investigation.

### 2.2.2 Face-to-Face Academic Advising

Face-to-face academic advising involves direct communication between a student and an academic advisor. A student can explain academic concerns, ask questions, and discuss possible actions with an advisor. The advisor uses the information available and professional judgment to provide guidance within the applicable university rules.

The advising activities relevant to this project include:

- **Academic guidance:** Discussing academic progress, programme requirements, course choices, and study-related concerns.
- **Discussion of academic difficulties:** Reviewing concerns such as low marks, failed courses, repeated courses, and challenges affecting study progress.
- **Academic decision support:** Helping students understand available academic options and the rules that apply to their circumstances.
- **Study planning:** Discussing areas requiring attention and possible ways to organize academic work.
- **Follow-up consultation:** Reviewing progress in later consultations when follow-up is arranged.

The exact advising procedures, frequency of meetings, records maintained, and responsibilities of advisors at Hawassa University must be established through stakeholder consultation and relevant institutional documents.

## 2.3 Players of the Existing System

The academic support activities considered in this project involve students and university personnel who maintain, interpret, or use academic information. The following table identifies the principal participants relevant to the investigation. Their precise responsibilities and authorization levels must be confirmed against the university’s organizational structure and official procedures.

| Actor/Player | Responsibilities relevant to the existing academic support context |
|---|---|
| **Student** | Participates in academic activities, reviews available academic information, raises academic concerns, consults advisors when necessary, and makes academic decisions in accordance with university rules. |
| **Academic Advisor** | Provides academic guidance, discusses students’ academic progress and challenges, explains applicable academic requirements, and supports students in considering academic options. |
| **Instructor/Lecturer** | Delivers courses, conducts or supports assessment, and records or submits academic results according to the institution’s procedures. |
| **Department Head or Authorized Department Personnel** | Oversees relevant departmental academic activities and may review academic information or approve actions within the authority assigned by the university. |
| **Registrar or Authorized Academic Records Personnel** | Maintains or administers official student and academic records, registration information, and results according to institutional responsibilities. |

The table describes roles relevant to the project rather than asserting that every participant uses the same information system. The project will verify the actual responsibilities, approval paths, and access permissions before translating them into system requirements.

## 2.4 Report Generating in the Existing System

Academic reporting provides information used to monitor student progress and support academic administration. In the existing context examined by this project, relevant information may be available through official academic records, reports prepared by responsible university offices, and information reviewed during advising consultations.

Depending on the records and reporting procedures confirmed by the university, relevant information may include:

- Student academic profiles and programme information.
- Course registration and course-completion records.
- Assessment results, semester grades, and cumulative academic performance.
- Failed, repeated, completed, and outstanding courses.
- Academic standing and progress toward programme requirements.

The project does not assume that all these reports are currently generated automatically, are available to every actor, or are stored in one integrated system. Their formats, generation procedures, update frequency, filtering options, and access permissions will be investigated through authorized sample reports and interviews.

During face-to-face advising, students and advisors may consult relevant academic information to discuss progress and possible actions. Whether these consultations produce standardized electronic advising reports, formal action records, or follow-up notes must also be confirmed through institutional investigation.

The proposed system will provide role-appropriate reports and dashboards based on verified data. Access to student records will be restricted according to authorization rules, and system-generated predictions or recommendations will be clearly distinguished from official academic records and decisions.

## 2.5 Weakness of the Existing System

The project will investigate whether the current academic information and advising practices present limitations that could be addressed through an integrated decision-support system. The following are potential areas of concern to be validated through questionnaires, interviews, observation, and document analysis; they should not be treated as confirmed institutional deficiencies before that investigation is completed.

- **Fragmented academic information:** Relevant information may be maintained or accessed through different offices, records, or tools. If information is not readily connected, students and advisors may need additional effort to obtain a complete view of academic progress.
- **Dependence on consultation for some forms of guidance:** Students may need to approach an advisor to discuss concerns that could benefit from timely review. The extent to which students can access guidance outside scheduled consultations requires investigation.
- **Limited early-warning support:** Final grades describe completed academic outcomes, but they may not provide an early indication of difficulty during an ongoing semester. The availability of earlier progress indicators will be examined.
- **Difficulty assessing combined workload:** Credit hours alone may not represent the demands created by overlapping assessments, assignment deadlines, repeated courses, or timetable conflicts. The availability of information for this type of analysis must be investigated.
- **Manual effort in applying academic rules:** If prerequisite, credit-load, or programme-completion checks depend on manual review, students and staff may need additional time to verify requirements. The actual procedures and tools used for these checks must be confirmed.
- **Limited continuity of advising information:** If consultation outcomes and follow-up actions are not recorded consistently, it may be difficult to review the support previously provided to a student. The university’s current advising-record practices will be investigated.
- **Lack of integrated decision support:** The project will examine whether academic records, performance analysis, workload information, study planning, and advising support are available through connected processes or require users to consult separate sources.

These points define investigation questions and possible improvement opportunities. They do not establish that Hawassa University lacks existing digital services or that every listed limitation currently occurs. The final description of institution-specific weaknesses must be based on evidence collected with appropriate authorization.

## 2.6 Strength of the Existing System

The existing academic support context has important strengths that the proposed system should preserve and complement.

- **Official academic records:** University-maintained records provide the authoritative basis for reviewing student registrations, assessment outcomes, grades, and academic progress.
- **Established academic rules and procedures:** Approved curricula, prerequisites, registration requirements, and academic regulations provide a formal basis for consistent academic administration.
- **Human academic judgment:** Advisors and instructors can consider personal circumstances and contextual information that may not be represented in structured academic records.
- **Direct communication:** Face-to-face advising allows students to explain concerns, ask follow-up questions, and discuss options with academic personnel.
- **Professional and institutional accountability:** Academic decisions remain subject to the responsibilities and approval procedures assigned to authorized university personnel.
- **Existing academic information sources:** Records and reports already maintained by the university can provide a foundation for improved monitoring and decision support, subject to access authorization, data quality, and technical feasibility.

The proposed system should build on these strengths rather than replace official records, institutional procedures, or human academic judgment. Predictions and recommendations will be advisory; official academic and placement decisions will remain with the university authorities designated to make them.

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

Student performance prediction applies statistical analysis and
machine-learning methods to historical or current educational data to
estimate academic outcomes. Depending on the study, the target may be a
final grade, performance category, pass/fail status, dropout risk, or
future semester achievement. The choice of target and the timing of
prediction are important because a useful early-warning model must make
predictions before the final outcome is already known.

Nemomsa, Sharma, and Mulugeta (2020) examined student performance
analytics using educational data mining techniques. Their study
categorized student status into performance groups and compared
decision-tree algorithms, including J48 and Random Forest, Bayesian
algorithms, including Naïve Bayes and BayesNet, and rule-based
algorithms, including JRip and PART. The study reported overall
classifier accuracy above 80%, but also indicated that prediction
performance differed across classes and was weakest for the
failing-student class. This finding is important because overall
accuracy alone may hide poor identification of students who need support
most. The study supports the use of educational data mining for
performance analysis while highlighting the need to evaluate each
outcome class separately.

Tsedalu (2020) investigated the prediction of student performance in
selected subjects, specifically English and Mathematics. The study used
student learning-behavior and background attributes and compared J48,
Naïve Bayes, and Random Forest classifiers. The reported accuracies were
72.2% for J48, 72.4% for Naïve Bayes, and 69.23% for Random Forest. The
results show that the best-performing algorithm can vary with the
dataset and prediction task. The study is relevant because it
demonstrates the application of data-mining methods to educational
records, but its selected-subject context differs from a
university-level system that supports course-level and semester-level
academic decisions.

Getachew (2020), in a Hawassa University study, developed an academic
performance prediction model for teacher-training college students. The
repository abstract reports a dataset of 1,023 active students from the
2018/2019 academic year. The study considered academic and background
information, including previous schooling, department, library use,
study hours, family support, and other questionnaire-based variables.
This study is locally relevant because it was conducted at Hawassa
University. However, its population was students in a teacher-training
college, and its dataset and target context should not automatically be
treated as representative of undergraduate Computer Science students.

Mohammed, Ayde, and Bedaso (2023) studied undergraduate student
achievement prediction in Ethiopian higher education institutions using
student-management-system data. The repository record reports the use of
variables such as grade points, grades, previous GPA-related
information, and other student attributes. The study compared several
machine-learning algorithms, including Random Forest, K-nearest
neighbors, logistic regression, support vector machines, and Naïve
Bayes. The reported accuracies were very high for some models. These
figures should be interpreted cautiously unless the full thesis's data
partitioning, feature timing, class distribution, and possible data
leakage are examined. In particular, variables that directly encode or
are calculated from the target outcome can make prediction results
appear unrealistically strong.

Diekuu et al. (2025) examined next-term student performance prediction
in degree programmes using an AI-based approach, with a case study from
Ghana. The study emphasizes the value of longitudinal academic records
for forecasting future performance and reports that prior academic
performance, including semester GPA and earlier grades, is influential
in its models. This work is relevant to the proposed system's intention
to use historical academic records for early identification of possible
academic difficulties. Its results, however, must be validated against
the data and academic context of the institution where the proposed
system will be evaluated.

Nyawira, Musau, Adem, and Jobunga (2025) examined student attrition
prediction in Kenyan universities by comparing Decision Tree, Random
Forest, Naïve Bayes, and Logistic Regression classifiers. Their study
reports that Logistic Regression achieved the most balanced precision
and recall among the compared methods. The study is relevant to early
warning, but its target is student attrition rather than the outcome of
an individual course or a semester GPA. Its reported results therefore
provide context, not a performance benchmark for the proposed CS
prediction tasks.

Mukooyo and Kasse (2024) presented an early student-dropout prediction
model based on information collected from five higher-education
institutions in Uganda. Their article reports 532 respondents and a
validation experiment involving 523 participants, with the model
predicting a 10% dropout proportion. This proportion should not be
misinterpreted as a model-accuracy score. The work provides a regional
example of early-warning research, while its dropout target differs
from the course-level and semester-level outcomes planned for this
project.

Mushi and Ngondya (2021) studied mathematics performance among
management students at Mzumbe University in Tanzania. They reported
99% accuracy for a Random Forest model. However, the study's predictor
set included final-examination marks while the target was the final
course pass/fail outcome. Because the final examination contributes to
that outcome, this creates a serious risk of target leakage for any
claim of prediction before the final examination. The reported accuracy
must therefore not be treated as evidence that the same level of early
prediction is achievable in this project. The proposed system will
exclude information that would not be available at its defined
prediction time.

Taken together, the additional African studies reinforce two design
requirements: prediction targets must match the intended intervention,
and model inputs must be restricted to information available at the
time the prediction is made. Differences between attrition, course
outcome, and semester-performance targets must remain explicit.

Taken together, these studies show that academic performance prediction
has been investigated in Ethiopian and other African higher-education
contexts. They also show that the choice of variables, target
definition, dataset, and evaluation method affects model performance.
The proposed project should therefore compare suitable baseline and
machine-learning models using institutionally authorized data, avoid
using information that would not be available at prediction time, and
report class-specific precision, recall, and F1-score rather than
relying only on overall accuracy.

### 2.7.1.2 Academic Advising and Conversational Support Systems

Academic advising involves more than predicting grades. It may include
helping students understand academic regulations, registration
requirements, course choices, academic warnings, probation, and progress
toward graduation. A digital advising system can make some information
easier to access, but its recommendations must be based on accurate
institutional rules and should preserve access to human support.

Tsegab (2017) developed a dialogue system for advising students in
Ethiopian public universities. The study proposed the Higher Education
Students Advising System (HESAS), designed to support communication
between students and an academic advising service. Its described
components included a user interface, spelling corrector,
natural-language understanding, dialogue manager, response generator,
and advising service. The repository abstract reports that the system
was evaluated using traditional natural-language-processing measures and
achieved a result close to 83% for precision, recall, and F1 in the
second experimental phase. This work is particularly relevant because it
demonstrates an Ethiopian research effort focused on conversational
academic advising rather than performance prediction alone.

The HESAS study provides a useful foundation for considering how
students may interact with a digital advising service. However, a
conversational interface alone does not establish that a system can
accurately predict student performance, calculate workload, validate
course prerequisites, or generate feasible semester plans. These
functions require reliable academic records, formal university rules,
and separate analytical or rule-based components.

Alloug, Daoudi, and Oumaira (2026) conducted a systematic literature
review of AI-based academic advising across the student lifecycle. Their
review analyzed 27 peer-reviewed studies published between 2018 and
2025. The authors report that many systems focus on academic pathway
recommendations using machine-learning or hybrid approaches, while
early-warning systems commonly use predictive classification. They also
identify growing interest in generative AI for interactive advising and
highlight continuing concerns about transparency, evaluation standards,
and institutional interpretability. This review supports the view that
AI advising should be treated as a socio-technical service: a system
must not only generate recommendations but also make their basis
understandable and fit the institution's actual academic processes.

The reviewed research suggests that the proposed system should combine
conversational access with validated academic information. The
conversational assistant should explain system results and official
rules, not invent course requirements or make unsupported decisions.
Decisions such as registration eligibility and prerequisite completion
should be checked by a rule-based component using approved curriculum
information.

### 2.7.1.3 Academic Risk Identification and Early Warning

Early-warning systems aim to identify students who may be at risk of
poor academic outcomes while there is still time for support. Their
usefulness depends on when the prediction is made, which variables are
available at that time, how accurately the system identifies students in
the at-risk class, and whether appropriate interventions follow.

The Ethiopian performance-prediction studies reviewed above provide
evidence that student records can be analyzed to classify performance or
achievement. However, a model that classifies a student's final status
after all marks are available is not necessarily an early-warning model.
To support early intervention, the proposed system should define a
prediction point, such as after selected continuous-assessment
activities or at a specified point in the semester. It should then use
only information available by that point.

The model should also distinguish between a risk indicator and a
confirmed academic outcome. A student identified as potentially at risk
should be offered an opportunity for review and support, not labelled as
certain to fail. Authorized academic staff should be able to consider
circumstances that are not represented in the dataset.

### 2.7.1.4 Personalized Study Planning and Workload Support

Personalized study planning requires the system to consider the
student's learning priorities together with practical constraints.
Relevant information may include course requirements, assessment dates,
available study hours, areas of difficulty, and the student's progress
against a plan. Workload analysis can also examine credit load, the
number and timing of assessments, and possible timetable or examination
conflicts.

The studies reviewed in this section provide stronger direct evidence
for performance prediction and academic advising dialogue systems than
for an integrated workload and study-planning solution in the specific
Hawassa University context. The project therefore treats workload
analysis and personalized study planning as proposed system functions
that must be designed and evaluated, rather than claiming that the
reviewed studies have already established the effectiveness of the exact
approach planned here.

For the proposed system, workload and schedule analysis should initially
use transparent calculations and constraint checks. For example, the
system can identify overlapping examination times, closely grouped
assessment deadlines, or a high concentration of assessment tasks within
a short period. A study plan should be considered feasible only when it
fits the student's declared available time and the known academic
schedule. Self-reported study hours and personal understanding ratings
should be treated as optional, potentially imprecise inputs rather than
unquestionable facts.

Matimba and Ngoma (2026) developed a constraint-based academic timetable
and conflict-detection system in a Zambian higher-education context.
Their system used a Constraint Satisfaction Problem approach to support
dynamic class rescheduling and check lecturer, venue, and
programme-level conflicts. This provides a relevant technical precedent
for explicit constraint checking. Its focus is institutional timetable
rescheduling, however, not student workload measurement or prediction
of academic performance. The proposed project will therefore use
constraint checks only for the schedule information it can verify and
will not claim to reproduce a full institutional timetable optimizer.

### 2.7.1.5 Summary and Comparative Analysis of Related Studies

  ----------------------------------------------------------------------------------
  Study             Context and focus  Methods or system    Relevance to the
                                       described            proposed project
  ----------------- ------------------ -------------------- ------------------------
  Nemomsa, Sharma,  Student            J48, Random Forest,  Supports educational
  and Mulugeta      performance        Naïve Bayes,         data mining and
  (2020)            analytics in       BayesNet, JRip, and  highlights the need to
                    Ethiopia           PART                 evaluate failing-student
                                                            classification
                                                            separately.

  Tsedalu (2020)    English and        J48, Naïve Bayes,    Demonstrates that model
                    Mathematics        and Random Forest    performance depends on
                    performance                             the dataset and
                    prediction in                           prediction task.
                    Ethiopia                                

  Getachew (2020)   Academic           Educational data and Provides local
                    performance        machine-learning     institutional research
                    prediction for     prediction           context, although the
                    teacher-training                        population differs from
                    college students                        the proposed target
                    at Hawassa                              programme.
                    University                              

  Tsegab (2017)     Dialogue-based     HESAS dialogue       Provides a local
                    academic advising  system with          precedent for
                    for Ethiopian      natural-language     conversational academic
                    public             processing and an    advising.
                    universities       advising service     

  Mohammed, Ayde,   Undergraduate      Comparison of        Provides evidence of
  and Bedaso (2023) achievement        several              performance-prediction
                    prediction in      machine-learning     research using Ethiopian
                    Ethiopian higher   classifiers using    higher-education
                    education          student-management   records; reported high
                                       data                 accuracy requires
                                                            careful methodological
                                                            examination.

  Diekuu et        Next-term          AI-based prediction  Supports the relevance
  al. (2025)        performance        using longitudinal   of historical
                    prediction in a    academic performance performance records for
                    Ghanaian                                next-term prediction.
                    degree-programme                        
                    case study                              

  Alloug, Daoudi,   Systematic review  Review of 27 studies Identifies trends in
  and Oumaira       of AI-based        published from 2018  pathway recommendations,
  (2026)            academic advising  to 2025              early-warning systems,
                                                            generative AI,
                                                            transparency, and
                                                            evaluation.
  ----------------------------------------------------------------------------------

The comparative discussion also considers Nyawira et al. (2025) on
student attrition in Kenya, Mukooyo and Kasse (2024) on early dropout
warning in Uganda, Mushi and Ngondya (2021) on mathematics performance
in Tanzania, and Matimba and Ngoma (2026) on constraint-based timetable
conflict detection in Zambia. These studies address different targets
and operational problems: attrition, course pass/fail, and institutional
timetable conflicts are not interchangeable with course-level risk or
semester-performance prediction for Computer Science students.

The studies demonstrate that student performance prediction and digital
academic advising have both been investigated. However, they differ in
their target populations, datasets, prediction targets, and system
functions. Some focus primarily on classifying academic performance,
while others focus on conversational advising or academic pathway
recommendations. Their findings cannot be assumed to transfer directly
to Hawassa University without local validation.

### 2.7.1.6 Identified Research and System Development Gap

The reviewed work provides a foundation for the proposed project, but it
does not establish that one system already provides all the functions
planned for this project in the target institutional context. The
project is therefore motivated by an integration and context-specific
system-development need, rather than by a claim that no related research
or applications exist.

The proposed system will address the following areas:

1.  **Performance prediction and early warning:** Use authorized
    historical and current academic information to estimate course or
    student performance risk at a defined point in the semester.
2.  **Explainable academic advising:** Present understandable
    explanations and recommendations based on validated academic records
    and approved university information.
3.  **Rule-based academic decision support:** Check prerequisites,
    registration eligibility, permitted credit loads, and degree
    requirements using formal academic rules rather than relying on an
    unconstrained language model.
4.  **Semester workload intelligence:** Analyze course combinations,
    credit loads, assessment density, and available schedule information
    to identify possible workload pressure and timetable conflicts.
5.  **Personalized study planning:** Help students prepare feasible
    study plans based on academic priorities, assessment dates, and
    available study time.
6.  **Academic progress monitoring:** Present relevant progress
    information to students and authorized advisors so that
    recommendations can be reviewed over time.
7.  **Staged field and programme selection guidance:** Provide
    university-wide field-selection information for all eligible
    participants and conditional Engineering programme guidance only
    for students who selected Pre-Engineering, using verified and
    versioned university policy.

The intended contribution is the design and implementation of an
integrated, explainable academic decision-support prototype for the
Faculty of Informatics (CS, IT, and IS), together with a separate
university-wide field-selection guidance stage and a conditional
Pre-Engineering programme-selection stage. Its prediction
performance and recommendation usefulness will need to be evaluated
using available, authorized data and feedback from relevant users. The
project will not claim that the system guarantees improved grades or
replaces academic advisors.

### 2.7.2 Proposed System Overview

The proposed system is titled **AI-Powered Academic Intelligence & Student Performance Prediction System**. It is a web-based academic intelligence and decision-support system intended to help students monitor academic performance, identify potential difficulties, plan their studies, and make informed academic decisions. It will also provide authorized instructors and academic advisors with relevant information for supporting students.

The implementation has two connected but distinct scopes. First, the field-selection guidance component supports all eligible students participating in the university-wide field-selection process, regardless of which field they may choose. Second, only students who select Pre-Engineering and must subsequently choose a specific Engineering programme receive the second-stage programme-selection guidance. Separately, the Faculty of Informatics academic services cover Computer Science (CS), Information Technology (IT), and Information Systems (IS), with advanced academic-intelligence functions initially implemented for CS and foundational services for IT and IS.

The exact timing, academic inputs, available fields/programmes, and eligibility thresholds for each placement stage must be configured from current university-approved documents. Until those documents are obtained and verified, the system requirements will not assume a particular semester, GPA threshold, ranking formula, or programme list.

The academic-support modules will use one integrated platform for CS, IT, and IS. Advanced prediction, workload intelligence, and personalized study planning will initially focus on CS; IT and IS will receive student profiles, academic records, basic progress monitoring, shared-course information, and limited guidance based on verified programme rules. The staged field-selection guidance is a separate university-wide function and is not restricted to the Faculty of Informatics.

### 2.7.2.1 Student Performance Prediction

The system will analyze available historical academic records and
current-semester information to estimate student performance or identify
possible academic risk. Candidate input variables may include previous
GPA, previous course results, current assessment marks, attendance, and
course history, depending on data availability and institutional
authorization.

The prediction component will support two distinct tasks where the authorized dataset is adequate: (1) course-level outcome or academic-risk estimation for an individual registered CS course, and (2) semester-level performance estimation, such as semester GPA or an approved performance category. These tasks may require separate models and target definitions. The prediction time point and input variables will be selected only after examining the assessment calendar and dataset, so that information recorded after the target outcome is not used as an input. CGPA and previous course results may be used as historical indicators where appropriate; the system will not assume that one model predicts every outcome. The models will be trained and evaluated using suitable machine-learning methods. Results will be presented as estimates, not guaranteed outcomes. Where feasible, it will provide
explanations of the factors associated with a prediction so that
students and advisors can understand why further attention may be
appropriate.

### 2.7.2.2 Rule-Based Academic Advising and AI-Assisted Explanations

The academic advising component will provide students with guidance
based on their academic records, course information, and verified
university rules. Students may use a conversational interface to ask
questions about their progress, academic performance, course
requirements, and available guidance.

The advising component will distinguish between predictive
recommendations and official academic decisions. For example, course
prerequisites, registration eligibility, credit limits, and degree
completion requirements will be checked against structured and approved
academic rules. The conversational assistant will explain the results of
those checks but will not independently invent or override university
regulations.

Recommendations will remain advisory. Students and authorized academic
advisors will retain responsibility for reviewing important academic
decisions.

### 2.7.2.3 Semester Workload Intelligence

The system will examine a student's selected or registered courses to
identify potential workload pressure. Depending on the information
available, it may consider total credit hours, course combinations,
assessment dates, examination schedules, and timetable information.

The system will identify possible conflicts, such as overlapping
examinations or several major assessment deadlines occurring within a
short period. It may also provide a workload summary to help students
and advisors recognize periods that require additional planning. The
quality of this component will depend on the completeness and accuracy
of course and schedule data.

### 2.7.2.4 Personalized Study Planning

The study-planning component will help students organize study
activities around their academic priorities and available time. It may
use upcoming assessment dates, course workload, identified areas of
difficulty, and the student's declared weekly availability to propose a
study schedule.

Students should be able to review and adjust the suggested plan. The
system may compare planned and completed activities where students
choose to record their progress. Since self-reported study time and task
completion may be inaccurate, these values will be treated as planning
information rather than objective measures of learning.

### 2.7.2.5 Academic Progress Monitoring

The system will present relevant information about student progress,
including completed courses, current performance, failed or repeated
courses, and remaining degree requirements where reliable curriculum
data are available. It may identify potential academic delays by
comparing a student's progress with the approved programme structure.

Any graduation-delay indication will be presented as an estimate based
on recorded academic progress and applicable programme rules. It will
not be treated as an official graduation decision.

### 2.7.2.6 Staged University-Wide Field and Pre-Engineering Programme Selection Guidance

The selection-guidance component has two separate stages:

**Stage One – University-wide field selection:** The system will support all eligible students participating in the university-wide field-selection process. It will present all fields officially available to the relevant cohort and provide transparent comparisons and guidance using student preferences, interests, academic strengths, and verified eligibility criteria. It is not limited to Natural Science students or to Engineering-related fields.

**Stage Two – Pre-Engineering programme selection:** Only students who have selected Pre-Engineering and are required to choose a specific Engineering programme will receive this second-stage guidance. The system will present the Engineering programmes officially available to that cohort and explain relevant programme characteristics and verified selection criteria. The exact timing and academic results used at this stage will be configured only after the current university placement policy is obtained and confirmed.

Both stages will use transparent, configurable rules and verified information rather than an unvalidated machine-learning placement model. Recommendations are advisory: the system will not rank students for official placement, guarantee admission, or replace the university's authorized placement decision. Each recommendation should identify the policy version and criteria used so that its basis can be reviewed.

### 2.7.2.7 Users and Their Responsibilities

The proposed system will support the following users:

-   **Students:** View their academic information, review performance
    predictions, receive academic guidance, examine workload summaries,
    and create or update study plans.
-   **Instructors/Lecturers:** Enter or update authorized course-related
    information, such as assessment results and attendance, and review
    relevant course-level summaries.
-   **Academic Advisors:** Review the progress of assigned students,
    examine risk indicators, understand recommendations, and provide
    human guidance.
-   **Department Heads or Authorized Academic Managers:** Review
    aggregated academic trends and reports relevant to programme-level
    academic planning, subject to institutional permissions.
-   **System Administrators:** Manage user accounts, roles, system
    configuration, and technical operations without receiving
    unrestricted access to academic information unless specifically
    authorized.

Access to student records will be controlled according to user roles and
institutional requirements. The system will use only data that the
project is authorized to process.

### 2.7.2.8 Proposed System Approach and Boundaries

The proposed system will combine several complementary techniques rather
than placing every function inside one machine-learning model:

-   Machine-learning models will be used for performance prediction
    where suitable historical data are available.
-   A rule-based component will check academic regulations,
    prerequisites, registration eligibility, credit limits, and degree
    requirements.
-   Scheduling and constraint-checking logic will identify timetable,
    examination, and assessment conflicts.
-   Workload calculations will summarize course demands and assessment
    concentration.
-   A study-planning component will propose schedules subject to the
    student's available time and known academic commitments.
-   An AI-assisted explanation interface may explain validated system
    information and guide users to relevant academic resources. Formal
    eligibility and prerequisite checks will use deterministic rules
    based on approved policy data. The interface will not invent official
    academic rules or make final institutional decisions.

The academic-support scope covers Computer Science, Information Technology, and Information Systems with phased feature depth. The university-wide field-selection guidance is available to all eligible participants, while the second-stage Engineering programme guidance is restricted to students who selected Pre-Engineering. Direct integration with every institutional information system, automated lecturer ranking, and guaranteed prediction of a student's entire academic future are not objectives of the initial implementation.

Overall, the proposed system aims to complement existing academic
advising and performance-monitoring practices by integrating prediction,
academic-rule checking, workload analysis, personalized study planning,
and progress monitoring in one explainable web-based platform. It is
intended to support students and academic staff while preserving human
oversight and the authority of the university's official academic
procedures.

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
