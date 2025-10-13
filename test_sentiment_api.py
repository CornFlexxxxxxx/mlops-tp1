import requests

BASE_URL = "http://localhost:8000"

print("🧪 Testing Sentiment Analysis API\n")

# Test 1: Health check
print("1️⃣ Health Check")
response = requests.get(f"{BASE_URL}/health")
print(f"   Status: {response.json()['status']}\n")

# Test 2: Positive sentiment
print("2️⃣ Positive Text")
response = requests.post(
    f"{BASE_URL}/analyze",
    json={"text": "This movie is absolutely amazing! I loved every minute of it!"}
)
result = response.json()
print(f"   Text: {result['text']}")
print(f"   Sentiment: {result['sentiment']}")
print(f"   Confidence: {result['confidence']}\n")

# Test 3: Negative sentiment
print("3️⃣ Negative Text")
response = requests.post(
    f"{BASE_URL}/analyze",
    json={"text": "This is the worst product I've ever bought. Total waste of money."}
)
result = response.json()
print(f"   Text: {result['text']}")
print(f"   Sentiment: {result['sentiment']}")
print(f"   Confidence: {result['confidence']}\n")

# Test 4: Batch analysis
print("4️⃣ Batch Analysis")
response = requests.post(
    f"{BASE_URL}/analyze/batch",
    json={
        "texts": [
            "I'm so happy today!",
            "This makes me sad.",
            "It's okay, I guess."
        ]
    }
)
results = response.json()['results']
for i, result in enumerate(results, 1):
    print(f"   {i}. {result['sentiment']}: {result['text']}")