"""Track weak areas based on repeated low scores.

This module exposes helpers to update a simple weak-area counter.
"""

def update_weak_areas(weak_map, analysis, qtype):
    """Update weak_map (dict) with analysis results and question type.

    weak_map is a dict with keys 'communication','technical','confidence','problem_solving'
    Increment counters when scores are low.
    Returns updated weak_map.
    """
    if weak_map is None:
        weak_map = {'communication': 0, 'technical': 0, 'confidence': 0, 'problem_solving': 0}

    # thresholds: below 5 is considered weak
    if analysis.get('communication_score', 10) < 5:
        weak_map['communication'] += 1
    if analysis.get('technical_score', 10) < 5:
        weak_map['technical'] += 1
    if analysis.get('confidence_score', 10) < 5:
        weak_map['confidence'] += 1

    # problem-solving heuristic: short answers for technical questions
    if qtype == 'technical' and analysis.get('word_count', 0) < 12:
        weak_map['problem_solving'] += 1

    return weak_map
