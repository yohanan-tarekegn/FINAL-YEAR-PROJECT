"""v6 revision: the tables of this app are not in the v6 design (placement decisions / advising sessions)."""
from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("placement", "0001_initial"),
    ]

    operations = [
        migrations.DeleteModel(name='PlacementDecision'),
        migrations.DeleteModel(name='EligibilityEvaluation'),
        migrations.DeleteModel(name='PlacementRecommendation'),
        migrations.DeleteModel(name='StudentPreference'),
        migrations.DeleteModel(name='StudentFieldSelection'),
        migrations.DeleteModel(name='PolicyVersion'),
        migrations.DeleteModel(name='EligibilityPolicy'),
        migrations.DeleteModel(name='EngineeringProgrammeOption'),
        migrations.DeleteModel(name='AcademicField'),
        migrations.DeleteModel(name='PlacementCycle'),
    ]
