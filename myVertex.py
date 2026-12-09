import vertexai
from vertexai.generative_models import GenerativeModel

print("ABC")
vertexai.init(
    project="mein-google-cloud-projekt",
    location="europe-west1"
)

model = GenerativeModel("gemini-2.5-flash")

response = model.generate_content(
    "Erkläre mir künstliche Intelligenz."
)
print("=======")
print(response.text)

if __name__ == "__main__":
    Print("AAAA")
