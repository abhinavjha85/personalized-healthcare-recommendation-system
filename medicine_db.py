"""
Medicine & Advice Recommendation Database
-------------------------------------------
Maps a predicted disease to a list of common medicines and self-care advice.
Covers the most frequent diseases in the training dataset. For any disease
not explicitly listed, a safe generic fallback is returned.

NOTE: This is for an academic/demo project only. It is NOT medical advice.
"""

MEDICINE_DB = {
    'Influenza': {
        'medicines': ['Oseltamivir (Tamiflu) 75mg - twice daily for 5 days',
                      'Acetaminophen 500mg - every 6 hours for fever',
                      'Ibuprofen 400mg - every 8 hours for body ache'],
        'advice': ['Rest for 7-10 days', 'Drink 8-10 glasses of water daily',
                   'Isolate to avoid spreading infection', 'Monitor temperature twice a day']
    },
    'Asthma': {
        'medicines': ['Albuterol inhaler - 2 puffs every 4-6 hours as needed',
                      'Fluticasone 110mcg - 2 puffs twice daily',
                      'Montelukast 10mg - once daily at bedtime'],
        'advice': ['Avoid smoke, dust and pollen', 'Practice breathing exercises',
                   'Keep a rescue inhaler accessible', 'Track peak-flow readings']
    },
    'Diabetes': {
        'medicines': ['Metformin 500mg - twice daily with meals',
                      'Insulin as prescribed by physician',
                      'Blood glucose test strips for monitoring'],
        'advice': ['Follow a low-carb, high-fiber diet', 'Exercise 30 minutes daily',
                   'Test blood sugar regularly', 'Inspect feet daily for injuries']
    },
    'Hypertension': {
        'medicines': ['Lisinopril 10mg - once daily in morning',
                      'Amlodipine 5mg - once daily',
                      'Losartan 50mg - once daily'],
        'advice': ['Reduce salt intake to under 1500mg/day', 'Exercise 30-45 min daily',
                   'Monitor blood pressure daily', 'Avoid alcohol and smoking']
    },
    'Pneumonia': {
        'medicines': ['Amoxicillin 500mg - three times daily for 7-10 days',
                      'Azithromycin 500mg - once daily for 5 days',
                      'Acetaminophen for fever control'],
        'advice': ['Complete the full antibiotic course', 'Drink warm fluids frequently',
                   'Take bed rest for 1-2 weeks', 'Seek help if breathing worsens']
    },
    'Common Cold': {
        'medicines': ['Acetaminophen 500mg - every 6 hours',
                      'Pseudoephedrine 30mg - every 6 hours',
                      'Vitamin C 1000mg - once daily'],
        'advice': ['Stay hydrated with warm liquids', 'Get extra sleep',
                   'Wash hands frequently', 'Usually resolves in 7-10 days']
    },
    'Bronchitis': {
        'medicines': ['Albuterol inhaler - 2 puffs every 4-6 hrs',
                      'Dextromethorphan cough syrup as needed',
                      'Prednisone 20mg - once daily for 5 days (if prescribed)'],
        'advice': ['Use a warm-mist humidifier', 'Avoid smoking and irritants',
                   'Drink warm tea with honey', 'See a doctor if fever persists beyond 3 days']
    },
    'Depression': {
        'medicines': ['Sertraline (Zoloft) 50mg - once daily',
                      'Fluoxetine (Prozac) 20mg - morning dose'],
        'advice': ['Weekly counselling / therapy is important', 'Join a support group',
                   'Exercise daily', 'Maintain a regular 7-8 hour sleep schedule',
                   'Seek immediate help in case of crisis']
    },
    'Stroke': {
        'medicines': ['EMERGENCY: call for medical help immediately',
                      'Aspirin 325mg only if instructed by a professional',
                      'tPA - hospital administered, time critical (<4.5 hrs)'],
        'advice': ['This is a medical emergency - go to hospital immediately',
                   'Watch for Face drooping, Arm weakness, Speech difficulty (FAST)',
                   'Do not give food or water to the patient', 'Rehabilitation required after recovery']
    },
    'Anxiety Disorders': {
        'medicines': ['Sertraline 50mg - once daily',
                      'Buspirone 10mg - twice daily'],
        'advice': ['Practice deep breathing / relaxation techniques', 'Limit caffeine and alcohol',
                   'Maintain 7-8 hours of sleep', 'Cognitive Behavioural Therapy (CBT) is effective']
    },
    'Osteoporosis': {
        'medicines': ['Calcium carbonate 500mg - twice daily',
                      'Vitamin D3 1000 IU - once daily',
                      'Alendronate 70mg - once weekly (if prescribed)'],
        'advice': ['Weight-bearing exercise regularly', 'Ensure adequate calcium & vitamin D intake',
                   'Avoid smoking and excess alcohol', 'Take precautions to prevent falls']
    },
    'Migraine': {
        'medicines': ['Sumatriptan 50mg - at onset of migraine',
                      'Ibuprofen 400mg for pain relief',
                      'Propranolol for prevention (if frequent episodes)'],
        'advice': ['Rest in a dark, quiet room', 'Identify and avoid personal triggers',
                   'Stay hydrated', 'Maintain a regular sleep schedule']
    },
    'Hyperthyroidism': {
        'medicines': ['Methimazole - as prescribed by endocrinologist',
                      'Beta-blockers for symptom control'],
        'advice': ['Regular thyroid function monitoring', 'Avoid excess iodine intake',
                   'Manage stress levels', 'Follow up with an endocrinologist']
    },
    'Hypothyroidism': {
        'medicines': ['Levothyroxine - once daily on empty stomach'],
        'advice': ['Take medication consistently at the same time daily',
                   'Regular TSH level monitoring', 'Maintain a balanced diet',
                   'Report symptoms of fatigue or weight change to doctor']
    },
    'Eczema': {
        'medicines': ['Hydrocortisone cream - apply to affected area',
                      'Oral antihistamines for itching'],
        'advice': ['Moisturize skin regularly', 'Avoid harsh soaps and long hot showers',
                   'Identify and avoid triggers', 'Wear soft, breathable fabrics']
    },
    'Allergic Rhinitis': {
        'medicines': ['Cetirizine 10mg - once daily',
                      'Fluticasone nasal spray - once daily'],
        'advice': ['Avoid known allergens (dust, pollen, pet dander)',
                   'Keep windows closed during high-pollen days', 'Use air purifiers indoors']
    },
    'Gastroenteritis': {
        'medicines': ['Oral rehydration solution (ORS)',
                      'Loperamide for diarrhea (short term only)'],
        'advice': ['Stay hydrated with fluids and electrolytes', 'Eat bland, easy to digest food (BRAT diet)',
                   'Avoid dairy and fatty foods temporarily', 'Seek care if symptoms persist beyond 2 days']
    },
    'Rheumatoid Arthritis': {
        'medicines': ['NSAIDs (e.g. Ibuprofen) for pain/inflammation',
                      'Methotrexate - as prescribed by rheumatologist'],
        'advice': ['Gentle regular exercise to maintain joint mobility',
                   'Apply hot/cold therapy for pain relief',
                   'Maintain a healthy weight to reduce joint stress']
    },
}

GENERIC_FALLBACK = {
    'medicines': ['No specific medicine data available for this condition in our database.',
                  'Please consult a licensed physician for an accurate prescription.'],
    'advice': ['Schedule an appointment with a healthcare provider',
               'Monitor your symptoms and note any changes',
               'Avoid self-medicating without professional guidance']
}


def get_recommendation(disease: str) -> dict:
    """Return medicines & advice for a given predicted disease name."""
    return MEDICINE_DB.get(disease, GENERIC_FALLBACK)
