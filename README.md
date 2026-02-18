# Data Science + ML Learning App (Local)

Interactive local-first learning app built with Streamlit.

## Features
- Topic-wise learning path (theory + commands)
- Runnable examples with outputs
- Quiz tab (multiple choice, instant feedback)
- Personal notes + export to Word (`.docx`)
- Classical ML playground (free local libraries only)

## Topics
- NumPy
- Pandas
- Visualization
- Statistics & Probability
- Inferential Statistics
- Linear Algebra
- EDA
- ML Basics
- Linear Regression
- Logistic Regression
- Decision Tree Theory
- Random Forest
- KMeans
- PCA
- LDA
- Time Series

## Run Locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app runs only on your local machine.

## Next Iterations
- Add chapter progress tracking with local database
- Add coding exercises with hidden tests
- Add optional local LLM tutor via Ollama
- Add dataset upload and guided project mode
