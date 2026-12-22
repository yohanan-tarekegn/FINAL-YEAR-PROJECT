LABELS = {
    'login_success': 'Logged in', 'login_failed': 'Failed login', 'login_blocked': 'Login blocked (too many attempts)',
    'logout': 'Logged out', 'password_reset_requested': 'Requested password reset', 'password_reset_failed': 'Password reset email failed',
    'password_changed': 'Changed password', 'password_reset_sent_by_admin': 'Sent password reset link', 'report_exported': 'Exported report',
    'account_created': 'Created account', 'account_updated': 'Updated account',
    'account_status_changed': 'Changed account status', 'account_role_changed': 'Changed role',
    'assessment_created': 'Added assessment', 'assessment_updated': 'Updated assessment',
    'assessment_deleted': 'Deleted assessment', 'scores_recorded': 'Recorded scores',
    'advising_session_created': 'Recorded advising session', 'advising_session_updated': 'Updated advising session',
    'advising_recommendation_created': 'Recorded recommendation',
    'placement_preferences_saved': 'Saved selection preferences', 'placement_evaluation_run': 'Ran selection evaluation',
    'data_import': 'Imported data', 'configuration_changed': 'Changed system setting',
}
ACCOUNT_ACTIONS = ['account_created', 'account_updated', 'account_status_changed', 'account_role_changed']


def label_for(action):
    if action in LABELS:
        return LABELS[action]
    if action.startswith('placement_'):
        parts = action.split('_', 2)
        return f'{parts[2].capitalize()} {parts[1].replace("-", " ")}' if len(parts) == 3 else action.replace('_', ' ').capitalize()
    if action.startswith('structure_'):
        _, resource, verb = action.split('_', 2)
        return f'{verb.capitalize()} {resource.replace("-", " ")}'
    return action.replace('_', ' ').capitalize()
