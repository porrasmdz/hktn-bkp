from flask import Flask, request, jsonify
from services.pdf_extraction import extract_text
from services.classification import classify_sections
from services.inconsistency_detection import detect_inconsistencies
from services.comparison import compare_proposals
from services.ruc_validation import validate_ruc
from agents.document_analyzer import DocumentAnalyzer
from ui.dashboard import render_dashboard

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_document():
    file = request.files['document']
    if file:
        text = extract_text(file)
        sections = classify_sections(text)
        inconsistencies = detect_inconsistencies(sections)
        return jsonify({
            'sections': sections,
            'inconsistencies': inconsistencies
        })
    return jsonify({'error': 'No document uploaded'}), 400

@app.route('/compare', methods=['POST'])
def compare_documents():
    proposals = request.json.get('proposals')
    comparison_results = compare_proposals(proposals)
    return jsonify(comparison_results)

@app.route('/validate_ruc', methods=['POST'])
def validate_ruc_endpoint():
    ruc = request.json.get('ruc')
    is_valid = validate_ruc(ruc)
    return jsonify({'valid': is_valid})

@app.route('/dashboard', methods=['GET'])
def dashboard():
    return render_dashboard()

if __name__ == '__main__':
    app.run(debug=True)