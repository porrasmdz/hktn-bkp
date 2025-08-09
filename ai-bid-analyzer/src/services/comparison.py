def compare_proposals(proposal_a, proposal_b):
    """
    Compares two proposals and highlights key differences.

    Args:
        proposal_a (dict): The first proposal to compare.
        proposal_b (dict): The second proposal to compare.

    Returns:
        dict: A dictionary containing the differences between the two proposals.
    """
    differences = {}

    # Compare budgets
    if proposal_a['budget'] != proposal_b['budget']:
        differences['budget'] = {
            'proposal_a': proposal_a['budget'],
            'proposal_b': proposal_b['budget']
        }

    # Compare timelines
    if proposal_a['timeline'] != proposal_b['timeline']:
        differences['timeline'] = {
            'proposal_a': proposal_a['timeline'],
            'proposal_b': proposal_b['timeline']
        }

    # Compare conditions
    for condition in proposal_a['conditions']:
        if condition in proposal_b['conditions']:
            if proposal_a['conditions'][condition] != proposal_b['conditions'][condition]:
                differences[condition] = {
                    'proposal_a': proposal_a['conditions'][condition],
                    'proposal_b': proposal_b['conditions'][condition]
                }
        else:
            differences[condition] = {
                'proposal_a': proposal_a['conditions'][condition],
                'proposal_b': None
            }

    for condition in proposal_b['conditions']:
        if condition not in proposal_a['conditions']:
            differences[condition] = {
                'proposal_a': None,
                'proposal_b': proposal_b['conditions'][condition]
            }

    return differences