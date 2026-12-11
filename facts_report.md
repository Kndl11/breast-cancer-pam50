# Facts report

| Cat | Content | Planned | Generated |
|---|---|---|---|
| A | Patient facts (train only) | 97 | 97 |
| B | Subtypes | 160 | 160 |
| C | PAM50 and genes | 70 | 70 |
| D | Uncertainty and safety | 55 | 55 |
| E | Assistant behavior | 45 | 45 |
| F | Glossary / FAQ | 53 | 53 |
| R | Reserve (not generated) | 20 | 0 |
| | **Total** | **500** | **480** |

Remaining budget: 20 (including the 20-fact reserve).
Validation: PASSED

Checks: max 480 + 20 reserve, no test-patient IDs, no unknown IDs, no duplicates, source on every fact, <= 40 words, every patient fact matches patient_predictions.csv.

Status: all facts are Claude drafts and need a human second reader against the source before freezing.

Sources by fact count:

- 137 × Project data: cancer_mama_GEO.csv and patient_predictions.csv (classifier.py, seed 42)
- 95 × Project rules for the assistant (medical safety and scope)
- 45 × Parker JS et al. Supervised risk predictor of breast cancer based on intrinsic subtypes. J Clin Oncol 2009;27(8):1160-7
- 40 × NCBI Gene database (ncbi.nlm.nih.gov/gene)
- 38 × National Cancer Institute. NCI Dictionary of Cancer Terms. cancer.gov
- 22 × Prat A et al. Clinical implications of the intrinsic molecular subtypes of breast cancer. Breast 2015;24 Suppl 2:S26-35
- 17 × National Cancer Institute. Breast Cancer Treatment (PDQ), Health Professional Version. cancer.gov
- 15 × Goldhirsch A et al. St Gallen International Expert Consensus 2013. Ann Oncol 2013;24:2206-23
- 9 × American Cancer Society. Breast Cancer: understanding a diagnosis, treatment and survival rates. cancer.org
- 8 × Perou CM et al. Molecular portraits of human breast tumours. Nature 2000;406:747-52
- 6 × Cancer Genome Atlas Network. Comprehensive molecular portraits of human breast tumours. Nature 2012;490:61-70
- 6 × Prat A, Perou CM. Deconstructing the molecular portraits of breast cancer. Mol Oncol 2011;5(1):5-23
- 5 × Kennecke H et al. Metastatic behavior of breast cancer subtypes. J Clin Oncol 2010;28:3271-7
- 4 × Foulkes WD et al. Triple-negative breast cancer. N Engl J Med 2010;363:1938-48
- 3 × Wallden B et al. Development and verification of the PAM50-based Prosigna breast cancer gene signature assay. BMC Med Genomics 2015;8:54
- 3 × Sorlie T et al. Gene expression patterns of breast carcinomas distinguish tumor subclasses with clinical implications. PNAS 2001;98:10869-74
- 2 × Prat A et al. Prognostic significance of progesterone receptor-positive tumor cells within luminal A breast cancer. J Clin Oncol 2013;31:203-9
- 2 × Pan H et al. 20-year risks of breast-cancer recurrence after stopping endocrine therapy at 5 years. N Engl J Med 2017;377:1836-46
- 2 × Modi S et al. Trastuzumab deruxtecan in previously treated HER2-low advanced breast cancer. N Engl J Med 2022;387:9-20
- 2 × Loibl S et al. Early breast cancer: ESMO Clinical Practice Guideline. Ann Oncol 2024;35:159-82
- 2 × Dent R et al. Triple-negative breast cancer: clinical features and patterns of recurrence. Clin Cancer Res 2007;13:4429-34
- 1 × Finn RS et al. Palbociclib and letrozole in advanced breast cancer (PALOMA-2). N Engl J Med 2016;375:1925-36
- 1 × Johnston SRD et al. Abemaciclib combined with endocrine therapy for high-risk early breast cancer (monarchE). J Clin Oncol 2020;38:3987-98
- 1 × Francis PA et al. Tailoring adjuvant endocrine therapy for premenopausal breast cancer (SOFT/TEXT). N Engl J Med 2018;379:122-37
- 1 × Wolff AC et al. HER2 testing in breast cancer: ASCO/CAP guideline update. J Clin Oncol 2018;36:2105-22
- 1 × von Minckwitz G et al. Trastuzumab emtansine for residual invasive HER2-positive breast cancer (KATHERINE). N Engl J Med 2019;380:617-28
- 1 × Slamon DJ et al. Human breast cancer: correlation of relapse and survival with amplification of the HER-2/neu oncogene. Science 1987;235:177-82
- 1 × Slamon DJ et al. Use of chemotherapy plus a monoclonal antibody against HER2 for metastatic breast cancer. N Engl J Med 2001;344:783-92
- 1 × Nielsen TO et al. Immunohistochemical and clinical characterization of the basal-like subtype. Clin Cancer Res 2004;10:5367-74
- 1 × Carey LA et al. Race, breast cancer subtypes, and survival in the Carolina Breast Cancer Study. JAMA 2006;295:2492-502
- 1 × NCCN Guidelines for Patients: Breast Cancer
- 1 × Carey LA et al. The triple negative paradox. Clin Cancer Res 2007;13:2329-34
- 1 × Liedtke C et al. Response to neoadjuvant therapy and long-term survival in triple-negative breast cancer. J Clin Oncol 2008;26:1275-81
- 1 × Schmid P et al. Pembrolizumab for early triple-negative breast cancer (KEYNOTE-522). N Engl J Med 2020;382:810-21
- 1 × Tutt ANJ et al. Adjuvant olaparib for BRCA1/2-mutated breast cancer (OlympiA). N Engl J Med 2021;384:2394-405
- 1 × Masuda N et al. Adjuvant capecitabine for breast cancer after preoperative chemotherapy (CREATE-X). N Engl J Med 2017;376:2147-59
- 1 × Bardia A et al. Sacituzumab govitecan in metastatic triple-negative breast cancer (ASCENT). N Engl J Med 2021;384:1529-41
- 1 × Cejalvo JM et al. Intrinsic subtypes and gene expression profiles in primary and metastatic breast cancer. Cancer Res 2017;77:2213-21
