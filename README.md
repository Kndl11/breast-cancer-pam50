# Breast Cancer Subtype Assistant: Classifying and Explaining PAM50 Profiles

## Project description

**Question we want to answer:** *Given the expression of the 50 PAM50 genes, which breast cancer subtype is a sample most similar to, and how can that result, its confidence and its limits be explained in plain language?*

This project has two parts. First, a classifier uses the expression of the 50 PAM50 genes to find the most similar breast cancer subtype (Luminal A, Luminal B, Her2 or Basal) for a sample. Second, a fine-tuned Qwen3 language model explains the result, how confident the classifier is, and what the result cannot tell us, in plain language. Users enter a patient ID to look up the prediction for that record, and can then ask basic follow-up questions about the result and about breast cancer subtypes in general.

**Audience:** people who want to understand what breast cancer subtypes mean.

> **Note:** this is an educational project and does not replace medical advice. Results should always be discussed with a care team.

![Project overview slide](breast-cancer-pam50/images/pitch.png)
