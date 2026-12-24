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
