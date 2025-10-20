from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Rule-based causal relationships and weights for each symptom
SYMPTOM_WEIGHTS = {
    'tooth_sensitivity': 0.15,
    'pain_while_chewing': 0.12,
    'visible_discoloration': 0.18,
    'bad_breath': 0.08,
    'gum_swelling': 0.10,
    'food_stuck': 0.07,
    'toothache_duration': 0.08,
    'cavities_present': 0.20,
    'gum_bleeding': 0.10,
    'jaw_ear_pain': 0.12
}

# Causal relationships - which symptoms influence others
CAUSAL_RELATIONSHIPS = {
    'poor_hygiene': ['bad_breath', 'gum_swelling', 'gum_bleeding', 'food_stuck'],
    'plaque_buildup': ['visible_discoloration', 'tooth_sensitivity', 'cavities_present'],
    'enamel_damage': ['pain_while_chewing', 'toothache_duration', 'jaw_ear_pain'],
    'gum_disease': ['gum_swelling', 'gum_bleeding', 'bad_breath']
}

# Severity recommendations
SEVERITY_LEVELS = {
    'mild': {'range': (0, 30), 'description': 'Early enamel demineralization', 'actions': ['Improve brushing technique', 'Use fluoride toothpaste', 'Regular dental check-ups']},
    'moderate': {'range': (31, 70), 'description': 'Cavitation started, minor pain', 'actions': ['Visit dentist for assessment', 'Fluoride treatment', 'Professional cleaning']},
    'severe': {'range': (71, 100), 'description': 'Deep decay, nerve exposure', 'actions': ['Immediate dental consultation', 'Root canal or restoration', 'Pain management']}
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/test')
def test():
    return jsonify({'status': 'Flask app is running!', 'message': 'Dental Caries Detection System is ready'})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        print(f"Received data: {data}")
        symptoms = data.get('symptoms', {})

        # Calculate base severity score
        base_score = calculate_severity_score(symptoms)

        # Apply causal inference adjustments
        adjusted_score = apply_causal_inference(symptoms, base_score)

        # Get SHAP-like explanations
        explanations = get_symptom_explanations(symptoms)

        # Get severity level and recommendations
        severity_level = get_severity_level(adjusted_score)

        # Generate causal impact data for visualization
        causal_impact = generate_causal_impact_data(symptoms)

        # Generate cure effectiveness data
        cure_effectiveness = generate_cure_effectiveness_data(symptoms)

        result = {
            'severity_score': adjusted_score,
            'severity_level': severity_level,
            'explanations': explanations,
            'causal_impact': causal_impact,
            'cure_effectiveness': cure_effectiveness,
            'recommendations': SEVERITY_LEVELS[severity_level]['actions']
        }

        print(f"Sending response: {result}")
        return jsonify(result)
    except Exception as e:
        print(f"Error in predict endpoint: {e}")
        return jsonify({'error': str(e)}), 500

def calculate_severity_score(symptoms):
    """Calculate base severity score using weighted sum of symptoms"""
    score = 0
    for symptom, weight in SYMPTOM_WEIGHTS.items():
        value = symptoms.get(symptom, 0)
        # Scale to 0-100 and apply weight
        score += (value / 5.0) * 100 * weight

    return min(100, max(0, score))

def apply_causal_inference(symptoms, base_score):
    """Apply causal inference adjustments based on symptom relationships"""
    adjusted_score = base_score

    # Poor hygiene indicator (multiple symptoms present)
    hygiene_symptoms = ['bad_breath', 'gum_swelling', 'gum_bleeding', 'food_stuck']
    hygiene_count = sum(1 for s in hygiene_symptoms if symptoms.get(s, 0) > 2)

    if hygiene_count >= 2:
        adjusted_score += 15  # Poor hygiene amplifies severity

    # Advanced decay indicators
    decay_symptoms = ['visible_discoloration', 'cavities_present', 'toothache_duration']
    decay_count = sum(1 for s in decay_symptoms if symptoms.get(s, 0) > 3)

    if decay_count >= 2:
        adjusted_score += 20  # Multiple decay signs indicate progression

    # Pain amplification
    if symptoms.get('pain_while_chewing', 0) > 3 and symptoms.get('tooth_sensitivity', 0) > 3:
        adjusted_score += 10  # Combined pain indicators

    return min(100, adjusted_score)

def get_symptom_explanations(symptoms):
    """Generate SHAP-like explanations for symptom contributions"""
    explanations = []

    for symptom, weight in SYMPTOM_WEIGHTS.items():
        value = symptoms.get(symptom, 0)
        if value > 0:
            contribution = (value / 5.0) * 100 * weight
            impact = "high" if contribution > 15 else "medium" if contribution > 8 else "low"

            explanations.append({
                'symptom': symptom.replace('_', ' ').title(),
                'contribution': round(contribution, 1),
                'impact': impact,
                'description': get_symptom_description(symptom, value)
            })

    # Sort by contribution
    explanations.sort(key=lambda x: x['contribution'], reverse=True)

    return explanations

def get_symptom_description(symptom, value):
    """Get textual description for symptom contribution"""
    descriptions = {
        'tooth_sensitivity': f"High sensitivity (level {value}) indicates potential enamel erosion and early decay.",
        'pain_while_chewing': f"Pain during chewing (level {value}) suggests possible cavity development or gum issues.",
        'visible_discoloration': f"Visible discoloration (level {value}) is a strong indicator of plaque buildup and decay.",
        'bad_breath': f"Persistent bad breath (level {value}) may indicate bacterial growth and poor oral hygiene.",
        'gum_swelling': f"Gum swelling (level {value}) suggests inflammation and potential gum disease.",
        'food_stuck': f"Food frequently getting stuck (level {value}) indicates possible cavities or alignment issues.",
        'toothache_duration': f"Toothache duration of {value} days suggests ongoing decay or infection.",
        'cavities_present': f"Presence of cavities (level {value}) is a direct sign of dental caries.",
        'gum_bleeding': f"Gum bleeding (level {value}) indicates gum inflammation or disease.",
        'jaw_ear_pain': f"Jaw or ear pain (level {value}) may indicate advanced decay affecting nerves."
    }

    return descriptions.get(symptom, f"{symptom.replace('_', ' ').title()} at level {value} contributes to overall risk.")

def get_severity_level(score):
    """Determine severity level based on score"""
    for level, data in SEVERITY_LEVELS.items():
        if data['range'][0] <= score <= data['range'][1]:
            return level
    return 'mild'

def generate_causal_impact_data(symptoms):
    """Generate data for causal impact visualization"""
    nodes = []
    edges = []

    # Add root causes
    nodes.append({'id': 'poor_hygiene', 'label': 'Poor Oral Hygiene', 'group': 'cause'})
    nodes.append({'id': 'plaque_buildup', 'label': 'Plaque Buildup', 'group': 'cause'})
    nodes.append({'id': 'gum_disease', 'label': 'Gum Disease', 'group': 'cause'})

    # Add symptoms as effects
    for symptom in SYMPTOM_WEIGHTS.keys():
        value = symptoms.get(symptom, 0)
        if value > 0:
            nodes.append({
                'id': symptom,
                'label': symptom.replace('_', ' ').title(),
                'group': 'symptom',
                'value': value
            })

    # Add causal relationships
    for cause, effects in CAUSAL_RELATIONSHIPS.items():
        for effect in effects:
            if effect in symptoms and symptoms[effect] > 0:
                edges.append({'from': cause, 'to': effect, 'arrows': 'to'})

    return {'nodes': nodes, 'edges': edges}

def generate_cure_effectiveness_data(symptoms):
    """Generate data for cure effectiveness visualization"""
    effectiveness_data = []

    # Simulate effectiveness of different interventions
    interventions = [
        {'name': 'Improve Brushing', 'effectiveness': 25, 'target_symptoms': ['bad_breath', 'gum_swelling', 'gum_bleeding']},
        {'name': 'Fluoride Treatment', 'effectiveness': 35, 'target_symptoms': ['tooth_sensitivity', 'visible_discoloration', 'cavities_present']},
        {'name': 'Professional Cleaning', 'effectiveness': 30, 'target_symptoms': ['food_stuck', 'gum_swelling', 'gum_bleeding']},
        {'name': 'Dental Restoration', 'effectiveness': 45, 'target_symptoms': ['cavities_present', 'toothache_duration', 'jaw_ear_pain']},
        {'name': 'Pain Management', 'effectiveness': 20, 'target_symptoms': ['pain_while_chewing', 'toothache_duration', 'jaw_ear_pain']}
    ]

    for intervention in interventions:
        # Calculate effectiveness based on relevant symptoms
        relevant_symptoms = [s for s in intervention['target_symptoms'] if symptoms.get(s, 0) > 2]
        if relevant_symptoms:
            avg_relevance = sum(symptoms.get(s, 0) for s in relevant_symptoms) / len(relevant_symptoms)
            adjusted_effectiveness = (intervention['effectiveness'] * avg_relevance) / 5
        else:
            adjusted_effectiveness = intervention['effectiveness'] * 0.3

        effectiveness_data.append({
            'intervention': intervention['name'],
            'effectiveness': round(adjusted_effectiveness, 1)
        })

    # Sort by effectiveness
    effectiveness_data.sort(key=lambda x: x['effectiveness'], reverse=True)

    return effectiveness_data

if __name__ == '__main__':
    # Get port from environment variable (for Render deployment) or use default
    port = int(os.environ.get('PORT', 5000))
    # Bind to 0.0.0.0 for Render deployment
    app.run(host='0.0.0.0', port=port, debug=True)
