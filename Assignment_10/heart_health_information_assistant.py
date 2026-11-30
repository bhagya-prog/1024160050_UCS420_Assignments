#Roll No.: 1024160050
import re
import nltk
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import gradio as gr

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

print("NLP resources loaded successfully.")


data = [
    ("What is normal blood pressure?", "blood_pressure"),
    ("How can I lower high blood pressure?", "blood_pressure"),
    ("Explain hypertension in simple words", "blood_pressure"),
    ("What does a BP reading mean?", "blood_pressure"),
    ("How often should blood pressure be checked?", "blood_pressure"),
    ("Can stress increase blood pressure?", "blood_pressure"),
    ("What is low blood pressure?", "blood_pressure"),
    ("How can I monitor my BP at home?", "blood_pressure"),

    ("What are common signs of heart disease?", "symptoms"),
    ("Why do I sometimes feel heart palpitations?", "symptoms"),
    ("What causes an irregular heartbeat?", "symptoms"),
    ("Can heart problems cause tiredness?", "symptoms"),
    ("What are the symptoms of arrhythmia?", "symptoms"),
    ("Why do some people experience dizziness with heart problems?", "symptoms"),
    ("What is a heart murmur?", "symptoms"),
    ("Can swollen ankles be related to heart problems?", "symptoms"),

    ("How can I prevent heart disease?", "prevention"),
    ("What habits help maintain a healthy heart?", "prevention"),
    ("How does quitting smoking protect the heart?", "prevention"),
    ("How important is sleep for heart health?", "prevention"),
    ("How can I reduce my cardiovascular risk?", "prevention"),
    ("What lifestyle changes improve heart health?", "prevention"),
    ("How can regular health checkups help my heart?", "prevention"),
    ("What daily habits are good for the heart?", "prevention"),

    ("What foods are good for heart health?", "diet"),
    ("Which foods contain less saturated fat?", "diet"),
    ("How much salt should I eat for a healthy heart?", "diet"),
    ("Is eating fruits good for the heart?", "diet"),
    ("What is a heart healthy diet?", "diet"),
    ("Which foods contain healthy fats?", "diet"),
    ("How can I reduce cholesterol through food?", "diet"),
    ("Are whole grains good for cardiovascular health?", "diet"),

    ("How much exercise is good for the heart?", "exercise"),
    ("Is walking beneficial for heart health?", "exercise"),
    ("What exercises improve cardiovascular fitness?", "exercise"),
    ("How often should adults exercise each week?", "exercise"),
    ("Can cycling improve heart health?", "exercise"),
    ("Is swimming good cardiovascular exercise?", "exercise"),
    ("How should beginners start exercising for heart health?", "exercise"),
    ("Why is physical activity important for the heart?", "exercise"),

  
    ("Does smoking increase heart disease risk?", "risk_factors"),
    ("Can diabetes increase cardiovascular risk?", "risk_factors"),
    ("How does high cholesterol affect the heart?", "risk_factors"),
    ("Does family history affect heart disease risk?", "risk_factors"),
    ("Can obesity increase heart problems?", "risk_factors"),
    ("How does stress affect cardiovascular health?", "risk_factors"),
    ("Does age affect the risk of heart disease?", "risk_factors"),
    ("Can high blood sugar harm the heart?", "risk_factors"),
]

df = pd.DataFrame(data, columns=["query", "intent"])

print("\nCORPUS SUMMARY")
print("Total queries:", len(df))
print("\nQueries per intent:")
print(df["intent"].value_counts())


taxonomy = {
    "Heart Health Basics": [
        "Blood Pressure",
        "Heart Disease Symptoms"
    ],
    "Healthy Lifestyle": [
        "Preventive Habits",
        "Heart Healthy Diet"
    ],
    "Physical Health": [
        "Exercise and Fitness",
        "Cardiovascular Risk Factors"
    ],
    "Healthcare and Safety": [
        "Screening and Monitoring",
        "Emergency Warning Signs"
    ]
}

print("\nHIERARCHICAL TAXONOMY")
for major_category, subcategories in taxonomy.items():
    print(f"\n{major_category}")
    for subcategory in subcategories:
        print("  └──", subcategory)


domain_concepts = {
    "Heart": "Organ responsible for pumping blood",
    "Blood Pressure": "Force exerted by blood on artery walls",
    "Cholesterol": "Waxy substance found in the blood",
    "Diabetes": "Condition involving elevated blood glucose",
    "Smoking": "Tobacco use that harms cardiovascular health",
    "Exercise": "Physical activity that supports fitness",
    "Diet": "Food and nutrient intake",
    "Obesity": "Excess body fat that may affect health",
    "Stress": "Physical or psychological response to demands",
    "Heart Disease": "Conditions affecting heart structure or function",
    "Blood Vessels": "Vessels that carry blood through the body",
    "Screening": "Tests used to assess health or risk"
}

relationships = [
    ("High blood pressure", "increases risk of", "Heart Disease"),
    ("High cholesterol", "can contribute to", "Artery Plaque"),
    ("Smoking", "increases risk of", "Heart Disease"),
    ("Diabetes", "increases risk of", "Heart Disease"),
    ("Obesity", "can increase risk of", "High Blood Pressure"),
    ("Regular exercise", "supports", "Heart Health"),
    ("Balanced diet", "supports", "Heart Health"),
    ("Excess salt intake", "can raise", "Blood Pressure"),
    ("Chronic stress", "may affect", "Blood Pressure"),
    ("Heart Disease", "can affect", "Blood Vessels"),
    ("Screening", "helps assess", "Cardiovascular Risk"),
    ("Family history", "may increase", "Heart Disease Risk"),
]

print("\nDOMAIN CONCEPTS")
for concept, definition in domain_concepts.items():
    print(f"{concept}: {definition}")

print("\nDOMAIN RELATIONSHIPS")
for subject, relation, obj in relationships:
    print(f"{subject} --{relation}--> {obj}")


stop_words = set(stopwords.words("english"))

stop_words -= {"no", "not", "nor", "never"}

lemmatizer = WordNetLemmatizer()


def preprocess_text(text):
    text = text.lower()

    tokens = re.findall(r"\b[a-z]+\b", text)

    cleaned_tokens = [
        lemmatizer.lemmatize(token)
        for token in tokens
        if token not in stop_words
    ]

    return " ".join(cleaned_tokens)


print("\nPREPROCESSING EXAMPLE")
sample = "How can I reduce the risks of heart diseases?"
print("Original:", sample)
print("Processed:", preprocess_text(sample))


X_train, X_test, y_train, y_test = train_test_split(
    df["query"],
    df["intent"],
    test_size=0.25,
    random_state=42,
    stratify=df["intent"]
)

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            preprocessor=preprocess_text,
            tokenizer=str.split,
            token_pattern=None,
            lowercase=False,
            ngram_range=(1, 2)
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            random_state=42
        )
    )
])

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(
    y_test, y_pred, average="macro", zero_division=0
)
recall = recall_score(
    y_test, y_pred, average="macro", zero_division=0
)
f1 = f1_score(
    y_test, y_pred, average="macro", zero_division=0
)

print("\nMODEL EVALUATION")
print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-score:  {f1:.4f}")

print("\nCLASSIFICATION REPORT")
print(classification_report(
    y_test, y_pred, zero_division=0
))

labels = sorted(df["intent"].unique())

cm = confusion_matrix(
    y_test, y_pred, labels=labels
)

plt.figure(figsize=(9, 6))
sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=labels,
    yticklabels=labels
)
plt.title("Heart Health Assistant - Confusion Matrix")
plt.xlabel("Predicted Intent")
plt.ylabel("Actual Intent")
plt.tight_layout()
plt.show()


knowledge_base = {
    "blood_pressure": {
        "title": "Blood Pressure Information",
        "answer": (
            "Blood pressure measures the force of blood against artery "
            "walls. In adults, a reading below 120/80 mmHg is generally "
            "considered normal. Repeated readings of 130/80 mmHg or "
            "higher may indicate high blood pressure under commonly "
            "used US guidelines. Interpretation can vary by guideline "
            "and individual circumstances. Measure correctly and discuss "
            "repeated high or low readings with a healthcare professional. "
            "Do not change prescribed medication without medical advice."
        )
    },

    "symptoms": {
        "title": "Heart Disease Symptoms",
        "answer": (
            "Possible symptoms of heart problems include chest discomfort, "
            "shortness of breath, palpitations, unusual fatigue, dizziness "
            "and swelling in the legs or ankles. These symptoms can also "
            "have other causes. New, persistent or worsening symptoms "
            "need medical assessment. Sudden or severe symptoms may be "
            "an emergency."
        )
    },

    "prevention": {
        "title": "Heart Disease Prevention",
        "answer": (
            "Helpful habits include avoiding tobacco, being physically "
            "active, eating a balanced diet, getting sufficient sleep, "
            "managing stress, and monitoring blood pressure and cholesterol. "
            "Routine health checkups can help identify risk factors. "
            "No lifestyle change can guarantee prevention."
        )
    },

    "diet": {
        "title": "Heart Healthy Diet",
        "answer": (
            "A heart-supportive eating pattern emphasizes vegetables, "
            "fruits, whole grains, beans, nuts, and appropriate sources "
            "of unsaturated fats. Limit excess sodium, highly processed "
            "foods, added sugars and saturated fats. Individual dietary "
            "needs vary, especially with kidney disease or other medical "
            "conditions, so seek personalized dietary advice when needed."
        )
    },

    "exercise": {
        "title": "Exercise and Heart Health",
        "answer": (
            "For most adults, a common goal is at least 150 minutes of "
            "moderate-intensity aerobic activity each week, or 75 minutes "
            "of vigorous activity, with muscle-strengthening activities "
            "on two days. Start gradually if inactive and adapt activity "
            "to your health and ability. Stop and seek urgent help if "
            "exercise causes chest pain, severe breathlessness or fainting."
        )
    },

    "risk_factors": {
        "title": "Cardiovascular Risk Factors",
        "answer": (
            "Important cardiovascular risk factors include high blood "
            "pressure, high cholesterol, diabetes, tobacco use, physical "
            "inactivity, obesity, age and family history. Some risks can "
            "be reduced through lifestyle changes and appropriate medical "
            "care. A healthcare professional can assess your personal risk."
        )
    }
}

emergency_patterns = [
    r"\bchest pain\b",
    r"\bchest pressure\b",
    r"\bcrushing chest\b",
    r"\bshortness of breath\b",
    r"\bsevere breathlessness\b",
    r"\bdifficulty breathing\b",
    r"\bcannot breathe\b",
    r"\bcan't breathe\b",
    r"\bpassed out\b",
    r"\bfainting\b",
    r"\bunconscious\b",
    r"\bsudden weakness\b",
    r"\bface drooping\b",
    r"\bslurred speech\b",
    r"\bheart attack\b",
    r"\bcardiac arrest\b"
]

heart_domain_terms = {
    "heart", "cardiac", "cardiovascular", "blood pressure",
    "hypertension", "cholesterol", "artery", "arteries",
    "pulse", "heartbeat", "palpitation", "arrhythmia",
    "smoking", "tobacco", "diabetes", "obesity", "exercise",
    "walking", "cycling", "swimming", "diet", "food", "salt",
    "sodium", "fat", "fruit", "vegetable", "sleep", "stress",
    "disease", "blood vessel", "fitness", "screening", "bp",
    "chest", "breathlessness", "dizziness", "ankle", "swelling",
    "family history", "risk", "prevention", "symptom"
}

CONFIDENCE_THRESHOLD = 0.35

def is_emergency(query):
    query = query.lower()
    return any(
        re.search(pattern, query)
        for pattern in emergency_patterns
    )


def is_heart_related(query):
    query_lower = query.lower()

    return any(
        re.search(
            r"\b" + re.escape(term) + r"\b",
            query_lower
        )
        for term in heart_domain_terms
    )


def get_assistant_response(query):
    query = query.strip()

    if not query:
        return (
            "Please enter a question about heart health.",
            "empty_input",
            0.0
        )
    if is_emergency(query):
        return (
            "EMERGENCY WARNING: Your message mentions a possible "
            "medical emergency. If you or someone nearby is experiencing "
            "chest pain, severe breathing difficulty, fainting, or "
            "possible stroke symptoms, contact your local emergency "
            "service immediately. In India, dial 112. Do not wait for "
            "this assistant or rely on it to assess the emergency.",
            "emergency",
            1.0
        )

    if not is_heart_related(query):
        return (
            "I am a Heart Health Information Assistant. I can help with "
            "blood pressure, heart symptoms, prevention, diet, exercise "
            "and cardiovascular risk factors. Please ask a question "
            "related to one of these topics.",
            "unsupported",
            0.0
        )

    probabilities = model.predict_proba([query])[0]
    best_index = probabilities.argmax()

    predicted_intent = model.classes_[best_index]
    confidence = float(probabilities[best_index])

    if confidence < CONFIDENCE_THRESHOLD:
        return (
            "I am not sufficiently confident about the meaning of your "
            "question. Could you rephrase it or ask about blood pressure, "
            "symptoms, prevention, diet, exercise or risk factors?",
            "low_confidence",
            confidence
        )

    answer = knowledge_base[predicted_intent]["answer"]

    response = (
        f"Topic: {knowledge_base[predicted_intent]['title']}\n\n"
        f"{answer}\n\n"
        "Disclaimer: This assistant provides general educational "
        "information, not a diagnosis or a substitute for professional "
        "medical advice."
    )

    return response, predicted_intent, confidence


test_queries = [
    "How can I monitor my BP at home?",
    "What are common signs of heart disease?",
    "What daily habits are good for the heart?",
    "Which foods contain healthy fats?",
    "Is walking beneficial for heart health?",
    "Does smoking increase heart disease risk?",

    "What can I do to keep my ticker healthy?",

    "How do I repair a broken car engine?",

    "Tell me about my heart",

    "I have severe chest pain and difficulty breathing"
]

print("\n" + "=" * 65)
print("ASSIGNMENT TEST CASES")
print("=" * 65)

for query in test_queries:
    answer, intent, confidence = get_assistant_response(query)

    print(f"\nQuery: {query}")
    print(f"Detected category: {intent}")
    print(f"Confidence: {confidence:.3f}")
    print(f"Response: {answer[:350]}")

print("\nTesting complete.")


def chat_function(message, history):
    answer, intent, confidence = get_assistant_response(message)

  
    return (
        f"{answer}\n\n"
        f"[Detected category: {intent} | "
        f"Model confidence: {confidence:.2%}]"
    )


demo = gr.ChatInterface(
    fn=chat_function,
    title="Heart Health Information Assistant",
    description=(
        "UCS420 Cognitive Computing - Assignment 10 | "
        "Roll Number 50 | Ask questions about blood pressure, "
        "symptoms, prevention, diet, exercise or heart disease risks. "
        "Not for emergencies or diagnosis."
    ),
    examples=[
        "How can I lower high blood pressure?",
        "What foods are good for heart health?",
        "How much exercise is good for the heart?",
        "Does smoking increase heart disease risk?",
        "What are common signs of heart disease?"
    ]
)

print("\nLaunching the interactive assistant...")
demo.launch(share=True)
