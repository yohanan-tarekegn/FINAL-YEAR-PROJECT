from django.db import migrations


class Migration(migrations.Migration):
    """Removes the tables that v6 replaces (their rows were copied by 0007). Nothing else refers to them any more."""

    dependencies = [('academic', '0007_student_reported_data'), ('predictions', '0002_student_course')]

    operations = [
        migrations.DeleteModel('AssessmentResult'),
        migrations.DeleteModel('CourseResult'),
        migrations.DeleteModel('Assessment'),
        migrations.DeleteModel('SemesterSummary'),
        migrations.DeleteModel('Registration'),
    ]
