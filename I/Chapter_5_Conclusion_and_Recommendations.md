# CHAPTER FIVE
# CONCLUSION AND RECOMMENDATIONS

## 5.1 Conclusion

The project, titled **AI-Powered Academic Intelligence & Student Performance Prediction System**, addresses the need for accessible and integrated academic information and decision support at Hawassa University. The proposed system is intended to help students and authorized university personnel understand academic progress, identify possible academic difficulties, examine semester workload, organize study activities, and make informed academic decisions. It also provides staged guidance for academic field and programme selection while preserving the authority of the university's official placement process.

The study examined the existing academic support context and reviewed related work in educational data mining, student performance prediction, academic advising, early-warning systems, workload analysis, and personalized study planning. The review showed that individual approaches have been investigated in previous studies, including research conducted in Ethiopia and at Hawassa University. The proposed project therefore focuses on bringing selected, feasible functions together in one system and adapting them to the defined institutional scope rather than claiming that these concepts are entirely new.

Initial requirements investigation included an online student questionnaire conducted from 11 to 13 December 2026. Fourteen usable responses were summarized. The responses indicated interest in early warnings, academic progress monitoring, performance prediction, workload analysis, and personalized study planning. However, the sample was small and concentrated mainly among fourth-year Computer Science students. It did not include Information Systems students or academic staff. The findings were therefore treated as preliminary input for requirements and interface priorities, not as representative evidence about the whole university. Further consultation and verification with relevant students, academic staff, and university offices remain necessary.

The requirements analysis defined the proposed system's principal actors, functional and non-functional requirements, system functions, use cases, and behavioural and structural models. The scope was deliberately divided into distinct service areas. The first stage of field-selection guidance is intended for all eligible students participating in the university-wide placement process. The second stage is limited to eligible students who selected Pre-Engineering and are required to choose a specific Engineering programme. For the Faculty of Informatics, the system provides a shared academic information foundation for Computer Science, Information Technology, and Information Systems, while advanced prediction and analytics are initially focused on Computer Science, subject to adequate data and model validation.

The system design translates these requirements into a modular three-tier web architecture. The selected technologies are React for the frontend, Django and Django REST Framework for the backend, and Supabase as the managed PostgreSQL database platform. The planned deployment uses Vercel for the frontend, Render for the backend, and Supabase for database hosting. The design also defines security controls, object-oriented classes, database entities and relationships, a relational data dictionary, normalization rules, and role-oriented user-interface layouts. A React/Vite prototype in folder II provides an initial visual reference for the public landing page, student workspace, and administrator workspace.

The proposed prediction functionality is divided into two distinct tasks: course-level risk or outcome prediction for eligible registered Computer Science courses, and semester-level academic performance prediction. Their targets, input variables, prediction time points, and evaluation procedures must be defined separately to prevent data leakage and misleading results. Predictions are intended to support early attention and discussion; they are not official grades, academic decisions, or guarantees of future performance. Likewise, field and programme-selection guidance is advisory and must use current, verified university rules without replacing official placement decisions.

At this stage, the work has established the requirements, architecture, database design, interface design, and an initial frontend prototype. The design and prototype do not by themselves demonstrate that the complete application has been implemented, deployed, or validated with real institutional data. Backend services, database migrations, authentication, approved data import, prediction-model development and evaluation, integration testing, user acceptance testing, and deployment verification remain implementation and evaluation activities. Access to authorized historical academic data and current institutional policies will materially affect the extent to which the advanced functions can be completed and validated.

In conclusion, the proposed system provides a structured and technically feasible design for integrating academic information management with selected academic intelligence and decision-support services. Its practical value will depend on careful implementation, institutional collaboration, reliable data, transparent rules, appropriate model evaluation, and continued human oversight.

## 5.2 Recommendations

Based on the analysis and design of the proposed system, the following recommendations are made to guide its implementation, evaluation, and possible future use.

### 5.2.1 Obtain Institutional Approval and Verify Academic Policies

The project team should obtain the necessary authorization before accessing, importing, processing, or storing student academic records. Current university documents should be used to verify grading rules, curriculum versions, course prerequisites, credit limits, academic-standing rules, and placement procedures. The Stage One university-wide field list and the Stage Two Pre-Engineering programme list, eligibility criteria, and timing should be configured only after confirmation by the responsible university offices. Any change in official policy should be recorded and reflected in the system through controlled updates.

### 5.2.2 Expand Stakeholder Consultation

Further requirements validation should involve students from Computer Science, Information Technology, and Information Systems, as well as academic advisors, lecturers, department representatives, and authorized placement and academic-record personnel. The initial questionnaire provides useful preliminary feedback but is not sufficient to represent all intended users. Interviews, follow-up questionnaires, and review sessions should be used to confirm workflows, terminology, access permissions, reporting needs, and the usefulness of the proposed interfaces.

### 5.2.3 Secure and Prepare Reliable Academic Data

The project team should request access to suitable historical academic data through the appropriate university channels. Before model development, the data should be profiled for completeness, consistency, duplicates, missing values, changes in course codes, curriculum versions, and grading practices. Student information should be minimized or de-identified for model development wherever possible, and access should be restricted to authorized team members. If access to historical records is not granted, test data may be used to verify technical workflows, but results from synthetic or illustrative data must not be presented as evidence of real-world predictive performance.

### 5.2.4 Implement the System Incrementally

Implementation should follow the approved requirements and architecture in manageable stages. A recommended order is:

1. Establish the React frontend, Django REST Framework backend, Supabase database connection, environment configuration, and basic automated testing.
2. Implement authentication, role-based authorization, student and staff profiles, academic structures, course information, and academic record management.
3. Implement academic progress monitoring, reporting, and the verified rule-based eligibility checks needed by the academic support and selection-guidance functions.
4. Implement workload analysis and student-editable study planning, beginning with transparent credit-load calculations and timetable or assessment-conflict checks where reliable data are available.
5. Develop the course-level and semester-level prediction workflows as separate tasks after suitable data and prediction targets have been approved.
6. Integrate the modules, conduct security and user-acceptance testing, correct identified defects, and verify the deployment configuration.

This staged approach will make it possible to demonstrate useful foundational services even if access to historical data or advanced prediction development takes longer than expected.

### 5.2.5 Evaluate Prediction Models Carefully

The prediction component should be developed only when an adequate and authorized dataset is available. Course-level and semester-level targets should be defined independently, and the prediction time point should reflect information genuinely available at that time. Training and evaluation data should be separated appropriately, preferably using chronological or cohort-based separation where the dataset permits. Evaluation should include class-wise precision, recall, F1-score, confusion matrices, and other relevant measures rather than relying only on overall accuracy. Models should be compared with simple baseline approaches, documented by version, and re-evaluated when academic data or grading practices change.

Prediction explanations should be presented in understandable language and should avoid implying that an observed factor necessarily causes a student's academic outcome. Students and authorized academic staff should be able to interpret predictions as indicators for further review, not as fixed judgments about a student's ability or future.

### 5.2.6 Protect Student Privacy and Preserve Human Oversight

The implemented application should enforce least-privilege access, secure authentication, server-side authorization, input validation, protected communication, secure secret management, audit logging, and appropriate backup and recovery procedures. Only information necessary for an authorized academic purpose should be collected and displayed. Students should see their own records, while staff access should be limited to the responsibilities assigned to their roles. Academic advisors and authorized university personnel should retain responsibility for interpreting sensitive cases and making decisions that require professional or institutional judgment.

### 5.2.7 Test with Intended Users and Improve the Interface

The React prototype should be reviewed with representative students and staff before the interface is treated as final. Usability testing should assess navigation, readability, mobile responsiveness, accessibility, clarity of prediction explanations, and the distinction between official academic records and system-generated estimates. Functional, integration, security, and user-acceptance tests should be documented against the requirements in Chapter Three. Feedback should be used to improve the interface without changing approved academic rules or system scope informally.

### 5.2.8 Deploy and Maintain the Application in a Controlled Manner

The planned deployment should use Vercel for the React frontend, Render for the Django backend, and Supabase for managed PostgreSQL storage. Separate development and production configuration should be maintained, and credentials should be stored in protected environment variables rather than source code. Before any real student data are used, the deployment should be checked for access-control errors, database connectivity, backup and recovery readiness, HTTPS configuration, logging, and operational reliability. Updates to application code, database schema, academic policies, and prediction models should be version-controlled and documented.

### 5.2.9 Consider Future Extensions Only After Validation

After the initial system has been implemented and evaluated, future work may investigate extending advanced prediction and workload analytics to Information Technology and Information Systems, adding further approved academic data sources, and improving reporting and notification capabilities. Such extensions should be considered only when adequate data, institutional approval, and separate validation are available. Additional predictive methods or automated optimization should not be introduced merely for complexity; they should address a verified user need and demonstrate measurable benefit.

Overall, successful implementation will require collaboration between the project team and the relevant university stakeholders. The system should be introduced as a decision-support tool that complements existing academic processes, protects student information, and remains subject to institutional policies and human academic judgment.
