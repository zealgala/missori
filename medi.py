# 10. Medical Diagnosis Expert System
# A simple rule based system: each disease has a list of symptoms (the rule).
# The user answers y or n for each symptom. The disease with the best match is shown.
# This is only a classroom example and not real medical advice.

DISEASES = {
    "Common Cold": ["runny nose", "sneezing", "sore throat", "cough", "mild fever"],
    "Flu": ["high fever", "body ache", "cough", "tiredness", "headache"],
    "Malaria": ["high fever", "chills", "sweating", "headache", "vomiting"],
    "Dengue": ["high fever", "skin rash", "joint pain", "headache", "vomiting"],
    "Typhoid": ["mild fever", "stomach pain", "weakness", "headache", "loss of appetite"],
}


def get_all_symptoms(diseases):
    symptoms = []
    for name in diseases:
        for symptom in diseases[name]:
            if symptom not in symptoms:
                symptoms.append(symptom)
    return symptoms


def ask_symptoms(symptoms):
    present = []
    for symptom in symptoms:
        answer = input("Do you have " + symptom + "? (y/n): ").strip().lower()
        if answer == "y" or answer == "yes":
            present.append(symptom)
    return present


def match_percent(disease_symptoms, present):
    matched = 0
    for symptom in disease_symptoms:
        if symptom in present:
            matched = matched + 1
    return matched * 100 / len(disease_symptoms)


def diagnose(diseases, present):
    best_name = ""
    best_percent = 0
    for name in diseases:
        percent = match_percent(diseases[name], present)
        print(name, ":", round(percent), "% match")
        if percent > best_percent:
            best_percent = percent
            best_name = name
    return [best_name, best_percent]


print("Answer y or n for each question")
symptoms = get_all_symptoms(DISEASES)
present = ask_symptoms(symptoms)
print()
if len(present) == 0:
    print("No symptoms entered, so no diagnosis")
else:
    result = diagnose(DISEASES, present)
    print()
    if result[1] >= 50:
        print("Most likely:", result[0])
    else:
        print("No clear diagnosis. Please see a doctor")
    print("(This is only a demo program, not medical advice)")
