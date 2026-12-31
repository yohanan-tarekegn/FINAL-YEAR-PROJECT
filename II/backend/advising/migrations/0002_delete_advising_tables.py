"""v6 revision: the tables of this app are not in the v6 design (placement decisions / advising sessions)."""
from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("advising", "0001_initial"),
    ]

    operations = [
        migrations.DeleteModel(name='AdvisingRecommendation'),
        migrations.DeleteModel(name='AdvisingSession'),
        migrations.DeleteModel(name='AdvisorAssignment'),
    ]
