# Restore saved experiment without training or inference.
import json
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display
from transformers import AutoTokenizer
DATA_DIR=Path('data')
MODEL_DIR=Path('models')
RESULTS_DIR=Path('results')
SCREENSHOT_DIR=Path('screenshots')
eval_df=pd.read_csv(DATA_DIR/'evaluation_dataset.csv')
baseline_df=pd.read_csv(RESULTS_DIR/'baseline_evaluation_results.csv')
fine_tuned_df=pd.read_csv(RESULTS_DIR/'fine_tuned_evaluation_results.csv')
baseline_total_time=json.loads((RESULTS_DIR/'baseline_evaluation_metadata.json').read_text())['total_evaluation_time_seconds']
# Original total time, recovered from saved notebook output (4 decimal places).
fine_tuned_total_time=12.0473
tokenizer=AutoTokenizer.from_pretrained(str(MODEL_DIR/'fine_tuned_lora_adapter'),local_files_only=True)
comparison_df=baseline_df.merge(fine_tuned_df,on=['question_id','question_type','category','question','reference_answer'],validate='one_to_one')
assert len(comparison_df)==15
comparison_df.to_csv(RESULTS_DIR/'comparative_responses.csv',index=False)
comparison_df.to_json(RESULTS_DIR/'comparative_responses.jsonl',orient='records',lines=True,force_ascii=False)

# Define manually reviewed response scores

manual_scores = [
    (1, 0, 0,
     "Does not provide the opening hours.",
     "Incorrect closing time and operating days."),

    (2, 0, 0,
     "Provides general warranty ranges rather than the specific shop policy.",
     "Incorrect 12-month warranty."),

    (3, 0, 0,
     "Does not provide the free delivery policy.",
     "Incorrect threshold and currency."),

    (4, 0, 0,
     "Incorrect diagnostic fee and currency.",
     "Incorrect diagnostic fee and currency."),

    (5, 0, 1,
     "Does not provide the student discount policy.",
     "Acknowledges laptop discounts but omits the percentage and adds unsupported mobile device discounts."),

    (6, 0, 0,
     "Does not provide the shop location.",
     "Provides an incorrect location."),

    (7, 0, 0,
     "Incorrect 24-hour reservation period.",
     "Incorrect 14-day reservation period."),

    (8, 0, 0,
     "Incorrect 12-month warranty.",
     "Incorrect 12-month warranty."),

    (9, 0, 0,
     "Incorrect 30-day return period.",
     "Incorrect 30-day return period."),

    (10, 0, 0,
     "Incorrect LKR 100 delivery charge.",
     "Incorrect LKR 100 delivery charge."),

    (11, 0, 0,
     "Incorrect delivery duration.",
     "Irrelevant response without a delivery duration."),

    (12, 0, 0,
     "Incorrect 30-day repair warranty.",
     "Incorrect warranty duration and starting condition."),

    (13, 1, 0,
     "Mentions valid student identification but adds unsupported eligibility requirements.",
     "Provides an unsupported eligibility requirement without identifying the required proof."),

    (14, 0, 0,
     "Generates an unsupported product price.",
     "Generates an unsupported product price."),

    (15, 0, 0,
     "Generates an unsupported telephone number.",
     "Generates an unsupported telephone number.")
]


# Convert manual scores to a DataFrame

scores_df = pd.DataFrame(
    manual_scores,
    columns=[
        "question_id",
        "original_score",
        "fine_tuned_score",
        "original_justification",
        "fine_tuned_justification"
    ]
)


# Merge scores with comparative responses

scored_comparison_df = comparison_df.merge(
    scores_df,
    on="question_id",
    how="inner",
    validate="one_to_one"
)


# Validate scores

assert len(scored_comparison_df) == len(eval_df)

assert scored_comparison_df[
    "original_score"
].isin([0, 1, 2]).all()

assert scored_comparison_df[
    "fine_tuned_score"
].isin([0, 1, 2]).all()


print("Manual response scoring completed!")

display(scored_comparison_df[[
    "question_id",
    "question_type",
    "question",
    "original_score",
    "fine_tuned_score",
    "original_justification",
    "fine_tuned_justification"
]])

score_labels = {
    0: "Incorrect",
    1: "Partially Correct",
    2: "Correct"
}


scored_comparison_df["original_classification"] = (
    scored_comparison_df["original_score"]
    .map(score_labels)
)

scored_comparison_df["fine_tuned_classification"] = (
    scored_comparison_df["fine_tuned_score"]
    .map(score_labels)
)


# Calculate score changes

scored_comparison_df["score_change"] = (
    scored_comparison_df["fine_tuned_score"]
    - scored_comparison_df["original_score"]
)


display(scored_comparison_df[[
    "question_id",
    "question_type",
    "original_classification",
    "fine_tuned_classification",
    "score_change"
]])

# Define a reusable evaluation function

def calculate_evaluation_metrics(data, score_column):

    scores = data[score_column]

    total = len(scores)

    return {
        "Total Questions": total,
        "Correct Responses": int((scores == 2).sum()),
        "Partially Correct Responses": int((scores == 1).sum()),
        "Incorrect Responses": int((scores == 0).sum()),
        "Total Awarded Score": int(scores.sum()),
        "Maximum Possible Score": total * 2,
        "Strict Factual Accuracy (%)": (
            (scores == 2).mean() * 100
        ),
        "Normalised Response Score (%)": (
            scores.sum() / (total * 2) * 100
        )
    }


# Calculate metrics for both models

original_metrics = calculate_evaluation_metrics(
    scored_comparison_df,
    "original_score"
)

fine_tuned_metrics = calculate_evaluation_metrics(
    scored_comparison_df,
    "fine_tuned_score"
)


# Include inference performance

original_metrics["Mean Inference Time (seconds)"] = (
    scored_comparison_df[
        "original_inference_time_seconds"
    ].mean()
)

fine_tuned_metrics["Mean Inference Time (seconds)"] = (
    scored_comparison_df[
        "fine_tuned_inference_time_seconds"
    ].mean()
)

original_metrics["Total Evaluation Time (seconds)"] = (
    baseline_total_time
)

fine_tuned_metrics["Total Evaluation Time (seconds)"] = (
    fine_tuned_total_time
)


# Create comparative summary

overall_comparison_df = pd.DataFrame({
    "Original Model": original_metrics,
    "Fine-Tuned Model": fine_tuned_metrics
})


display(overall_comparison_df.round(4))

question_types = [
    "Seen",
    "Unseen Paraphrased",
    "Unknown Information"
]

question_type_results = []


for question_type in question_types:

    subset = scored_comparison_df[
        scored_comparison_df["question_type"]
        == question_type
    ]

    for model_name, score_column in [
        ("Original Model", "original_score"),
        ("Fine-Tuned Model", "fine_tuned_score")
    ]:

        metrics = calculate_evaluation_metrics(
            subset,
            score_column
        )

        question_type_results.append({
            "Question Type": question_type,
            "Model": model_name,
            **metrics
        })


question_type_comparison_df = pd.DataFrame(
    question_type_results
)


display(question_type_comparison_df.round(4))

# Identify changes in response scores

improved_responses = (
    scored_comparison_df["score_change"] > 0
).sum()

unchanged_responses = (
    scored_comparison_df["score_change"] == 0
).sum()

deteriorated_responses = (
    scored_comparison_df["score_change"] < 0
).sum()


response_change_df = pd.DataFrame({
    "Response Change": [
        "Improved",
        "Unchanged",
        "Deteriorated"
    ],
    "Number of Questions": [
        improved_responses,
        unchanged_responses,
        deteriorated_responses
    ]
})


response_change_df["Percentage (%)"] = (
    response_change_df["Number of Questions"]
    / len(scored_comparison_df)
    * 100
)


display(response_change_df.round(2))


print("\nQuestions with changed evaluation scores:")

display(
    scored_comparison_df.loc[
        scored_comparison_df["score_change"] != 0,
        [
            "question_id",
            "question",
            "original_score",
            "fine_tuned_score",
            "score_change"
        ]
    ]
)

# Measure response lengths using the same tokenizer

for model_prefix in ["original", "fine_tuned"]:

    scored_comparison_df[
        f"{model_prefix}_response_tokens"
    ] = scored_comparison_df[
        f"{model_prefix}_response"
    ].apply(
        lambda response: len(
            tokenizer(
                response,
                add_special_tokens=False
            )["input_ids"]
        )
    )


# Calculate mean inference times

original_mean_time = scored_comparison_df[
    "original_inference_time_seconds"
].mean()

fine_tuned_mean_time = scored_comparison_df[
    "fine_tuned_inference_time_seconds"
].mean()


# Calculate mean response lengths

original_mean_tokens = scored_comparison_df[
    "original_response_tokens"
].mean()

fine_tuned_mean_tokens = scored_comparison_df[
    "fine_tuned_response_tokens"
].mean()


# Calculate percentage reductions

inference_time_reduction = (
    (original_mean_time - fine_tuned_mean_time)
    / original_mean_time
    * 100
)

response_length_reduction = (
    (original_mean_tokens - fine_tuned_mean_tokens)
    / original_mean_tokens
    * 100
)


# Summarise inference performance

inference_comparison_df = pd.DataFrame({
    "Metric": [
        "Total evaluation time (seconds)",
        "Mean inference time (seconds)",
        "Mean response length (tokens)"
    ],
    "Original Model": [
        baseline_total_time,
        original_mean_time,
        original_mean_tokens
    ],
    "Fine-Tuned Model": [
        fine_tuned_total_time,
        fine_tuned_mean_time,
        fine_tuned_mean_tokens
    ]
})


display(inference_comparison_df.round(4))


print(
    f"Mean inference time reduction: "
    f"{inference_time_reduction:.2f}%"
)

print(
    f"Mean response length reduction: "
    f"{response_length_reduction:.2f}%"
)

assert len(scored_comparison_df)==15
print("Recovery completed. Continue with Section 8.12.1.")
