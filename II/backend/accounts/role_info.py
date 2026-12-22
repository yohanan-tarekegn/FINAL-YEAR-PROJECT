"""Plain-language summary of Table 4.1. Permissions are enforced in code by each view, not stored in the database."""
from .models import Role

ROLE_INFO = {
    Role.STUDENT: ('Student', 'View own profile and academic records; request available predictions and guidance; manage own study plan; view own reports and notifications.'),
    Role.LECTURER: ('Lecturer / Instructor', 'Access authorized teaching-related course and student information; enter or manage permitted assessment information where approved; view permitted reports.'),
    Role.ADVISOR: ('Academic Advisor', 'View permitted advisee information, including predictions, workload, and reports; record advising interactions; provide academic guidance.'),
    Role.HEAD: ('Department Head', 'Access authorized department-level summaries and reports; oversee permitted departmental academic information.'),
    Role.ADMIN: ('System Administrator', 'Manage user accounts, roles, academic-structure data, approved imports, system configuration, and technical audit information. Does not automatically receive authority to alter academic decisions.'),
    Role.PLACEMENT: ('Authorized Placement Personnel', 'Maintain approved placement cycles, fields, programme options, policy versions, eligibility criteria, and official placement decisions.'),
}
ORDER = [Role.STUDENT, Role.LECTURER, Role.ADVISOR, Role.HEAD, Role.ADMIN, Role.PLACEMENT]
