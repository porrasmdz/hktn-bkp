def detect_inconsistencies(proposal, reference):
    inconsistencies = []

    # Check for missing sections
    required_sections = ['legal', 'technical', 'economic']
    for section in required_sections:
        if section not in proposal:
            inconsistencies.append(f"Missing section: {section}")

    # Check for contradictions in budgets
    if proposal['economic']['budget'] < reference['economic']['budget']:
        inconsistencies.append("Budget is lower than the reference proposal.")

    # Check for inconsistencies in timelines
    if proposal['technical']['timeline'] > reference['technical']['timeline']:
        inconsistencies.append("Timeline exceeds the reference proposal.")

    # Additional checks can be added here

    return inconsistencies