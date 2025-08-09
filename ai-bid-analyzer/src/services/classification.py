def classify_sections(extracted_text):
    """
    Classifies the extracted text into legal, technical, and economic sections.

    Parameters:
    extracted_text (str): The text extracted from the bidding documents.

    Returns:
    dict: A dictionary containing classified sections.
    """
    classified_sections = {
        "legal": [],
        "technical": [],
        "economic": []
    }

    # Example classification logic (to be replaced with actual logic)
    lines = extracted_text.split('\n')
    for line in lines:
        if "legal" in line.lower():
            classified_sections["legal"].append(line)
        elif "technical" in line.lower():
            classified_sections["technical"].append(line)
        elif "economic" in line.lower():
            classified_sections["economic"].append(line)

    return classified_sections