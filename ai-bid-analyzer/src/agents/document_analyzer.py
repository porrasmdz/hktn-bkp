class DocumentAnalyzer:
    def __init__(self, pdf_extractor, classifier, inconsistency_detector, comparer, ruc_validator, mpc_client):
        self.pdf_extractor = pdf_extractor
        self.classifier = classifier
        self.inconsistency_detector = inconsistency_detector
        self.comparer = comparer
        self.ruc_validator = ruc_validator
        self.mpc_client = mpc_client

    def analyze_document(self, pdf_path):
        text = self.pdf_extractor.extract_text(pdf_path)
        classified_sections = self.classifier.classify_sections(text)
        inconsistencies = self.inconsistency_detector.detect_inconsistencies(classified_sections)
        return classified_sections, inconsistencies

    def validate_contractor(self, ruc):
        return self.ruc_validator.validate_ruc(ruc)

    def compare_proposals(self, proposal_a, proposal_b):
        return self.comparer.compare_proposals(proposal_a, proposal_b)

    def execute_mpc_action(self, action, data):
        return self.mpc_client.execute(action, data)