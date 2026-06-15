# ============================================================
# DISEASE DATABASE - Complete medical knowledge base
# ============================================================

DISEASE_DATA = {
    "Flu (Influenza)": {
        "symptoms": ["fever", "cough", "sore throat", "body aches", "headache", "fatigue", "chills", "runny nose", "sneezing"],
        "description": "Influenza is a contagious respiratory illness caused by influenza viruses that infect the nose, throat, and sometimes the lungs.",
        "causes": [
            "Influenza A, B, or C virus infection",
            "Close contact with infected person",
            "Touching contaminated surfaces",
            "Breathing in virus-laden droplets"
        ],
        "precautions": [
            "Get annual flu vaccine",
            "Wash hands frequently",
            "Avoid close contact with sick people",
            "Cover mouth when coughing or sneezing",
            "Stay home when sick"
        ],
        "medicines": ["Oseltamivir (Tamiflu)", "Zanamivir (Relenza)", "Paracetamol", "Ibuprofen", "Antihistamines"],
        "diet": [
            "Drink plenty of fluids (water, broth, juice)",
            "Eat warm soups and broths",
            "Consume vitamin C rich foods (oranges, lemons)",
            "Ginger and turmeric tea",
            "Rest and avoid alcohol"
        ],
        "severity": "Moderate",
        "contagious": True
    },
    "Common Cold": {
        "symptoms": ["runny nose", "sneezing", "sore throat", "mild cough", "congestion", "mild fatigue", "mild fever"],
        "description": "The common cold is a viral infection of the upper respiratory tract. It is the most common infectious disease in humans.",
        "causes": [
            "Rhinovirus (most common cause)",
            "Coronavirus strains",
            "Contact with infected surfaces",
            "Airborne transmission"
        ],
        "precautions": [
            "Wash hands regularly",
            "Avoid touching face",
            "Stay away from infected individuals",
            "Boost immunity with healthy lifestyle"
        ],
        "medicines": ["Antihistamines", "Decongestants", "Cough suppressants", "Paracetamol", "Throat lozenges"],
        "diet": [
            "Hot chicken soup",
            "Honey and lemon tea",
            "Garlic-rich foods",
            "Zinc-rich foods (pumpkin seeds, chickpeas)",
            "Vitamin C supplements"
        ],
        "severity": "Mild",
        "contagious": True
    },
    "Diabetes": {
        "symptoms": ["frequent urination", "excessive thirst", "fatigue", "blurred vision", "slow healing wounds", "tingling hands", "unexplained weight loss", "increased hunger"],
        "description": "Diabetes is a chronic disease that occurs either when the pancreas does not produce enough insulin or when the body cannot effectively use the insulin it produces.",
        "causes": [
            "Insulin resistance (Type 2)",
            "Autoimmune destruction of beta cells (Type 1)",
            "Genetic factors",
            "Obesity and sedentary lifestyle",
            "Hormonal imbalances"
        ],
        "precautions": [
            "Monitor blood sugar regularly",
            "Maintain healthy weight",
            "Exercise regularly (30 mins/day)",
            "Follow diabetic diet strictly",
            "Regular medical checkups",
            "Foot care and hygiene"
        ],
        "medicines": ["Metformin", "Insulin injections", "Glipizide", "Sitagliptin (Januvia)", "Empagliflozin"],
        "diet": [
            "Low glycemic index foods",
            "Whole grains (brown rice, oats)",
            "Leafy green vegetables",
            "Lean proteins (fish, chicken)",
            "Avoid sugary drinks and sweets",
            "Small frequent meals"
        ],
        "severity": "High",
        "contagious": False
    },
    "Hypertension": {
        "symptoms": ["headache", "dizziness", "blurred vision", "chest pain", "shortness of breath", "nosebleeds", "fatigue", "pounding heartbeat"],
        "description": "Hypertension (high blood pressure) is a long-term medical condition in which the blood pressure in the arteries is persistently elevated.",
        "causes": [
            "Unhealthy diet (high sodium)",
            "Physical inactivity",
            "Excessive alcohol consumption",
            "Smoking",
            "Stress and anxiety",
            "Genetics and family history",
            "Kidney disease"
        ],
        "precautions": [
            "Monitor blood pressure daily",
            "Reduce salt intake",
            "Exercise regularly",
            "Limit alcohol",
            "Quit smoking",
            "Manage stress through meditation"
        ],
        "medicines": ["Amlodipine", "Lisinopril", "Metoprolol", "Losartan", "Hydrochlorothiazide"],
        "diet": [
            "DASH diet (Dietary Approaches to Stop Hypertension)",
            "Low sodium foods",
            "Potassium-rich foods (bananas, sweet potatoes)",
            "Berries and leafy greens",
            "Whole grains",
            "Limit caffeine intake"
        ],
        "severity": "High",
        "contagious": False
    },
    "Malaria": {
        "symptoms": ["high fever", "chills", "sweating", "headache", "nausea", "vomiting", "body aches", "fatigue", "diarrhea"],
        "description": "Malaria is a life-threatening disease caused by Plasmodium parasites transmitted through the bite of infected female Anopheles mosquitoes.",
        "causes": [
            "Plasmodium falciparum parasite",
            "Plasmodium vivax parasite",
            "Infected mosquito bites",
            "Blood transfusion from infected person",
            "Sharing needles"
        ],
        "precautions": [
            "Use insect repellent",
            "Sleep under mosquito nets",
            "Wear protective clothing",
            "Take antimalarial prophylaxis when traveling",
            "Eliminate stagnant water near home"
        ],
        "medicines": ["Chloroquine", "Artemisinin-based therapy (ACT)", "Quinine", "Doxycycline", "Atovaquone-proguanil"],
        "diet": [
            "High calorie foods to restore energy",
            "Iron-rich foods (spinach, lentils)",
            "Vitamin A foods (carrots, papaya)",
            "Plenty of fluids and oral rehydration",
            "Light easily digestible meals"
        ],
        "severity": "Critical",
        "contagious": False
    },
    "Pneumonia": {
        "symptoms": ["cough with phlegm", "fever", "chills", "shortness of breath", "chest pain", "fatigue", "nausea", "confusion"],
        "description": "Pneumonia is an infection that inflames the air sacs in one or both lungs, which may fill with fluid or pus, causing breathing difficulties.",
        "causes": [
            "Bacterial infection (Streptococcus pneumoniae)",
            "Viral infection (influenza, COVID-19)",
            "Fungal infection",
            "Aspiration of food or liquid",
            "Weakened immune system"
        ],
        "precautions": [
            "Get pneumococcal vaccine",
            "Quit smoking",
            "Maintain good hygiene",
            "Treat respiratory infections promptly",
            "Boost immune system"
        ],
        "medicines": ["Amoxicillin", "Azithromycin", "Levofloxacin", "Ceftriaxone", "Oseltamivir (viral pneumonia)"],
        "diet": [
            "Protein-rich foods for recovery",
            "Honey and warm water",
            "Anti-inflammatory foods (turmeric, ginger)",
            "Vitamin D foods (eggs, fish)",
            "Plenty of warm fluids"
        ],
        "severity": "Critical",
        "contagious": True
    },
    "Gastroenteritis": {
        "symptoms": ["diarrhea", "nausea", "vomiting", "stomach cramps", "fever", "headache", "body aches", "loss of appetite"],
        "description": "Gastroenteritis is inflammation of the stomach and intestines, typically caused by a bacterial or viral infection.",
        "causes": [
            "Norovirus or rotavirus",
            "Bacterial infection (Salmonella, E.coli)",
            "Contaminated food or water",
            "Poor hand hygiene",
            "Parasitic infection"
        ],
        "precautions": [
            "Wash hands thoroughly before eating",
            "Drink clean water",
            "Avoid raw/undercooked food",
            "Proper food storage",
            "Stay home to avoid spreading"
        ],
        "medicines": ["Oral Rehydration Salts (ORS)", "Loperamide", "Ondansetron", "Probiotics", "Metronidazole (bacterial)"],
        "diet": [
            "BRAT diet (Bananas, Rice, Applesauce, Toast)",
            "Clear broths and soups",
            "Plenty of fluids to prevent dehydration",
            "Avoid dairy, fatty, spicy foods",
            "Coconut water for electrolytes"
        ],
        "severity": "Moderate",
        "contagious": True
    },
    "Dengue Fever": {
        "symptoms": ["high fever", "severe headache", "joint pain", "muscle pain", "rash", "fatigue", "nausea", "vomiting", "bleeding gums"],
        "description": "Dengue fever is a mosquito-borne viral disease caused by dengue virus, transmitted by Aedes mosquitoes.",
        "causes": [
            "Dengue virus (DENV 1-4)",
            "Aedes aegypti mosquito bite",
            "Stagnant water breeding mosquitoes",
            "Tropical and subtropical climates"
        ],
        "precautions": [
            "Use mosquito repellent",
            "Wear full-sleeve clothing",
            "Use mosquito nets and screens",
            "Eliminate standing water",
            "Stay in air-conditioned rooms"
        ],
        "medicines": ["Paracetamol (for fever)", "IV Fluids", "Platelet transfusion (severe cases)", "Avoid NSAIDs and aspirin"],
        "diet": [
            "Papaya leaf juice (increases platelets)",
            "Fresh fruit juices",
            "Coconut water",
            "Pomegranate juice",
            "High protein diet",
            "Plenty of water"
        ],
        "severity": "Critical",
        "contagious": False
    },
    "Migraine": {
        "symptoms": ["severe headache", "nausea", "vomiting", "blurred vision", "sensitivity to light", "sensitivity to sound", "dizziness", "fatigue"],
        "description": "Migraine is a neurological condition characterized by intense, debilitating headaches, often accompanied by nausea and sensitivity to light and sound.",
        "causes": [
            "Hormonal changes",
            "Stress and anxiety",
            "Sleep disruption",
            "Certain foods (cheese, chocolate, caffeine)",
            "Bright lights or loud sounds",
            "Strong smells"
        ],
        "precautions": [
            "Identify and avoid triggers",
            "Maintain regular sleep schedule",
            "Stay hydrated",
            "Reduce stress through yoga/meditation",
            "Limit caffeine and alcohol"
        ],
        "medicines": ["Sumatriptan", "Rizatriptan", "Topiramate (preventive)", "Amitriptyline", "Ibuprofen", "Paracetamol"],
        "diet": [
            "Regular meals (avoid skipping)",
            "Stay well hydrated",
            "Magnesium-rich foods (almonds, spinach)",
            "Avoid processed foods and MSG",
            "Limit alcohol and caffeine",
            "Riboflavin (B2) rich foods"
        ],
        "severity": "Moderate",
        "contagious": False
    },
    "Asthma": {
        "symptoms": ["shortness of breath", "wheezing", "cough", "chest tightness", "difficulty breathing at night", "fatigue"],
        "description": "Asthma is a condition where airways narrow and swell, producing extra mucus, making breathing difficult and triggering coughing and wheezing.",
        "causes": [
            "Allergens (pollen, dust mites, pet dander)",
            "Air pollution and smoke",
            "Respiratory infections",
            "Exercise",
            "Cold air",
            "Genetic factors"
        ],
        "precautions": [
            "Avoid known triggers",
            "Keep inhaler accessible",
            "Monitor peak flow regularly",
            "Get annual flu vaccine",
            "Keep environment clean and dust-free"
        ],
        "medicines": ["Salbutamol inhaler", "Budesonide", "Montelukast", "Salmeterol", "Prednisolone (severe attacks)"],
        "diet": [
            "Anti-inflammatory foods (fatty fish, berries)",
            "Vitamin D rich foods",
            "Ginger and turmeric",
            "Avoid sulfites (wine, dried fruits)",
            "Magnesium-rich foods"
        ],
        "severity": "High",
        "contagious": False
    },
    "Typhoid": {
        "symptoms": ["prolonged fever", "headache", "weakness", "abdominal pain", "constipation", "diarrhea", "rash", "loss of appetite"],
        "description": "Typhoid fever is a bacterial infection caused by Salmonella typhi, spread through contaminated food and water.",
        "causes": [
            "Salmonella typhi bacteria",
            "Contaminated food or water",
            "Poor sanitation",
            "Contact with infected person",
            "Consuming raw vegetables"
        ],
        "precautions": [
            "Drink boiled or purified water",
            "Eat properly cooked food",
            "Get typhoid vaccine",
            "Practice good hand hygiene",
            "Avoid street food"
        ],
        "medicines": ["Ciprofloxacin", "Azithromycin", "Ceftriaxone", "Chloramphenicol", "Dexamethasone (severe)"],
        "diet": [
            "High calorie semi-liquid diet",
            "Boiled rice and dal",
            "Ripe bananas",
            "Boiled potatoes",
            "Avoid raw foods and dairy",
            "Plenty of fluids"
        ],
        "severity": "High",
        "contagious": True
    },
    "Anemia": {
        "symptoms": ["fatigue", "weakness", "pale skin", "shortness of breath", "dizziness", "cold hands and feet", "headache", "brittle nails"],
        "description": "Anemia is a condition in which you lack enough healthy red blood cells to carry adequate oxygen to your body's tissues.",
        "causes": [
            "Iron deficiency",
            "Vitamin B12 or folate deficiency",
            "Chronic blood loss",
            "Bone marrow problems",
            "Inherited disorders (sickle cell)",
            "Chronic disease"
        ],
        "precautions": [
            "Regular blood count monitoring",
            "Iron-rich diet",
            "Vitamin C to enhance iron absorption",
            "Treat underlying conditions",
            "Avoid excessive tea/coffee with meals"
        ],
        "medicines": ["Iron supplements (Ferrous sulfate)", "Vitamin B12 injections", "Folic acid", "Erythropoietin", "Blood transfusion (severe)"],
        "diet": [
            "Iron-rich foods (spinach, lentils, red meat)",
            "Vitamin C foods (citrus, bell peppers)",
            "Vitamin B12 foods (eggs, dairy, fish)",
            "Folate-rich foods (leafy greens)",
            "Avoid calcium with iron meals"
        ],
        "severity": "Moderate",
        "contagious": False
    },
    "COVID-19": {
        "symptoms": ["fever", "cough", "shortness of breath", "fatigue", "loss of taste", "loss of smell", "sore throat", "body aches", "diarrhea", "headache"],
        "description": "COVID-19 is an infectious disease caused by the SARS-CoV-2 coronavirus, primarily affecting the respiratory system.",
        "causes": [
            "SARS-CoV-2 virus",
            "Airborne transmission",
            "Droplet spread from coughing/sneezing",
            "Contact with contaminated surfaces",
            "Close contact with infected person"
        ],
        "precautions": [
            "Get vaccinated",
            "Wear mask in crowded places",
            "Maintain social distancing",
            "Wash hands frequently",
            "Isolate if symptomatic",
            "Ensure good ventilation"
        ],
        "medicines": ["Antiviral medications (Paxlovid)", "Remdesivir (severe)", "Dexamethasone (hospitalized)", "Paracetamol", "Monoclonal antibodies"],
        "diet": [
            "Zinc-rich foods (seeds, legumes)",
            "Vitamin C and D foods",
            "Probiotic foods (yogurt)",
            "Anti-inflammatory diet",
            "Plenty of warm fluids",
            "Ginger and turmeric"
        ],
        "severity": "Critical",
        "contagious": True
    },
    "Arthritis": {
        "symptoms": ["joint pain", "stiffness", "swelling", "reduced range of motion", "fatigue", "redness around joints", "weakness"],
        "description": "Arthritis is inflammation of one or more joints, causing pain and stiffness that can worsen with age.",
        "causes": [
            "Wear and tear of cartilage (osteoarthritis)",
            "Autoimmune disorder (rheumatoid)",
            "Joint injury",
            "Infection",
            "Uric acid crystals (gout)",
            "Genetics"
        ],
        "precautions": [
            "Maintain healthy weight",
            "Exercise regularly (low-impact)",
            "Protect joints during activities",
            "Use hot/cold therapy",
            "Physical therapy"
        ],
        "medicines": ["Ibuprofen", "Naproxen", "Methotrexate (RA)", "Hydroxychloroquine", "Corticosteroid injections", "Biologics"],
        "diet": [
            "Omega-3 fatty acids (salmon, flaxseed)",
            "Anti-inflammatory foods",
            "Turmeric and ginger",
            "Broccoli and leafy greens",
            "Avoid processed foods",
            "Reduce red meat consumption"
        ],
        "severity": "Moderate",
        "contagious": False
    },
    "Chickenpox": {
        "symptoms": ["itchy rash", "blisters", "fever", "headache", "fatigue", "loss of appetite", "sore throat"],
        "description": "Chickenpox is a highly contagious viral infection caused by the varicella-zoster virus, causing an itchy rash with blisters.",
        "causes": [
            "Varicella-zoster virus",
            "Direct contact with rash",
            "Airborne droplets",
            "No prior immunity or vaccination"
        ],
        "precautions": [
            "Varicella vaccine",
            "Avoid contact with infected person",
            "Don't scratch blisters",
            "Keep nails trimmed",
            "Isolate until blisters crust over"
        ],
        "medicines": ["Acyclovir (antiviral)", "Calamine lotion (itch relief)", "Antihistamines", "Paracetamol", "Avoid aspirin in children"],
        "diet": [
            "Soft, cool foods if mouth sores present",
            "Cold yogurt and smoothies",
            "Vitamin A foods",
            "Plenty of fluids",
            "Avoid salty or spicy foods"
        ],
        "severity": "Moderate",
        "contagious": True
    }
}

# All possible symptoms across all diseases
ALL_SYMPTOMS = sorted(list(set([
    symptom 
    for disease in DISEASE_DATA.values() 
    for symptom in disease["symptoms"]
])))

def predict_disease(selected_symptoms):
    """
    Predict diseases based on selected symptoms.
    Returns list of (disease, confidence_score, data) sorted by confidence.
    """
    if not selected_symptoms:
        return []
    
    results = []
    selected_set = set(selected_symptoms)
    
    for disease, data in DISEASE_DATA.items():
        disease_symptoms = set(data["symptoms"])
        
        # Calculate match score
        matching = selected_set.intersection(disease_symptoms)
        
        if not matching:
            continue
        
        # Confidence = weighted average of precision and recall
        precision = len(matching) / len(selected_set)
        recall = len(matching) / len(disease_symptoms)
        
        if precision + recall > 0:
            f1_score = 2 * precision * recall / (precision + recall)
        else:
            f1_score = 0
        
        # Bonus for high recall (most symptoms matched)
        confidence = (f1_score * 0.6 + recall * 0.4) * 100
        
        if confidence > 10:  # Only include if at least 10% confident
            results.append({
                "disease": disease,
                "confidence": round(confidence, 1),
                "matching_symptoms": list(matching),
                "data": data
            })
    
    # Sort by confidence descending
    results.sort(key=lambda x: x["confidence"], reverse=True)
    return results[:5]  # Return top 5
