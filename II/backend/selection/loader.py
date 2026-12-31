"""Loads field and Pre-Engineering department information (FR-45). The team supplies real data from published university sources
at setup; the sample below is fictional and labelled so, for development only. Loading is all or nothing."""
import csv
from decimal import Decimal, InvalidOperation

from django.db import transaction

from .models import OptionCriterion, SelectionOption

COLUMNS = ['stage', 'name', 'description', 'source_note', 'criterion_type', 'criterion_value', 'minimum_score', 'weight']

SAMPLE_SOURCE = 'Sample data: invented for development, not a published source'
SAMPLE = [  # stage, name, description, [(type, value, minimum, weight)]
    (1, 'Sample Field A', 'Sample data: a made-up field that rewards mathematics and programming.',
     [('subject', 'Mathematics', None, '0.4'), ('subject', 'Physics', None, '0.2'), ('interest', 'Programming', None, '0.2'),
      ('strength', 'Problem solving', None, '0.1'), ('minimum_result', 'Mathematics', '60', '0.1')]),
    (1, 'Sample Field B', 'Sample data: a made-up field that rewards biology and design.',
     [('subject', 'Mathematics', None, '0.3'), ('subject', 'Biology', None, '0.3'), ('interest', 'Design', None, '0.2'),
      ('strength', 'Problem solving', None, '0.2')]),
    (2, 'Sample Department X', 'Sample data: a made-up Pre-Engineering department.',
     [('subject', 'Mathematics', None, '0.5'), ('subject', 'Physics', None, '0.3'), ('interest', 'Machines', None, '0.2')]),
    (2, 'Sample Department Y', 'Sample data: a made-up Pre-Engineering department.',
     [('subject', 'Physics', None, '0.4'), ('subject', 'Chemistry', None, '0.4'), ('interest', 'Construction', None, '0.2')]),
]


class LoadError(Exception):
    def __init__(self, problems):
        super().__init__('; '.join(problems))
        self.problems = problems


def parse_csv(handle):
    reader = csv.DictReader(handle)
    if [h.strip() for h in (reader.fieldnames or [])] != COLUMNS:
        raise LoadError(['The header must be exactly: ' + ','.join(COLUMNS)])
    options, problems = {}, []
    for n, row in enumerate(reader, start=2):
        row = {k: (v or '').strip() for k, v in row.items()}
        try:
            stage, weight = int(row['stage']), Decimal(row['weight'])
            minimum = Decimal(row['minimum_score']) if row['minimum_score'] else None
        except (ValueError, InvalidOperation):
            problems.append(f'Row {n}: stage, weight or minimum_score is not a number.')
            continue
        if stage not in (1, 2) or not (0 < weight <= 1) or row['criterion_type'] not in OptionCriterion.TYPES:
            problems.append(f'Row {n}: stage must be 1 or 2, weight between 0 and 1, and criterion_type one of {", ".join(OptionCriterion.TYPES)}.')
        if row['criterion_type'] == 'minimum_result' and minimum is None:
            problems.append(f'Row {n}: a minimum_result criterion needs a minimum_score.')
        if not all(row[k] for k in ('name', 'description', 'source_note', 'criterion_value')) or len(row['criterion_value']) > 80:
            problems.append(f'Row {n}: name, description, source_note and criterion_value are required (value up to 80 characters).')
        options.setdefault((stage, row['name']), {'description': row['description'], 'source_note': row['source_note'], 'criteria': []})[
            'criteria'].append((row['criterion_type'], row['criterion_value'], minimum, weight))
    if not options:
        problems.append('The file has no rows.')
    if problems:
        raise LoadError(problems)
    return [(stage, name, o['description'], o['source_note'], o['criteria']) for (stage, name), o in options.items()]


@transaction.atomic
def load(rows):
    """rows: [(stage, name, description, source_note, [(type, value, minimum, weight)])]. Existing options keep their identity
    (advice already given still points at them); their description, source and criteria are replaced."""
    for stage, name, description, source_note, criteria in rows:
        option, _ = SelectionOption.objects.update_or_create(
            stage=stage, name=name, defaults={'description': description, 'source_note': source_note, 'is_active': True})
        option.criteria.all().delete()
        OptionCriterion.objects.bulk_create([OptionCriterion(selection_option=option, criterion_type=t, criterion_value=v,
                                                             minimum_score=m, weight=w) for t, v, m, w in criteria])
    return len(rows)


def load_sample():
    return load([(s, n, d, SAMPLE_SOURCE, [(t, v, None if m is None else Decimal(m), Decimal(w)) for t, v, m, w in c])
                 for s, n, d, c in SAMPLE])
