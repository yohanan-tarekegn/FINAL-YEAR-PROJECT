# CHAPTER FOUR
# SYSTEM ARCHITECTURE AND DESIGN

## Introduction

This chapter presents the proposed system architecture, security and deployment design, object-oriented model, database structure, and user-interface design. The design translates the requirements in Chapter Three into a coherent technical specification for the Hawassa University academic intelligence platform.

### Design Objectives

The design aims to provide:
- A modular and maintainable web architecture.
- Secure, role-based access to academic information.
- Consistent academic records and verified rule-based checks.
- Separate, explainable prediction tasks where suitable data exist.
- Clear distinction between official records, estimates, and advisory recommendations.
- Responsive interfaces for the defined user groups.

### Design Principles

The design follows separation of concerns, least-privilege access, data integrity, reuse of shared academic entities, explainability, and human oversight. It keeps rule-based academic checks separate from machine-learning predictions and preserves official placement decisions as distinct records.

## 4.1 High-Level System Architecture

### 4.1.1 Architectural Style

The system will use a **modular three-tier web architecture**: React provides the presentation tier; Django and Django REST Framework implement application logic and APIs; and Supabase provides managed PostgreSQL storage. The initial backend will be a modular monolith rather than independently deployed microservices, reducing deployment complexity while keeping functional modules separated. Prediction functions will initially run as a controlled backend module.

**Figure 4.1: High-level system architecture**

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

The browser communicates with the Django API over HTTPS; React never connects directly to PostgreSQL. Database credentials remain server-side.

### 4.1.2 Presentation Tier

The React single-page application provides responsive, role-specific screens for students, lecturers, advisors, department heads, administrators, and authorized placement personnel. It displays information, collects input, and performs basic usability validation. All permissions, eligibility checks, calculations, and sensitive validation remain enforced by the backend.

### 4.1.3 Application Tier

Python, Django, and Django REST Framework expose versioned APIs and enforce the system's business rules. The application is organized into these modules:

| Module | Main responsibility |
|---|---|
| Authentication and access | Accounts, roles, permissions, and department-aware authorization |
| Profiles and academic structure | Student/staff profiles, departments, programmes, courses, curricula, and offerings |
| Academic records and progress | Registrations, assessments, results, and progress calculations |
| Prediction | Input validation, model execution, versioning, evaluation metadata, and result storage |
| Workload and planning | Credit summaries, schedule checks, and editable study plans |
| Advising and selection | Verified academic rules, advising records, placement policies, and advisory recommendations |
| Reporting and administration | Reports, notifications, configuration, and audit records |

Business rules should be implemented in reusable services, with serializers validating API data and permission checks protecting every operation. Transactions will protect related updates that must succeed or fail together.

### 4.1.4 Data Tier

Supabase provides the managed PostgreSQL database for user accounts, academic structures and records, advising, workload and study plans, placement policies, prediction metadata, notifications, and audit events. PostgreSQL keys, constraints, transactions, indexes, and queries will enforce data integrity. Django connects using server-side configuration stored in Render environment variables; privileged credentials must never appear in frontend code or the repository. Large model-development datasets may be governed separately from routine transactional records.

### 4.1.5 Prediction Component

Python and scikit-learn will support two distinct tasks:

- **Course-level prediction:** Estimate risk or likely outcome for an individual registered CS course.
- **Semester-level prediction:** Estimate semester performance, such as semester GPA or an approved performance category.

Each task requires a defined target, prediction time, inputs, model version, and separate evaluation. Only information available at the prediction time may be used. Stored predictions must identify their academic context and model version and remain separate from official grades. If authorized historical data are unavailable, test data may support technical demonstrations only; they cannot establish real-world predictive validity.

### 4.1.6 Main Request and Data Flows

A typical request follows this path: the user accesses React and authenticates; React sends an HTTPS request to Django; Django verifies identity and permissions; the relevant service retrieves or updates permitted Supabase records and applies approved rules; the API returns structured data for React to display.

Prediction requests additionally validate the task, model, input completeness, and prediction cut-off, then store the output separately from official results. Selection requests retrieve the applicable placement cycle and verified policy. Stage One is available to eligible participants in university-wide field selection; Stage Two is enabled only for students who selected Pre-Engineering and must choose an Engineering programme. Missing or unverified policy information prevents a definitive result.

### 4.1.7 Deployment Architecture

| Component | Platform | Responsibility |
|---|---|---|
| React frontend | Vercel | Build and serve the web application |
| Django REST API | Render | Run application and API services |
| Managed database | Supabase | Host PostgreSQL |
| Source repository | GitHub | Version control and deployment source |
| Prediction libraries | Render backend runtime | Execute approved prediction workflows |

**Figure 4.2: Planned deployment architecture**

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

The hosted services will use separate environment configuration, HTTPS, approved CORS/CSRF settings, and server-side secrets. React receives only a public API address; database credentials and Django secrets remain in backend environment variables.

### 4.1.8 State Chart Diagrams

The state charts describe the lifecycle of important system records and workflows. They represent proposed application states and transitions; academic registration rules, placement windows, and approval conditions will be configured from verified university procedures during implementation.

**Figure 4.3: Course registration lifecycle**

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Submitted: Student submits request
    Submitted --> UnderReview: Backend validates request
    UnderReview --> Registered: Authorized rules and capacity permit
    UnderReview --> Rejected: Validation or policy failure
    Rejected --> Draft: Student corrects and resubmits
    Registered --> Withdrawn: Approved withdrawal
    Registered --> Completed: Academic period closes and result is finalized
    Draft --> Cancelled: Student cancels
    Submitted --> Cancelled: Request withdrawn before decision
    Cancelled --> [*]
    Withdrawn --> [*]
    Completed --> [*]
```

A registration is not considered official merely because a student has submitted a request. The transition to Registered occurs only after the backend has checked the applicable academic rules and any required authorization.

**Figure 4.4: Prediction request lifecycle**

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

A completed prediction stores its task type, target definition, model version, prediction cut-off, execution time, and output. Failure or rejection must not create an official academic result.

**Figure 4.5: Study-plan item lifecycle**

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

The student owns and may edit the study plan. The lifecycle records progress and does not imply that the system can verify the actual completion of independent study activities.

**Figure 4.6: Placement evaluation and official decision lifecycle**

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

The chart deliberately separates a completed eligibility evaluation and advisory recommendation from an official placement decision. Only authorized university personnel may record the official decision. A system-generated recommendation cannot automatically approve or reject a student's placement.


## 4.2 Security Architecture and Deployment Plan

### 4.2.1 Authentication

Users must authenticate before accessing protected academic information or administrative functions. Django will manage application authentication. The design does not assume that Supabase Auth is enabled.

The authentication workflow will verify submitted credentials using Django's secure password-hashing facilities. Passwords must never be stored in plaintext or returned through API responses. Authentication responses should disclose only the information required by the frontend. Login attempts should be rate-limited or otherwise protected against repeated credential guessing where supported by the deployment environment.

For a React application communicating with a separate Django API domain, the final session or token mechanism must be configured carefully. A secure cookie-based or short-lived access-token design may be selected during implementation. If cookies are used across the Vercel and Render origins, Secure, HttpOnly, SameSite, CSRF, and allowed-origin settings must be configured and tested together. Long-lived sensitive tokens must not be stored in browser local storage. The chosen mechanism must be documented and consistently applied.

### 4.2.2 Authorization and Role Management

Role-based and department-aware authorization will be enforced by the Django backend. The principal roles identified in Chapter Three are Student, Lecturer/Instructor, Academic Advisor, Department Head, System Administrator, and Authorized University Placement Personnel.

| Role | Main permitted operations |
|---|---|
| Student | View own profile and academic records; request available predictions and guidance; manage own study plan; view own notifications |
| Lecturer / Instructor | Access authorized teaching-related course and student information; enter or manage permitted assessment information where approved |
| Academic Advisor | View permitted advisee information; record advising interactions; provide academic guidance |
| Department Head | Access authorized department-level summaries and reports; oversee permitted departmental academic information |
| System Administrator | Manage user accounts, roles, system configuration, and technical audit information; should not automatically receive unrestricted authority to alter academic decisions |
| Authorized Placement Personnel | Maintain approved placement cycles, fields, programme options, policy versions, eligibility criteria, and official placement decisions |

The backend must check permissions for every API operation and each requested record. A student must not be able to change an identifier in a request and retrieve another student's information. Department-level access must be limited to the departments and responsibilities assigned to the authenticated staff member. Administrative access should follow least privilege and separation of duties.

### 4.2.3 Data Protection

The system will apply the following controls:

- Use HTTPS for browser-to-frontend and frontend-to-backend communication.
- Use encrypted database connections with the required SSL configuration.
- Store database credentials and application secrets only in protected server-side environment configuration.
- Never expose a Supabase database password, privileged key, or backend secret in React code or public frontend environment variables.
- Validate and normalize data on the backend before storage.
- Use parameterized ORM operations and avoid unsafe construction of SQL queries.
- Limit returned fields to those required by the requesting role and screen.
- Avoid placing sensitive academic data, passwords, tokens, or database connection strings in application logs.
- Apply retention and access practices consistent with university approval and applicable research-ethics requirements.

Django authorization is the primary application access-control boundary. PostgreSQL grants and database roles should use least privilege. Supabase Row Level Security (RLS) may be added as defense in depth where the selected backend connection and user-context design can enforce and test the intended policies. RLS must not be assumed to protect queries automatically when the backend connects using a privileged role that bypasses policies. No privileged Supabase key may be sent to the browser.

### 4.2.4 Input Validation and Error Handling

All data received from the frontend must be validated by the backend. Validation includes required fields, data types, allowed values, date ranges, numeric bounds, relationships to existing records, and the authority of the requesting user. The frontend may provide immediate validation feedback, but backend validation remains mandatory.

Errors should be returned using consistent API response structures and appropriate HTTP status codes. Messages shown to users should explain what action can be taken without exposing stack traces, SQL statements, internal paths, credentials, or other implementation details. Failed operations must not be reported as successful.

### 4.2.5 Audit Logging

Important actions should create protected audit records. Examples include authentication events, role or permission changes, academic-record creation or modification, policy-version changes, eligibility evaluations, official placement-decision entry, prediction execution, and administrative configuration changes.

An audit record should identify the actor, action, affected record or resource, timestamp, and relevant non-sensitive context. Audit records should not store passwords, authentication tokens, or unnecessary copies of sensitive academic information. Ordinary users must not be able to modify or delete audit history.

### 4.2.6 Database Backup and Recovery

The project will use the backup and recovery capabilities available under the selected Supabase plan and configuration. Backup frequency, retention, point-in-time recovery availability, and restoration procedures must be checked against the actual subscription and service configuration rather than assumed. Before demonstration or production use, a database backup and restoration test should be performed where the service plan permits.

The project should retain controlled exports of essential schema and migration files in the source repository. Such exports must not contain real student records, credentials, or other confidential data. Recovery procedures should document how to restore the database and reconnect the Render backend using the protected connection configuration.

### 4.2.7 Deployment and Environment Configuration

The deployment plan separates development, testing, and production or demonstration environments.

| Environment | Purpose | Configuration |
|---|---|---|
| Development | Feature development | Local React/Django setup and isolated development database |
| Testing / Staging | Integration, security, and acceptance testing | Separate configuration and non-production data |
| Production / Demonstration | Hosted access for authorized evaluation | Vercel frontend, Render backend, approved Supabase database |

The deployment sequence is to configure Supabase and database roles, apply reviewed Django migrations, configure Render environment variables and security settings, deploy and verify the API, configure the frontend API address, deploy to Vercel, and test authentication, permissions, database operations, backups, and key workflows. Any production or institutional use requires the relevant approval.

#### Source Control, Continuous Integration, and Deployment Workflow

GitHub will be the source repository. The intended workflow is to develop features on branches, review changes through pull requests, and run frontend build checks and backend tests before merging. Vercel and Render may deploy from configured repository branches after their integrations are enabled.

Database migrations must be reviewed and applied to the intended environment before dependent application code is deployed. Staging or demonstration releases should be checked for API availability, authentication, CORS/CSRF configuration, database connectivity, and key workflows. A failed application release should be rolled back to the last working version; database recovery must be handled separately when a migration has changed persistent data.

The initial deployment uses the hosting platforms' native build and runtime services. Docker, other containerization, and self-managed Nginx or Apache are not part of the current plan. HTTPS termination and public web serving are expected from the selected platforms. Secrets and database credentials remain in server-side environment variables, never in source code or browser-exposed frontend configuration.

## 4.3 Class Modeling

### 4.3.1 Class Model Overview

The class model represents the principal objects required to implement the system. It is derived from the requirements and the logical class model presented in Chapter Three. The design groups classes into user management, academic structure, academic records, prediction, advising and planning, selection guidance, and administration.

The model is intended to show the principal classes and relationships, not every field required by the final implementation. Database identifiers, audit fields, validation properties, and framework-specific classes may be added during coding without changing the responsibilities represented here.

### 4.3.2 Main Class Responsibilities

The principal classes are grouped by responsibility below. Their attributes, operations, visibility, and relationships are shown in Figure 4.7.

| Class group | Classes | Responsibility |
|---|---|---|
| Identity and access | User, Role, UserRole, Student, Staff | Accounts, roles, and user profiles |
| Academic structure | Department, Programme, AcademicPeriod, Course, CurriculumVersion, CurriculumCourse, Prerequisite, CourseOffering | Departments, programmes, courses, curricula, and offerings |
| Academic records | Registration, Assessment, AssessmentResult | Registrations and recorded results |
| Prediction | PredictionModel, ModelVersion, PredictionRun, PredictionResult | Prediction tasks, versions, executions, and outputs |
| Workload and advising | WorkloadRecord, StudyPlan, StudyPlanItem, AdvisingSession, AdvisingRecommendation | Workload summaries, plans, and advising |
| Placement guidance | PlacementCycle, AcademicField, EngineeringProgrammeOption, EligibilityPolicy, PolicyVersion, StudentPreference, EligibilityEvaluation, PlacementRecommendation, PlacementDecision | Versioned selection guidance and separate official decisions |
| Administration | Notification, AuditLog | User notifications and audit history |

### 4.3.3 Class Relationships

The class model represents the following principal relationships:

- **Identity:** User specializes into Student or Staff profiles and receives roles through UserRole.
- **Academic structure:** Departments contain programmes; programmes have curriculum versions; curriculum-course records associate reusable courses with requirements; offerings connect courses to academic periods.
- **Academic records:** Students register in course offerings; offerings define assessments; assessment results link registrations to assessments.
- **Prediction and support:** Prediction models have versions and runs; students may have workload records, study plans, advising sessions, and notifications; study plans contain tasks.
- **Selection guidance:** Placement cycles provide fields and Engineering options; versioned policies govern evaluations; students submit preferences; evaluations may produce advisory recommendations.
- **Official decisions:** Placement decisions are separate records entered by authorized personnel and are not automatically created by recommendations.

**Figure 4.7: Main object-oriented class model**

```mermaid
classDiagram
    class User {
      -UUID userId
      -string passwordHash
      +string username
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
      +string academicStatus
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
    class Course {
      +UUID courseId
      +string courseCode
      +string courseTitle
      +decimal creditHours
      +checkPrerequisites(student) bool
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
    class AcademicPeriod {
      +UUID academicPeriodId
      +string academicYear
      +string semester
      +isOpen(date) bool
    }
    class CourseOffering {
      +UUID offeringId
      +string section
      +checkCapacity() bool
    }
    class Registration {
      +UUID registrationId
      +string status
      +submit() void
      +validateRules() bool
      +withdraw(reason) void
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
      +isApprovedForUse() bool
    }
    class PredictionRun {
      +UUID predictionRunId
      +datetime predictionTime
      +string status
      +validateInputs() bool
      +execute() PredictionResult
    }
    class PredictionResult {
      +UUID predictionResultId
      +string predictedCategory
      +decimal predictedValue
      +string explanationSummary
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
      +markCompleted() void
      +defer(newDate) void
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
      +string verificationStatus
      +isVerifiedFor(cycle) bool
    }
    class StudentPreference {
      +UUID preferenceId
      +int preferenceRank
      +submit() void
    }
    class EligibilityEvaluation {
      +UUID evaluationId
      +string evaluationStatus
      +evaluate(policy,student) Result
    }
    class PlacementRecommendation {
      +UUID recommendationId
      +string explanation
      +generateFrom(evaluation) void
    }
    class PlacementDecision {
      +UUID decisionId
      +string decisionStatus
      +recordOfficialDecision(actor) void
    }
    class Notification {
      +UUID notificationId
      +string title
      +datetime createdAt
      +markRead() void
    }
    class AuditLog {
      +UUID auditLogId
      +string action
      +datetime occurredAt
      +recordEvent(actor,action) void
    }

    User <|-- Student
    User <|-- Staff
    User "1" *-- "0..*" UserRole : role assignments
    Role "1" -- "0..*" UserRole : assigned role
    Department "1" o-- "0..*" Programme : contains
    Department "1" o-- "0..*" Staff : employs
    Programme "1" *-- "1..*" CurriculumVersion : versions
    CurriculumVersion "1" *-- "1..*" CurriculumCourse : requirements
    Course "1" -- "0..*" CurriculumCourse : curriculum entry
    AcademicPeriod "1" -- "0..*" CourseOffering : period
    Course "1" -- "0..*" CourseOffering : offered course
    Student "1" -- "0..*" Registration : registers
    CourseOffering "1" -- "0..*" Registration : receives
    CourseOffering "1" *-- "1..*" Assessment : defines
    Registration "1" -- "0..*" AssessmentResult : earns
    Assessment "1" -- "0..*" AssessmentResult : assesses
    PredictionModel "1" *-- "1..*" ModelVersion : versions
    ModelVersion "1" -- "0..*" PredictionRun : executes
    PredictionRun "1" *-- "1..*" PredictionResult : produces
    Student "1" *-- "0..*" StudyPlan : owns
    StudyPlan "1" *-- "1..*" StudyPlanItem : contains
    Student "1" -- "0..*" AdvisingSession : attends
    AdvisingSession "1" o-- "0..*" AdvisingRecommendation : records
    PlacementCycle "1" o-- "1..*" AcademicField : offers
    PlacementCycle "1" o-- "0..*" EngineeringProgrammeOption : offers
    EligibilityPolicy "1" *-- "1..*" PolicyVersion : versions
    PlacementCycle "1" -- "1..*" PolicyVersion : applies
    Student "1" -- "0..*" StudentPreference : submits
    PolicyVersion "1" -- "0..*" EligibilityEvaluation : governs
    Student "1" -- "0..*" EligibilityEvaluation : evaluated
    EligibilityEvaluation "1" *-- "0..*" PlacementRecommendation : generates
    EligibilityEvaluation "1" --> "0..1" PlacementDecision : may lead to
    User "1" -- "0..*" Notification : receives
    User "1" -- "0..*" AuditLog : actor
```

### 4.3.4 Separation of Academic, Advisory, and Official Data

The system must preserve the distinction between three types of information:

1. **Official academic records:** course registrations, assessment results, grades, academic periods, and approved curriculum information. These records are entered or imported through authorized processes.
2. **System-generated analytical information:** course-level risk estimates, semester-level performance estimates, workload summaries, and analytical indicators. These are derived outputs and must be identifiable as such.
3. **Advisory and official placement information:** system recommendations and academic advising suggestions are advisory. Official placement decisions remain separate records created only by authorized institutional personnel.

This separation prevents a predicted grade or advisory recommendation from being mistaken for an official university record.

## 4.4 Database Design / Persistent Storage Design

### 4.4.1 Database Platform and Design Approach

The system will use **Supabase managed PostgreSQL** as its persistent relational database. The logical design is relational and follows normalization principles. Tables are organized around distinct entities, with primary keys identifying records and foreign keys enforcing relationships. Repeated or multi-valued information is represented through related tables rather than duplicated in a single field.

The database will use UUID primary keys for most application entities to provide stable identifiers across services and environments. Institutional identifiers such as student number, course code, and staff number will be stored as unique business identifiers where their uniqueness is confirmed. Numeric values such as marks, credit hours, and GPA will use suitable decimal types rather than floating-point types where exact decimal representation is required. Dates and timestamps will use PostgreSQL date and timestamp types, with timestamps stored consistently and displayed in the appropriate local time zone.

The database design must support historical records. Curriculum versions, placement policy versions, course attempts, model versions, prediction runs, and placement evaluations must not be overwritten in ways that erase the context under which they were created.

### 4.4.2 Entity Groups

| Entity group | Principal tables | Purpose |
|---|---|---|
| Identity and access | User, Role, UserRole, Student, Staff | Accounts, role assignments, and profile records |
| Academic structure | Department, Programme, AcademicPeriod, Course, CurriculumVersion, CurriculumCourse, Prerequisite, CourseOffering | Institutional academic organization and curriculum |
| Academic records | Registration, Assessment, AssessmentResult | Course registrations and recorded academic outcomes |
| Prediction | PredictionModel, ModelVersion, PredictionRun, PredictionResult | Model definitions, versions, executions, and estimates |
| Workload and planning | WorkloadRecord, TimetableEvent, StudyPlan, StudyPlanItem | Workload summaries and student study plans |
| Advising | AdvisingSession, AdvisingRecommendation | Advising history and recommendations |
| Selection guidance | PlacementCycle, AcademicField, EngineeringProgrammeOption, EligibilityPolicy, PolicyVersion, StudentPreference, EligibilityEvaluation, PlacementRecommendation, PlacementDecision | Two-stage selection guidance and official decision traceability |
| Administration | Notification, AuditLog, SystemConfiguration | System messages, audit history, and controlled configuration |

### 4.4.3 Entity Relationship Diagram

**Figure 4.8: Conceptual entity relationship diagram**

```mermaid
erDiagram
    USER {
      uuid user_id PK
      varchar username UK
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
    ACADEMIC_PERIOD {
      uuid academic_period_id PK
      varchar academic_year
      varchar semester
      date start_date
      date end_date
    }
    COURSE {
      uuid course_id PK
      varchar course_code
      varchar course_title
      numeric credit_hours
      varchar status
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
    PREREQUISITE {
      uuid prerequisite_id PK
      uuid course_id FK
      uuid prerequisite_course_id FK
      varchar prerequisite_type
    }
    COURSE_OFFERING {
      uuid offering_id PK
      uuid course_id FK
      uuid academic_period_id FK
      uuid instructor_staff_id FK
      varchar section
    }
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
      text evaluation_summary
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
      text explanation_summary
    }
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
      varchar title
      date planned_start
      date planned_end
      varchar completion_status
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
    STUDENT_PREFERENCE {
      uuid preference_id PK
      uuid student_id FK
      uuid placement_cycle_id FK
      uuid field_id FK
      uuid engineering_option_id FK
      int preference_rank
    }
    ELIGIBILITY_EVALUATION {
      uuid evaluation_id PK
      uuid student_id FK
      uuid placement_cycle_id FK
      uuid policy_version_id FK
      varchar stage
      varchar evaluation_status
    }
    PLACEMENT_RECOMMENDATION {
      uuid recommendation_id PK
      uuid evaluation_id FK
      uuid field_id FK
      uuid engineering_option_id FK
      text explanation
    }
    PLACEMENT_DECISION {
      uuid decision_id PK
      uuid evaluation_id FK
      uuid decided_by FK
      uuid field_id FK
      uuid engineering_option_id FK
      varchar decision_status
    }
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

    USER ||--o| STUDENT : profile
    USER ||--o| STAFF : profile
    USER ||--o{ USER_ROLE : assigned
    ROLE ||--o{ USER_ROLE : grants
    DEPARTMENT ||--o{ STAFF : employs
    DEPARTMENT ||--o{ PROGRAMME : contains
    PROGRAMME ||--o{ CURRICULUM_VERSION : defines
    CURRICULUM_VERSION ||--o{ CURRICULUM_COURSE : includes
    COURSE ||--o{ CURRICULUM_COURSE : appears_in
    COURSE ||--o{ PREREQUISITE : has
    ACADEMIC_PERIOD ||--o{ COURSE_OFFERING : schedules
    COURSE ||--o{ COURSE_OFFERING : offered_as
    STAFF o|--o{ COURSE_OFFERING : teaches
    STUDENT ||--o{ REGISTRATION : makes
    COURSE_OFFERING ||--o{ REGISTRATION : receives
    COURSE_OFFERING ||--o{ ASSESSMENT : defines
    REGISTRATION ||--o{ ASSESSMENT_RESULT : earns
    ASSESSMENT ||--o{ ASSESSMENT_RESULT : records
    PREDICTION_MODEL ||--o{ MODEL_VERSION : versions
    MODEL_VERSION ||--o{ PREDICTION_RUN : executes
    STUDENT ||--o{ PREDICTION_RUN : requests
    PREDICTION_RUN ||--|{ PREDICTION_RESULT : produces
    STUDENT ||--o{ WORKLOAD_RECORD : has
    ACADEMIC_PERIOD ||--o{ WORKLOAD_RECORD : summarizes
    COURSE_OFFERING ||--o{ TIMETABLE_EVENT : schedules
    STUDENT ||--o{ STUDY_PLAN : owns
    STUDY_PLAN ||--|{ STUDY_PLAN_ITEM : contains
    STUDENT ||--o{ ADVISING_SESSION : attends
    ADVISING_SESSION o|--o{ ADVISING_RECOMMENDATION : records
    PLACEMENT_CYCLE ||--o{ ACADEMIC_FIELD : offers
    PLACEMENT_CYCLE ||--o{ ENGINEERING_PROGRAMME_OPTION : offers
    ELIGIBILITY_POLICY ||--|{ POLICY_VERSION : versions
    PLACEMENT_CYCLE ||--o{ POLICY_VERSION : applies
    STUDENT ||--o{ STUDENT_PREFERENCE : submits
    PLACEMENT_CYCLE ||--o{ STUDENT_PREFERENCE : receives
    ACADEMIC_FIELD o|--o{ STUDENT_PREFERENCE : selected_field
    ENGINEERING_PROGRAMME_OPTION o|--o{ STUDENT_PREFERENCE : selected_programme
    POLICY_VERSION ||--o{ ELIGIBILITY_EVALUATION : governs
    STUDENT ||--o{ ELIGIBILITY_EVALUATION : receives
    ELIGIBILITY_EVALUATION ||--o{ PLACEMENT_RECOMMENDATION : generates
    ELIGIBILITY_EVALUATION ||--o| PLACEMENT_DECISION : may_result_in
    USER ||--o{ NOTIFICATION : receives
    USER o|--o{ AUDIT_LOG : performs
    USER ||--o{ SYSTEM_CONFIGURATION : updates
```
The ERD identifies primary keys (PK), foreign keys (FK), and unique business identifiers (UK) in the entity attributes. Relationship symbols show cardinality, including optional one-to-one, one-to-many, and optional relationships. The placement option references use separate nullable foreign keys for an AcademicField or EngineeringProgrammeOption. PostgreSQL check constraints must enforce that exactly one option reference is populated and that it matches the stage being evaluated. The detailed physical schema will be finalized against approved university data definitions and placement rules.

### 4.4.4 Relational Schema

The following schema summary identifies the principal tables and their key relationships. It is a design specification rather than executable SQL; exact column lengths, nullability, database roles, indexes, and migration details will be finalized during implementation.

| Table | Primary key | Important foreign keys and attributes |
|---|---|---|
| User | user_id | username, email, password_hash, account_status, created_at |
| Role | role_id | role_name, description |
| UserRole | user_role_id | user_id → User, role_id → Role, assigned_by, assigned_at |
| Student | student_id | user_id → User, student_number, admission_year, academic_status |
| Staff | staff_id | user_id → User, department_id → Department, staff_number, staff_type |
| Department | department_id | department_code, department_name |
| Programme | programme_id | department_id → Department, programme_code, programme_name |
| AcademicPeriod | academic_period_id | academic_year, semester, start_date, end_date, status |
| Course | course_id | course_code, course_title, credit_hours, description, status |
| CurriculumVersion | curriculum_version_id | programme_id → Programme, version_name, effective_from, effective_to |
| CurriculumCourse | curriculum_course_id | curriculum_version_id → CurriculumVersion, course_id → Course, requirement_type, recommended_year, recommended_semester |
| Prerequisite | prerequisite_id | course_id → Course, prerequisite_course_id → Course, prerequisite_type |
| CourseOffering | offering_id | course_id → Course, academic_period_id → AcademicPeriod, section, instructor_staff_id → Staff (nullable) |
| Registration | registration_id | student_id → Student, offering_id → CourseOffering, registration_status, attempt_number, registered_at |
| Assessment | assessment_id | offering_id → CourseOffering, title, assessment_type, weight, due_date |
| AssessmentResult | assessment_result_id | assessment_id → Assessment, registration_id → Registration, score, recorded_by → Staff, recorded_at |
| PredictionModel | prediction_model_id | task_type, target_definition, description, status |
| ModelVersion | model_version_id | prediction_model_id → PredictionModel, version_label, training_data_reference, evaluation_summary (JSONB), created_at |
| PredictionRun | prediction_run_id | model_version_id → ModelVersion, student_id → Student, academic_period_id → AcademicPeriod, registration_id → Registration (nullable), prediction_time, executed_at |
| PredictionResult | prediction_result_id | prediction_run_id → PredictionRun, predicted_value, predicted_category, confidence_or_probability (nullable), explanation_summary |
| WorkloadRecord | workload_record_id | student_id → Student, academic_period_id → AcademicPeriod, total_credits, scheduled_hours, calculation_date |
| TimetableEvent | timetable_event_id | offering_id → CourseOffering, event_type, start_datetime, end_datetime, location |
| StudyPlan | study_plan_id | student_id → Student, academic_period_id → AcademicPeriod, title, status, created_at |
| StudyPlanItem | study_plan_item_id | study_plan_id → StudyPlan, title, description, planned_start, planned_end, completion_status |
| AdvisingSession | advising_session_id | student_id → Student, advisor_staff_id → Staff, session_datetime, summary |
| AdvisingRecommendation | advising_recommendation_id | advising_session_id → AdvisingSession (nullable), student_id → Student, recommendation_text, recommendation_type, created_at |
| PlacementCycle | placement_cycle_id | cycle_name, academic_year, status, stage_one_start, stage_one_end, stage_two_start, stage_two_end |
| AcademicField | field_id | placement_cycle_id → PlacementCycle, field_code, field_name, description, is_active |
| EngineeringProgrammeOption | engineering_option_id | placement_cycle_id → PlacementCycle, programme_code, programme_name, description, is_active |
| EligibilityPolicy | eligibility_policy_id | policy_name, stage, description, approval_reference |
| PolicyVersion | policy_version_id | eligibility_policy_id → EligibilityPolicy, placement_cycle_id → PlacementCycle, version_number, effective_from, effective_to, verification_status, policy_document_reference |
| StudentPreference | preference_id | student_id → Student, placement_cycle_id → PlacementCycle, stage, selected_option_type, selected_option_id (resolved through a typed relation or separate option-reference tables), preference_rank, submitted_at |
| EligibilityEvaluation | evaluation_id | student_id → Student, placement_cycle_id → PlacementCycle, policy_version_id → PolicyVersion, stage, evaluation_status, criteria_snapshot, evaluated_at |
| PlacementRecommendation | recommendation_id | evaluation_id → EligibilityEvaluation, recommended_option_type, recommended_option_id (resolved through a typed relation or separate option-reference tables), explanation, created_at |
| PlacementDecision | decision_id | evaluation_id → EligibilityEvaluation, decided_by → User, selected_option_type, selected_option_id (resolved through a typed relation or separate option-reference tables), decision_status, decision_date, official_reference |
| Notification | notification_id | user_id → User, title, message, notification_type, read_at, created_at |
| AuditLog | audit_log_id | actor_user_id → User (nullable for system events), action, resource_type, resource_id, occurred_at, context_summary |
| SystemConfiguration | configuration_id | configuration_key, configuration_value, updated_by → User, updated_at |

For polymorphic option references in StudentPreference, PlacementRecommendation, and PlacementDecision, the final physical schema should avoid unenforced generic foreign keys. A preferred implementation is to use separate nullable foreign-key columns for AcademicField and EngineeringProgrammeOption with a database check constraint ensuring exactly the appropriate option column is populated for the selected stage and option type. An alternative is a shared PlacementOption supertype table referenced by both option categories. The implementation will choose one consistent approach and enforce referential integrity in PostgreSQL.

### 4.4.5 Normalization and Integrity Rules

The database will be designed to reduce duplication and update anomalies. The principal normalization decisions are:

- **First Normal Form (1NF):** Store one value per field and represent repeated registrations, assessments, preferences, and study-plan tasks as separate records.
- **Second Normal Form (2NF):** Ensure non-key attributes depend on the complete key. Junction records such as CurriculumCourse and UserRole represent relationships explicitly.
- **Third Normal Form (3NF):** Store department, programme, course, role, and policy descriptions in their own tables rather than repeating descriptive values in transactional records.

The following integrity rules are required:

1. Student numbers, staff numbers, usernames, and course codes must be unique within their confirmed institutional scope.
2. A registration must refer to an existing student and course offering.
3. An assessment result must refer to an assessment belonging to the same course offering as the registration. This consistency must be enforced through application validation and, where practical, database constraints or composite foreign keys.
4. Assessment weights must be greater than zero and their combined total for a course offering must follow the approved assessment scheme.
5. Scores must be within the approved range for the assessment.
6. Course credit hours must be positive and use an appropriate precision.
7. Curriculum effective dates and policy effective dates must be valid and non-contradictory.
8. A Stage Two evaluation must not be created for a student who is not recorded as having selected Pre-Engineering and who is not required to choose an Engineering programme.
9. A definitive selection evaluation must reference a verified policy version applicable to the student's placement cycle.
10. Placement recommendations and official placement decisions must be stored separately.
11. Prediction records must reference a model version and a defined prediction task.
12. Historical academic attempts, prediction runs, and policy evaluations must not be silently overwritten.

### 4.4.6 Indexing and Query Design

Indexes will be added to columns frequently used for joins, filtering, authorization checks, and reporting. Candidate indexes include:

- User.username and User.email (unique indexes where appropriate).
- Student.student_number (unique).
- Staff.staff_number (unique).
- Course.course_code (unique within its approved scope).
- Registration.student_id, Registration.offering_id, and Registration.registration_status.
- CourseOffering.academic_period_id and CourseOffering.course_id.
- AssessmentResult.registration_id and AssessmentResult.assessment_id.
- PredictionRun.student_id, PredictionRun.academic_period_id, and PredictionRun.executed_at.
- EligibilityEvaluation.student_id, EligibilityEvaluation.placement_cycle_id, and EligibilityEvaluation.policy_version_id.
- Notification.user_id and Notification.read_at.
- AuditLog.actor_user_id and AuditLog.occurred_at.

Indexes should be added based on actual query patterns and tested with representative data. Excessive indexes should be avoided because they increase storage and can slow inserts and updates.

### 4.4.7 Data Dictionary Conventions

The relational data dictionary below specifies each principal field, PostgreSQL type, key or validation constraint, and purpose. UUIDs are used for internal identifiers; institutional identifiers remain unique business keys where confirmed. Numeric academic values use suitable decimal types, while dates and timestamps use PostgreSQL date/time types. Final lengths and rules must be checked against approved university data.

### 4.4.8 Relational Data Dictionary

The following logical data dictionary expands the schema summary by listing the proposed fields, PostgreSQL data types, key or validation constraints, and their purposes. UUID identifiers are generated by the application or database. Fields marked NOT NULL are required for a valid record. `TIMESTAMPTZ` values are stored as timezone-aware timestamps. The exact length of institutional codes and the permitted values for status fields must be confirmed against approved university definitions before migrations are finalized.

| Table | Field | PostgreSQL type | Key / constraint | Description |
|---|---|---|---|---|
| User | user_id | UUID | PK | Internal account identifier |
| User | username | VARCHAR(80) | UNIQUE, NOT NULL | Login username |
| User | email | VARCHAR(254) | UNIQUE, NOT NULL | Account email |
| User | password_hash | VARCHAR(255) | NOT NULL | Django-generated password hash |
| User | account_status | VARCHAR(20) | NOT NULL, CHECK | Active, inactive, or locked account state |
| User | created_at, updated_at | TIMESTAMPTZ | NOT NULL | Account creation and last update |
| Role | role_id | UUID | PK | Role identifier |
| Role | role_name | VARCHAR(60) | UNIQUE, NOT NULL | Defined application role |
| Role | description | TEXT | NULL | Role purpose |
| UserRole | user_role_id | UUID | PK | Role assignment identifier |
| UserRole | user_id, role_id | UUID | FK, NOT NULL | Assigned user and role |
| UserRole | assigned_by | UUID | FK User, NULL | Account responsible for assignment |
| UserRole | assigned_at | TIMESTAMPTZ | NOT NULL | Assignment timestamp |
| Student | student_id | UUID | PK | Student profile identifier |
| Student | user_id | UUID | FK User, UNIQUE, NOT NULL | Linked account |
| Student | student_number | VARCHAR(40) | UNIQUE, NOT NULL | Institutional student number |
| Student | admission_year | SMALLINT | NOT NULL | Admission year |
| Student | academic_status | VARCHAR(30) | NOT NULL | Verified academic standing |
| Staff | staff_id | UUID | PK | Staff profile identifier |
| Staff | user_id | UUID | FK User, UNIQUE, NOT NULL | Linked account |
| Staff | department_id | UUID | FK Department, NULL | Assigned department |
| Staff | staff_number | VARCHAR(40) | UNIQUE, NOT NULL | Institutional staff number |
| Staff | staff_type | VARCHAR(40) | NOT NULL | Staff category |
| Department | department_id | UUID | PK | Department identifier |
| Department | department_code | VARCHAR(20) | UNIQUE, NOT NULL | Department code, e.g. CS, IT, IS |
| Department | department_name | VARCHAR(120) | NOT NULL | Department name |
| Programme | programme_id | UUID | PK | Programme identifier |
| Programme | department_id | UUID | FK Department, NOT NULL | Owning department for the academic programme |
| Programme | programme_code | VARCHAR(30) | NOT NULL | Programme code |
| Programme | programme_name | VARCHAR(160) | NOT NULL | Programme name |
| AcademicPeriod | academic_period_id | UUID | PK | Academic-period identifier |
| AcademicPeriod | academic_year | VARCHAR(20) | NOT NULL | Official academic-year label |
| AcademicPeriod | semester | VARCHAR(30) | NOT NULL | Official semester label |
| AcademicPeriod | start_date, end_date | DATE | NOT NULL, CHECK | Period boundaries; end must not precede start |
| AcademicPeriod | status | VARCHAR(20) | NOT NULL | Planned, open, or closed state |
| Course | course_id | UUID | PK | Course identifier |
| Course | course_code | VARCHAR(30) | NOT NULL | Official course code |
| Course | course_title | VARCHAR(180) | NOT NULL | Course title |
| Course | credit_hours | NUMERIC(4,1) | CHECK > 0 | Approved course credit value |
| Course | description | TEXT | NULL | Course description |
| Course | status | VARCHAR(20) | NOT NULL | Course availability state |
| CurriculumVersion | curriculum_version_id | UUID | PK | Curriculum version identifier |
| CurriculumVersion | programme_id | UUID | FK Programme, NOT NULL | Programme using the curriculum |
| CurriculumVersion | version_name | VARCHAR(80) | NOT NULL | Curriculum label |
| CurriculumVersion | effective_from, effective_to | DATE | NOT NULL / NULL | Validity period |
| CurriculumCourse | curriculum_course_id | UUID | PK | Curriculum-course row |
| CurriculumCourse | curriculum_version_id | UUID | FK CurriculumVersion, NOT NULL | Parent curriculum |
| CurriculumCourse | course_id | UUID | FK Course, NOT NULL | Included course |
| CurriculumCourse | requirement_type | VARCHAR(30) | NOT NULL | Core, elective, or approved requirement type |
| CurriculumCourse | recommended_year, recommended_semester | SMALLINT | NULL | Recommended study position |
| Prerequisite | prerequisite_id | UUID | PK | Prerequisite relationship identifier |
| Prerequisite | course_id | UUID | FK Course, NOT NULL | Course requiring a prerequisite |
| Prerequisite | prerequisite_course_id | UUID | FK Course, NOT NULL | Required prior course |
| Prerequisite | prerequisite_type | VARCHAR(30) | NOT NULL | Verified prerequisite rule |
| CourseOffering | offering_id | UUID | PK | Course-offering identifier |
| CourseOffering | course_id | UUID | FK Course, NOT NULL | Offered course |
| CourseOffering | academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Offering period |
| CourseOffering | instructor_staff_id | UUID | FK Staff, NULL | Assigned instructor where available |
| CourseOffering | section | VARCHAR(30) | NOT NULL | Section identifier |
| Registration | registration_id | UUID | PK | Registration identifier |
| Registration | student_id | UUID | FK Student, NOT NULL | Registered student |
| Registration | offering_id | UUID | FK CourseOffering, NOT NULL | Selected course offering |
| Registration | registration_status | VARCHAR(25) | NOT NULL | Registration lifecycle state |
| Registration | attempt_number | SMALLINT | NOT NULL, CHECK > 0 | Attempt sequence |
| Registration | registered_at | TIMESTAMPTZ | NOT NULL | Submission or confirmation timestamp |
| Assessment | assessment_id | UUID | PK | Assessment identifier |
| Assessment | offering_id | UUID | FK CourseOffering, NOT NULL | Course offering defining the assessment |
| Assessment | title | VARCHAR(120) | NOT NULL | Assessment title |
| Assessment | assessment_type | VARCHAR(40) | NOT NULL | Assessment category |
| Assessment | weight | NUMERIC(5,2) | CHECK > 0 | Assessment contribution |
| Assessment | due_date | DATE | NULL | Due date, if applicable |
| AssessmentResult | assessment_result_id | UUID | PK | Recorded result identifier |
| AssessmentResult | assessment_id | UUID | FK Assessment, NOT NULL | Assessment being graded |
| AssessmentResult | registration_id | UUID | FK Registration, NOT NULL | Student course registration |
| AssessmentResult | score | NUMERIC(6,2) | CHECK within approved range | Official recorded score |
| AssessmentResult | recorded_by | UUID | FK Staff, NULL | Authorized staff member recording the score |
| AssessmentResult | recorded_at | TIMESTAMPTZ | NOT NULL | Result recording time |
| PredictionModel | prediction_model_id | UUID | PK | Prediction task/model identifier |
| PredictionModel | task_type | VARCHAR(40) | NOT NULL | Course-risk or semester-performance task |
| PredictionModel | target_definition | TEXT | NOT NULL | Exact prediction target |
| PredictionModel | description | TEXT | NULL | Model purpose and scope |
| PredictionModel | status | VARCHAR(20) | NOT NULL | Model availability state |
| ModelVersion | model_version_id | UUID | PK | Trained model version identifier |
| ModelVersion | prediction_model_id | UUID | FK PredictionModel, NOT NULL | Parent prediction task |
| ModelVersion | version_label | VARCHAR(40) | NOT NULL | Version label |
| ModelVersion | training_data_reference | TEXT | NULL | Governed reference to training dataset |
| ModelVersion | evaluation_summary | JSONB | NULL | Evaluation metrics and validation summary |
| ModelVersion | created_at | TIMESTAMPTZ | NOT NULL | Version creation timestamp |
| PredictionRun | prediction_run_id | UUID | PK | Prediction execution identifier |
| PredictionRun | model_version_id | UUID | FK ModelVersion, NOT NULL | Model version used |
| PredictionRun | student_id | UUID | FK Student, NOT NULL | Student subject of prediction |
| PredictionRun | academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Relevant academic period |
| PredictionRun | registration_id | UUID | FK Registration, NULL | Required for course-level prediction |
| PredictionRun | prediction_time | TIMESTAMPTZ | NOT NULL | Information cut-off for leakage prevention |
| PredictionRun | executed_at | TIMESTAMPTZ | NULL | Actual execution timestamp |
| PredictionRun | status | VARCHAR(20) | NOT NULL | Requested, running, completed, failed, or rejected |
| PredictionResult | prediction_result_id | UUID | PK | Prediction output identifier |
| PredictionResult | prediction_run_id | UUID | FK PredictionRun, NOT NULL | Parent prediction run |
| PredictionResult | predicted_value | NUMERIC(10,4) | NULL | Numeric estimate where target is numeric |
| PredictionResult | predicted_category | VARCHAR(60) | NULL | Categorical estimate where target is categorical |
| PredictionResult | confidence_or_probability | NUMERIC(6,5) | NULL, CHECK 0–1 | Calibrated probability/confidence only where supported |
| PredictionResult | explanation_summary | TEXT | NULL | Human-readable explanation |
| WorkloadRecord | workload_record_id | UUID | PK | Workload summary identifier |
| WorkloadRecord | student_id | UUID | FK Student, NOT NULL | Student concerned |
| WorkloadRecord | academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Period summarized |
| WorkloadRecord | total_credits | NUMERIC(5,1) | NOT NULL, CHECK >= 0 | Registered credit total |
| WorkloadRecord | scheduled_hours | NUMERIC(6,2) | NULL, CHECK >= 0 | Derived timetable hours when data exist |
| WorkloadRecord | calculation_date | TIMESTAMPTZ | NOT NULL | Summary calculation time |
| TimetableEvent | timetable_event_id | UUID | PK | Timetable event identifier |
| TimetableEvent | offering_id | UUID | FK CourseOffering, NOT NULL | Related course offering |
| TimetableEvent | event_type | VARCHAR(30) | NOT NULL | Lecture, lab, tutorial, or approved type |
| TimetableEvent | start_datetime, end_datetime | TIMESTAMPTZ | NOT NULL, CHECK | Event boundaries |
| TimetableEvent | location | VARCHAR(120) | NULL | Room or location |
| StudyPlan | study_plan_id | UUID | PK | Study plan identifier |
| StudyPlan | student_id | UUID | FK Student, NOT NULL | Plan owner |
| StudyPlan | academic_period_id | UUID | FK AcademicPeriod, NOT NULL | Relevant period |
| StudyPlan | title | VARCHAR(140) | NOT NULL | Plan title |
| StudyPlan | status | VARCHAR(25) | NOT NULL | Active, archived, or completed state |
| StudyPlan | created_at | TIMESTAMPTZ | NOT NULL | Creation time |
| StudyPlanItem | study_plan_item_id | UUID | PK | Plan task identifier |
| StudyPlanItem | study_plan_id | UUID | FK StudyPlan, NOT NULL | Parent plan |
| StudyPlanItem | title | VARCHAR(160) | NOT NULL | Task title |
| StudyPlanItem | description | TEXT | NULL | Task details |
| StudyPlanItem | planned_start, planned_end | DATE | NULL | Planned task dates |
| StudyPlanItem | completion_status | VARCHAR(25) | NOT NULL | Not started, in progress, deferred, completed, or cancelled |
| AdvisingSession | advising_session_id | UUID | PK | Advising interaction identifier |
| AdvisingSession | student_id | UUID | FK Student, NOT NULL | Student advised |
| AdvisingSession | advisor_staff_id | UUID | FK Staff, NOT NULL | Advisor |
| AdvisingSession | session_datetime | TIMESTAMPTZ | NOT NULL | Session time |
| AdvisingSession | summary | TEXT | NULL | Session summary |
| AdvisingRecommendation | advising_recommendation_id | UUID | PK | Advice identifier |
| AdvisingRecommendation | advising_session_id | UUID | FK AdvisingSession, NULL | Related session if recorded during one |
| AdvisingRecommendation | student_id | UUID | FK Student, NOT NULL | Student receiving advice |
| AdvisingRecommendation | recommendation_text | TEXT | NOT NULL | Recommendation details |
| AdvisingRecommendation | recommendation_type | VARCHAR(40) | NOT NULL | Advice category |
| AdvisingRecommendation | created_at | TIMESTAMPTZ | NOT NULL | Creation time |
| PlacementCycle | placement_cycle_id | UUID | PK | Placement cycle identifier |
| PlacementCycle | cycle_name | VARCHAR(120) | NOT NULL | Cycle label |
| PlacementCycle | academic_year | VARCHAR(20) | NOT NULL | Applicable academic year |
| PlacementCycle | status | VARCHAR(25) | NOT NULL | Cycle state |
| PlacementCycle | stage_one_start, stage_one_end | DATE | NULL | Stage One window if officially defined |
| PlacementCycle | stage_two_start, stage_two_end | DATE | NULL | Stage Two window if officially defined |
| AcademicField | field_id | UUID | PK | University-wide field identifier |
| AcademicField | placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Cycle offering the field |
| AcademicField | field_code | VARCHAR(40) | NOT NULL | Approved field code |
| AcademicField | field_name | VARCHAR(160) | NOT NULL | Approved field name |
| AcademicField | description | TEXT | NULL | Field description |
| AcademicField | is_active | BOOLEAN | NOT NULL | Availability in the cycle |
| EngineeringProgrammeOption | engineering_option_id | UUID | PK | Engineering option identifier |
| EngineeringProgrammeOption | placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Cycle offering the option |
| EngineeringProgrammeOption | programme_code | VARCHAR(40) | NOT NULL | Approved Engineering programme code |
| EngineeringProgrammeOption | programme_name | VARCHAR(160) | NOT NULL | Programme name |
| EngineeringProgrammeOption | description | TEXT | NULL | Option description |
| EngineeringProgrammeOption | is_active | BOOLEAN | NOT NULL | Availability in the cycle |
| EligibilityPolicy | eligibility_policy_id | UUID | PK | Policy identifier |
| EligibilityPolicy | policy_name | VARCHAR(140) | NOT NULL | Policy name |
| EligibilityPolicy | stage | VARCHAR(20) | NOT NULL | Stage One or Stage Two |
| EligibilityPolicy | description | TEXT | NULL | Policy summary |
| EligibilityPolicy | approval_reference | VARCHAR(120) | NULL | Official approval reference |
| PolicyVersion | policy_version_id | UUID | PK | Policy version identifier |
| PolicyVersion | eligibility_policy_id | UUID | FK EligibilityPolicy, NOT NULL | Parent policy |
| PolicyVersion | placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Applicable cycle |
| PolicyVersion | version_number | INTEGER | NOT NULL, CHECK > 0 | Version sequence |
| PolicyVersion | effective_from, effective_to | DATE | NOT NULL / NULL | Version validity |
| PolicyVersion | verification_status | VARCHAR(25) | NOT NULL | Verified or unverified state |
| PolicyVersion | policy_document_reference | TEXT | NULL | Controlled source reference |
| StudentPreference | preference_id | UUID | PK | Preference identifier |
| StudentPreference | student_id | UUID | FK Student, NOT NULL | Student submitting preference |
| StudentPreference | placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Applicable cycle |
| StudentPreference | stage | VARCHAR(20) | NOT NULL | Stage One or Stage Two |
| StudentPreference | field_id | UUID | FK AcademicField, NULL | Selected Stage One field |
| StudentPreference | engineering_option_id | UUID | FK EngineeringProgrammeOption, NULL | Selected Stage Two option |
| StudentPreference | preference_rank | SMALLINT | NOT NULL, CHECK > 0 | Preference order |
| StudentPreference | submitted_at | TIMESTAMPTZ | NOT NULL | Submission time |
| EligibilityEvaluation | evaluation_id | UUID | PK | Evaluation identifier |
| EligibilityEvaluation | student_id | UUID | FK Student, NOT NULL | Evaluated student |
| EligibilityEvaluation | placement_cycle_id | UUID | FK PlacementCycle, NOT NULL | Applicable cycle |
| EligibilityEvaluation | policy_version_id | UUID | FK PolicyVersion, NOT NULL | Exact policy used |
| EligibilityEvaluation | stage | VARCHAR(20) | NOT NULL | Stage evaluated |
| EligibilityEvaluation | evaluation_status | VARCHAR(30) | NOT NULL | Eligible, ineligible, blocked, or review state |
| EligibilityEvaluation | criteria_snapshot | JSONB | NOT NULL | Criteria and input snapshot used |
| EligibilityEvaluation | evaluated_at | TIMESTAMPTZ | NOT NULL | Evaluation time |
| PlacementRecommendation | recommendation_id | UUID | PK | Advisory recommendation identifier |
| PlacementRecommendation | evaluation_id | UUID | FK EligibilityEvaluation, NOT NULL | Source evaluation |
| PlacementRecommendation | field_id | UUID | FK AcademicField, NULL | Recommended Stage One field |
| PlacementRecommendation | engineering_option_id | UUID | FK EngineeringProgrammeOption, NULL | Recommended Stage Two option |
| PlacementRecommendation | explanation | TEXT | NOT NULL | Explanation of advisory output |
| PlacementRecommendation | created_at | TIMESTAMPTZ | NOT NULL | Creation time |
| PlacementDecision | decision_id | UUID | PK | Official decision identifier |
| PlacementDecision | evaluation_id | UUID | FK EligibilityEvaluation, UNIQUE, NOT NULL | Evaluation reviewed |
| PlacementDecision | decided_by | UUID | FK User, NOT NULL | Authorized decision maker |
| PlacementDecision | field_id | UUID | FK AcademicField, NULL | Official Stage One field if applicable |
| PlacementDecision | engineering_option_id | UUID | FK EngineeringProgrammeOption, NULL | Official Stage Two option if applicable |
| PlacementDecision | decision_status | VARCHAR(30) | NOT NULL | Official decision status |
| PlacementDecision | decision_date | TIMESTAMPTZ | NOT NULL | Decision timestamp |
| PlacementDecision | official_reference | VARCHAR(120) | NULL | Institutional decision reference |
| Notification | notification_id | UUID | PK | Notification identifier |
| Notification | user_id | UUID | FK User, NOT NULL | Recipient |
| Notification | title | VARCHAR(140) | NOT NULL | Notification title |
| Notification | message | TEXT | NOT NULL | Notification content |
| Notification | notification_type | VARCHAR(40) | NOT NULL | Notification category |
| Notification | read_at | TIMESTAMPTZ | NULL | Read timestamp |
| Notification | created_at | TIMESTAMPTZ | NOT NULL | Creation timestamp |
| AuditLog | audit_log_id | UUID | PK | Audit event identifier |
| AuditLog | actor_user_id | UUID | FK User, NULL | Acting user; null for system events |
| AuditLog | action | VARCHAR(100) | NOT NULL | Action performed |
| AuditLog | resource_type | VARCHAR(80) | NOT NULL | Type of affected record |
| AuditLog | resource_id | UUID | NULL | Identifier of affected record |
| AuditLog | occurred_at | TIMESTAMPTZ | NOT NULL | Event timestamp |
| AuditLog | context_summary | JSONB | NULL | Minimal non-secret event context |
| SystemConfiguration | configuration_id | UUID | PK | Configuration identifier |
| SystemConfiguration | configuration_key | VARCHAR(100) | UNIQUE, NOT NULL | Configuration setting name |
| SystemConfiguration | configuration_value | TEXT | NOT NULL | Non-secret configuration value |
| SystemConfiguration | updated_by | UUID | FK User, NULL | User updating the setting |
| SystemConfiguration | updated_at | TIMESTAMPTZ | NOT NULL | Last update time |

**Required cross-record constraints:** username, email, student number, staff number, and role name are unique within the approved account scope. A course code must be unique within its approved institutional scope. Curriculum-course pairs, user-role pairs, and prerequisite pairs must not be duplicated. Registration attempts must be unique for the appropriate student and course offering. Assessment-result records must not duplicate the same assessment and registration. The assessment and registration must refer to the same course offering; this should be enforced using a composite foreign-key design or a database trigger in addition to service validation. Stage One preferences and recommendations must reference an AcademicField only; Stage Two records must reference an EngineeringProgrammeOption only. A check constraint must prevent both option columns being populated or both being empty where an option is required. Stage Two records must also be blocked unless the student's verified placement record satisfies the Pre-Engineering condition and the approved policy requires a specific Engineering programme.

For course-level prediction, PredictionRun.registration_id is required and must identify the student's registration in the target offering. For semester-level prediction, registration_id is NULL and the run targets the student's academic period. The backend and database constraints must keep the prediction task and registration context consistent. A numeric prediction result should populate predicted_value; a categorical result should populate predicted_category, according to the task definition.

The data dictionary is a logical design contract. Final field lengths, enumerated values, nullability, defaults, and any institution-specific identifiers must be checked against approved source records before production migrations are applied.

### 4.4.9 Data Import and Historical Data Management

Historical academic data will be used only after the required university authorization and any applicable ethical approval have been obtained. The initial prototype may support controlled import from approved structured files. Imported data must pass validation before they are inserted into operational tables.

The import process should:

1. Identify the source file, source period, and authorization status.
2. Validate required columns, data types, identifiers, and academic-period references.
3. Detect duplicate records and unresolved student or course identifiers.
4. Report rejected or incomplete rows without silently discarding them.
5. Map source fields to the approved database structure.
6. Import data through a controlled backend process or migration script.
7. Record import metadata and a summary of accepted and rejected records.
8. Restrict access to source files and remove temporary copies according to the approved data-handling procedure.

Test or synthetic data must be clearly labelled and kept distinguishable from authorized institutional records. It must not be mixed with real data in a way that affects model training or academic reports without an explicitly approved and documented process.

## 4.5 User Interface and Storyboard Design

### 4.5.1 Interface Design Objectives

The user interface will provide a consistent, responsive, and role-appropriate experience. It will prioritize clarity and explainability because the system presents sensitive academic records, estimated predictions, and advisory recommendations.

The design objectives are:

- Provide simple navigation appropriate to each user role.
- Make the student's current academic position understandable.
- Distinguish official results from predicted or advisory information.
- Display the reasons behind warnings and recommendations where possible.
- Prevent users from accessing functions or records outside their permissions.
- Support common desktop, tablet, and mobile screen sizes.
- Use consistent forms, labels, status indicators, tables, and feedback messages.
- Avoid presenting a recommendation as an official academic or placement decision.

### 4.5.2 Main Navigation Structure

The navigation will be generated according to the authenticated user's role and permitted department scope.

| User role | Main navigation items |
|---|---|
| Student | Dashboard, My Profile, Academic Records, Progress, Workload, Predictions (where enabled), Advising, Study Plan, Selection Guidance (where eligible), Notifications |
| Lecturer / Instructor | Dashboard, Assigned Courses, Class Lists, Assessment Information, Permitted Results, Notifications |
| Academic Advisor | Dashboard, Advisees, Student Progress, Advising Sessions, Recommendations, Notifications |
| Department Head | Department Dashboard, Academic Reports, Programme and Course Overview, Department-Level Monitoring |
| System Administrator | User Accounts, Roles and Permissions, System Configuration, Audit Logs |
| Authorized Placement Personnel | Placement Cycles, Field Catalogue, Engineering Options, Policy Versions, Eligibility Evaluations, Official Decisions, Reports |

The exact menu items shown to a user will depend on approved permissions and the modules enabled for the user's department. Hiding a menu item is not sufficient authorization; every corresponding backend endpoint must independently enforce permission checks.

### 4.5.3 Student Dashboard

**Figure 4.9: Student dashboard storyboard**

The student dashboard is the main entry point after successful authentication. It should present a concise overview rather than overwhelming the student with every available metric.

| Interface area | Displayed information or action |
|---|---|
| Header | System identity, academic period, profile menu, and notification indicator |
| Navigation | Role-appropriate links to the student's permitted modules |
| Academic summary | Current programme, department, academic period, and verified academic standing |
| Progress summary | Completed credits, current registrations, and progress indicators based on verified curriculum data |
| Performance panel | Official semester and cumulative results, clearly separated from estimates |
| Support panel | Available advising actions, workload summary, and study-plan status |
| Alerts | Relevant deadlines, incomplete information, and explainable academic warnings |

The dashboard must not display a predicted GPA as if it were an official GPA. Any prediction panel must be labelled with the prediction task, model date or version where appropriate, and a clear explanation that the output is an estimate.

### 4.5.4 Academic Records and Progress Interface

The academic-record interface will display course registrations, assessment information where authorized, official results, credit values, and historical attempts. Students will have read-only access to their own official academic records. Staff access and editing functions will depend on the relevant authorization.

The progress interface will summarize completed, repeated, failed, outstanding, and currently registered courses using verified curriculum and grading rules. Where course equivalence or curriculum information is uncertain, the system should identify the unresolved information rather than calculate a misleading progress result.

### 4.5.5 Prediction and Workload Interfaces

The prediction interface will allow an eligible student or authorized staff member to request or view supported prediction outputs. It will identify whether the output is course-level or semester-level, the relevant academic context, the prediction date, and the explanatory factors available from the model. It will not promise certainty or present an unsupported probability as a guarantee.

The workload interface will summarize registered course credits and, where verified timetable information exists, scheduled hours and timetable conflicts. It will distinguish a credit-load calculation from an estimate of actual study effort. The initial implementation will use transparent calculations and conflict checks rather than a complex optimization engine.

**Figure 4.10: Prediction result screen conceptual wireframe**

```mermaid
flowchart TB
    subgraph SCREEN["Academic Performance Prediction"]
      TOP["Header and Student Context"]
      TYPE["Prediction Task Selector<br/>Course-level Risk | Semester-level Performance"]
      INPUT["Prediction Context<br/>Academic Period | Course Registration (if applicable)"]
      ACTION["Validate Inputs and Request Prediction"]
      RESULT["Prediction Output<br/>Estimated Category or Value"]
      EXPLAIN["Explanation Panel<br/>Relevant Factors | Model Version | Prediction Date"]
      NOTICE["Notice: Estimate only; not an official grade or academic decision"]
      TOP --> TYPE --> INPUT --> ACTION --> RESULT --> EXPLAIN --> NOTICE
    end
```

The prediction screen must make the prediction task explicit. It should not combine course-level risk and semester-level performance into one unexplained score. If the required model or input data are unavailable, the screen should show an explanatory unavailable state instead of fabricating an output.

### 4.5.6 Advising and Personalized Study Plan Interfaces

The advising interface will present the student's permitted academic information, relevant verified programme rules, and available support indicators to an authorized advisor. Advising records should include the date, advisor, summary, and any agreed follow-up actions.

The study-planning interface will allow a student to create, edit, complete, and review study-plan items. Suggested tasks may be generated using transparent rules and available academic information, but the student must be able to review and modify the plan. The system should not imply that a suggested plan guarantees a particular academic outcome.

### 4.5.7 Two-Stage Selection Guidance Interfaces

The interface must clearly separate the two selection stages.

- **Stage One:** Available to all eligible students in the university-wide field-selection process. It displays the approved field catalogue, records preferences, and presents comparisons based on the verified policy for the placement cycle.
- **Stage Two:** Available only to students who selected Pre-Engineering and are required to choose an Engineering programme. It displays only the approved options and applies verified criteria.
- Both stages identify the policy version used and label outputs as advisory. Missing or unverified rules prevent a definitive result. Official decisions remain a separate authorized-personnel action.

**Figure 4.11: Selection guidance navigation flow**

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
    I -->|No| J[Stage One guidance ends]
    I -->|Yes| K{Required to select a specific Engineering programme?}
    K -->|No| J
    K -->|Yes| L[Load approved Engineering programme options]
    L --> M[Evaluate using verified Stage Two policy]
    M --> N[Display Stage Two advisory guidance]
    N --> O[Authorized personnel record official decision]
```

### 4.5.8 Administrative and Staff Interfaces

Staff interfaces will focus on the tasks permitted by the user's role. Lecturers or instructors may access assigned course information and authorized assessment functions. Academic advisors may view permitted advisee records and maintain advising sessions. Department heads may access approved department-level summaries. System administrators manage accounts and technical configuration but do not automatically gain authority to alter official academic decisions. Authorized placement personnel maintain verified placement information and record official placement decisions.

Administrative screens should use confirmation steps for sensitive actions, display the affected records, and record important operations in the audit log. Bulk imports and policy updates should include validation summaries before changes are committed.

### 4.5.9 User Feedback and Accessibility

The interface will provide clear feedback for successful operations, validation errors, unavailable services, and permission failures. Loading states should be shown for operations that require additional processing. Empty states should explain why no data are displayed and what action may be needed.

Forms should use descriptive labels, keyboard-accessible controls, sufficient contrast, and meaningful error messages. Tables and charts should include clear headings and labels. Important statuses should not be conveyed by color alone. Responsive layouts should preserve access to essential functions on smaller screens.

### 4.5.10 Interface Validation

The proposed interfaces will be reviewed through walkthroughs and user-acceptance testing with appropriate participants, subject to institutional permission. Testing will examine whether users can locate academic records, understand the difference between official results and predictions, request available advising support, manage a study plan, and understand the two-stage selection process. Feedback will be used to refine navigation, labels, data presentation, and error messages before final demonstration.


### 4.5.11 React Interface Prototype and Screenshots

A React/Vite prototype is maintained in folder `II/`. It uses the supplied Hawassa University logo and provides a public landing page, student dashboard, administrator dashboard, and design-level views for the principal academic and administrative modules. The role selector is a preview control, not authentication. The prototype demonstrates the intended presentation and navigation; it is not connected to Django, Supabase, live authentication, or institutional records.

The project structure is:

```text
II/
├── index.html
├── package.json
├── vite.config.js
├── README.md
└── src/
    ├── logo.jpeg
    ├── main.jsx
    ├── App.jsx
    └── styles.css
```

**Figure 4.12: Public landing page screenshot**

The landing page introduces the platform and provides access to the application using the university's supplied logo.

**Figure 4.13: Student dashboard screenshot**

The student dashboard presents academic summaries, progress, alerts, and navigation to records, predictions, workload, advising, study planning, and selection guidance. Unavailable academic values are not fabricated; official records remain distinct from estimates.

**Figure 4.14: Administrator control panel screenshot**

The administrator dashboard provides navigation to user and role management, academic structure, placement policy, reports, audit, and configuration. Administrative access does not imply authority to change official grades or placement decisions.

**Figure 4.15: Role-based application navigation flow**

The navigation model shows how users reach role-appropriate workspaces. The frontend will display permitted navigation based on the authenticated role, while Django independently enforces authorization for every protected API request.

## Chapter Summary

This chapter has specified the system's three-tier architecture, security and deployment arrangements, object-oriented class model, ERD, relational schema, data dictionary, normalization rules, and role-oriented interface design. The selected stack is React, Django REST Framework, and Supabase managed PostgreSQL, with planned hosting on Vercel and Render. The design separates official academic records from predictions and advisory outputs and preserves the distinction between selection recommendations and official university decisions.
