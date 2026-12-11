# Breast Cancer Subtype Assistant: Classifying and Explaining PAM50 Profiles

## Project description

**Question we want to answer:** *Given the expression of the 50 PAM50 genes, which breast cancer subtype is a sample most similar to, and how can that result, its confidence and its limits be explained in plain language?*

This project has two parts. First, a classifier uses the expression of the 50 PAM50 genes to find the most similar breast cancer subtype (Luminal A, Luminal B, Her2 or Basal) for a sample. Second, a fine-tuned Qwen3 language model explains the result, how confident the classifier is, and what the result cannot tell us, in plain language. Users enter a patient ID to look up the prediction for that record, and can then ask basic follow-up questions about the result and about breast cancer subtypes in general.

**Audience:** people who want to understand what breast cancer subtypes mean.

> **Note:** this is an educational project and does not replace medical advice. Results should always be discussed with a care team.

![Project overview slide](images/Pitch.png)

## Project plan and timeline

The project was developed over three working sessions across two consecutive days.

### Day 1 – Morning (Starting at 11:00 AM)
**Project planning and initial development**
- Defined the project's objectives, scope, and expected deliverables.
- Reviewed the PAM50 dataset and identified the relevant gene expression features.
- Established the classification approach and the four breast cancer subtypes.
- Divided the project into its main components: data classification, medical knowledge preparation, and language model development.

### Day 1 – Afternoon
**Model development and integration**
- Processed the dataset and prepared the features for classification.
- Developed and evaluated the breast cancer subtype classifier.
- Prepared the medical knowledge and educational information required by the language model.
- Worked on fine-tuning Qwen3-0.6B to generate accessible explanations.
- Connected the classifier's predictions with the language model.

### Day 2 – Morning
**Testing, refinement, and final deliverables**
- Tested the complete workflow using patient IDs.
- Reviewed classification predictions and confidence scores.
- Evaluated the language model's explanations and its ability to handle follow-up questions.
- Refined the documentation and project presentation.
- Prepared the GitHub repository and final project deliverables.

### Main deliverables
- A breast cancer subtype classification model.
- A fine-tuned Qwen3-0.6B explanatory assistant.
- An integrated workflow connecting predictions with natural-language explanations.
- Project documentation, testing results, and presentation materials.
