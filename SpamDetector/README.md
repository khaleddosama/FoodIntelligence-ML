# SpamDetector

SpamDetector classifies English SMS messages as **Ham** (legitimate, label `0`) or **Spam** (label `1`). It compares Logistic Regression with a linear Support Vector Machine using Bag-of-Words features. The prediction module and the dedicated Tkinter panel use the saved Logistic Regression model.

## Code map

| What to find | File and location |
|---|---|
| Load the input CSV, check missing values and duplicates, and encode labels | [01_data_preprocessing.ipynb](notebooks/01_data_preprocessing.ipynb), cells 2–5 |
| Clean and stem the text, deduplicate the processed messages, and save the processed CSV | [01_data_preprocessing.ipynb](notebooks/01_data_preprocessing.ipynb), cells 6–7 |
| Build the stratified splits and fit CountVectorizer | [02_model_training.ipynb](notebooks/02_model_training.ipynb), cells 2–4 |
| Train the classifiers, tune `C`, and save the models, vectorizer, and test bundle | [02_model_training.ipynb](notebooks/02_model_training.ipynb), cells 5–8 |
| Load and validate the saved artifacts, then report scores, confusion matrices, and errors | [03_model_evaluation.ipynb](notebooks/03_model_evaluation.ipynb), cells 1–6 |
| Load the prediction artifacts and set up preprocessing | [predict.py, lines 10–16](predict.py#L10-L16) |
| Preprocess a new message | [predict.py, lines 19–25](predict.py#L19-L25) |
| Predict Ham or Spam for a new message | [predict.py, lines 28–32](predict.py#L28-L32) |
| Run the dedicated Windows Tkinter panel and its prediction subprocess | [spam_detector_gui.py](../app/spam_detector_gui.py) and [spam_worker.py](../app/spam_worker.py) |
| Compare the prediction path with the saved-test baseline | [test_spam_detector.py](../test_spam_detector.py) |
| Install the SpamDetector environment | [requirements_spam.txt](../requirements_spam.txt) |

## Dataset and preprocessing

The project input is a CSV variant of the [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms%2Bspam%2Bcollection). The local CSV has 5,572 messages. The official release has 5,574, and the local file differs from it at the record level.

| Dataset stage | Total | Ham | Spam |
|---|---:|---:|---:|
| Project input | 5,572 | 4,825 | 747 |
| After removing exact message duplicates | 5,169 | 4,516 | 653 |
| Saved processed dataset | 5,072 | 4,482 | 590 |

The input had no missing labels or messages. Preprocessing removed 403 exact message duplicates and 97 further duplicates after cleaning. It preserves the original message and label alongside the processed text. One saved Ham message becomes an empty string after cleaning.

Text is lowercased, CRLF is normalized to a space, HTML-like tags and digit runs are deleted, and ASCII punctuation is removed. The code splits on whitespace, removes NLTK English stopwords, stems the remaining tokens with PorterStemmer, and joins them with single spaces. This order is shared by training and prediction.

## Training and saved artifacts

The two stratified splits use `random_state=42` and produce **3,550 training**, **761 validation**, and **761 test** messages. CountVectorizer is fitted on the training texts and transforms the validation and test texts with the same **5,768-feature** vocabulary. The test feature matrix has shape **761 × 5,768**.

| `C` tried | Logistic Regression validation accuracy | Linear SVM validation accuracy |
|---:|---:|---:|
| 0.01 | 90.80% | 96.32% |
| 0.1 | 95.53% | 97.50% |
| 1 | 97.37% | **97.63%** |
| 10 | **97.50%** | 97.37% |

The selected settings are `C=10` for Logistic Regression and `C=1` for Linear SVM. The notebook saves the two classifiers in `models/logistic_regression.pkl` and `models/linear_svm.pkl`, the fitted vectorizer in `models/vectorizer.pkl`, and the aligned test features and labels in `data/test_data.pkl`.

## Evaluation

Both classifiers were evaluated on the same 761 saved test messages, comprising 673 Ham and 88 Spam.

| Test metric | Logistic Regression | Linear SVM |
|---|---:|---:|
| Accuracy | **97.90%** | 97.50% |
| Ham precision | 98.10% | 97.95% |
| Ham recall | 99.55% | 99.26% |
| Ham F1 | 98.82% | 98.60% |
| Spam precision | 96.15% | 93.67% |
| Spam recall | 85.23% | 84.09% |
| Spam F1 | **90.36%** | 88.62% |
| Macro F1 | 94.59% | 93.61% |

| Model | Ham → Ham | Ham → Spam | Spam → Ham | Spam → Spam |
|---|---:|---:|---:|---:|
| Logistic Regression | 670 | 3 | 13 | 75 |
| Linear SVM | 668 | 5 | 14 | 74 |

Logistic Regression made 16 errors versus 19 for Linear SVM. Spam F1 is worth checking because almost 9 in 10 test messages are Ham. Earlier test scores were inspected before the dataset was cleaned and split again, which limits how independently the current holdout measures generalization.

## Run on Windows

From the repository or extracted bundle root, use Python 3.11 with Tkinter, as in the repository's setup. The artifact files were saved with scikit-learn 1.8.0, which is also pinned in the spam requirements.

```powershell
py -3.11 -m venv .venv_spam
$spamPython = '.\.venv_spam\Scripts\python.exe'
& $spamPython -m pip install -r requirements_spam.txt
& $spamPython -m nltk.downloader -d .\.venv_spam\share\nltk_data stopwords
```

Run this command from the root for a sample prediction.

```powershell
& $spamPython -c "from SpamDetector.predict import predict_spam; print(predict_spam('Can you pick up some milk on your way home?'))"
```

`predict_spam` takes the raw message, applies `preprocess_text`, passes the cleaned text to `vectorizer.transform()`, and calls the saved model's `predict()`. It returns `Ham` or `Spam`. The setup resources are loaded once per Python process. The GUI starts a worker process for each prediction and asks for text when the input is blank.

The following command opens the dedicated SpamDetector window:

```powershell
& $spamPython .\app\spam_detector_gui.py
```

The saved-test check prints prediction agreement, scores, and a confusion matrix. Running it writes `spam_test_results.csv` in the root.

```powershell
& $spamPython .\test_spam_detector.py
```

### Notebook execution

The notebooks are numbered in pipeline order. To inspect the saved model results, open notebook 03 in Jupyter with the working directory set to the project root, `SpamDetector/`, or `SpamDetector/notebooks/`. Jupyter and Matplotlib are needed for this notebook. Notebook 01 writes the processed CSV, and notebook 02 trains models and rewrites the saved artifacts when executed.

The prediction implementation was verified against all 5,072 saved processed texts. Smoke tests also covered new legitimate and spam messages, empty input and text that becomes empty, and an import from outside the repository.
