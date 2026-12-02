import pandas as pd
from tkinter import Tk, filedialog

# Select CSV File
root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Prompt Evaluation CSV",
    filetypes=[("CSV Files", "*.csv")]
)

if not file_path:
    print("No CSV file selected!")
    raise SystemExit

# Read Dataset
df = pd.read_csv(file_path)


def evaluate_prompt(prompt):

    text = str(prompt).lower()

    features = {
        "Role": any(word in text for word in ["act as", "you are"]),

        "Context": any(word in text for word in [
            "student", "manager", "college", "project", "report"
        ]),

        "Clear task": any(word in text for word in [
            "explain", "draft", "review", "summarize", "compare"
        ]),

        "Constraints": any(word in text for word in [
            "words", "bullet", "under", "three", "five"
        ]),

        "Output format": any(word in text for word in [
            "table", "subject", "bullet points", "example"
        ])
    }

    return sum(features.values()), features


print("----- PROMPT DESIGN AND EVALUATION -----")

for _, row in df.iterrows():

    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])

    improved_score, features = evaluate_prompt(
        row["Improved_Prompt"]
    )

    print(
        f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}"
    )

    print("Weak prompt score :", weak_score, "/5")

    print("Improved prompt score :", improved_score, "/5")

    print(
        "Satisfied features :",
        ", ".join(k for k, v in features.items() if v)
    )

    print(
        "Evaluation :",
        "Improved" if improved_score > weak_score else "Needs review"
    )


# Calculate Scores
df["Weak_Score"] = df["Weak_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

df["Improved_Score"] = df["Improved_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)


# Overall Summary
print("\n----- OVERALL SUMMARY -----")

print(
    "Average weak prompt score :",
    round(df["Weak_Score"].mean(), 2)
)

print(
    "Average improved prompt score:",
    round(df["Improved_Score"].mean(), 2)
)

print("\nEvaluation Completed Successfully!")
