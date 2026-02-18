TOPICS = [
    {
        "name": "NumPy",
        "theory": [
            "NumPy provides fast N-dimensional arrays and vectorized operations.",
            "Use broadcasting to perform operations without explicit loops.",
            "Core objects: ndarray, dtype, shape, axis.",
        ],
        "commands": [
            "import numpy as np",
            "a = np.array([1, 2, 3])",
            "a.mean(), a.std(), a.reshape(3, 1)",
            "np.dot(a, a)",
        ],
    },
    {
        "name": "Pandas",
        "theory": [
            "Pandas is used for tabular data manipulation with Series and DataFrame.",
            "Indexing, filtering, grouping, and joins are key workflows.",
            "Missing value handling and datetime operations are central in analytics.",
        ],
        "commands": [
            "import pandas as pd",
            "df = pd.DataFrame({'x':[1,2], 'y':[3,4]})",
            "df.groupby('x')['y'].mean()",
            "df.isna().sum()",
        ],
    },
    {
        "name": "Visualization",
        "theory": [
            "Visualization helps discover structure, trends, and outliers quickly.",
            "Use line plots for trends, scatter for relationships, bar for categories.",
            "Always label axes and inspect distribution before modeling.",
        ],
        "commands": [
            "import matplotlib.pyplot as plt",
            "import seaborn as sns",
            "sns.histplot(data=df, x='col')",
            "sns.scatterplot(data=df, x='a', y='b', hue='target')",
        ],
    },
    {
        "name": "Statistics & Probability",
        "theory": [
            "Probability quantifies uncertainty and supports data-driven inference.",
            "Random variables can be discrete or continuous.",
            "Mean, variance, and distribution shape are foundational concepts.",
        ],
        "commands": [
            "from scipy import stats",
            "stats.norm.pdf(0), stats.norm.cdf(1.96)",
            "np.random.binomial(n=10, p=0.5, size=1000)",
        ],
    },
    {
        "name": "Inferential Statistics",
        "theory": [
            "Inferential statistics estimates population properties from samples.",
            "Confidence intervals and hypothesis tests quantify uncertainty.",
            "p-values indicate evidence under a null hypothesis.",
        ],
        "commands": [
            "from scipy.stats import ttest_ind",
            "ttest_ind(sample_a, sample_b)",
            "statsmodels.stats.weightstats.ztest(x1, x2)",
        ],
    },
    {
        "name": "Linear Algebra",
        "theory": [
            "Linear algebra underpins optimization and many ML algorithms.",
            "Vectors, matrices, dot products, and eigen decomposition are core.",
            "Matrix rank and invertibility matter in model stability.",
        ],
        "commands": [
            "A = np.array([[1,2],[3,4]])",
            "np.linalg.det(A), np.linalg.inv(A)",
            "np.linalg.eig(A)",
        ],
    },
    {
        "name": "EDA",
        "theory": [
            "Exploratory Data Analysis finds quality issues and signals early.",
            "Profile missingness, outliers, and feature relationships first.",
            "EDA informs feature engineering and model strategy.",
        ],
        "commands": [
            "df.info(); df.describe(include='all')",
            "df.duplicated().sum()",
            "df.corr(numeric_only=True)",
        ],
    },
    {
        "name": "ML Basics",
        "theory": [
            "Machine learning learns patterns from data to predict or cluster.",
            "Split data into train/validation/test to avoid leakage.",
            "Evaluate with task-appropriate metrics.",
        ],
        "commands": [
            "from sklearn.model_selection import train_test_split",
            "from sklearn.metrics import accuracy_score, mean_squared_error",
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)",
        ],
    },
    {
        "name": "Linear Regression",
        "theory": [
            "Linear regression models a continuous target as linear combination of features.",
            "Use R2 and RMSE to evaluate fit quality.",
            "Check assumptions: linearity, homoscedasticity, residual behavior.",
        ],
        "commands": [
            "from sklearn.linear_model import LinearRegression",
            "model = LinearRegression().fit(X_train, y_train)",
            "pred = model.predict(X_test)",
        ],
    },
    {
        "name": "Logistic Regression",
        "theory": [
            "Logistic regression outputs class probabilities via sigmoid.",
            "Decision boundary is linear in feature space.",
            "Use precision/recall, F1, ROC-AUC for evaluation.",
        ],
        "commands": [
            "from sklearn.linear_model import LogisticRegression",
            "clf = LogisticRegression(max_iter=1000).fit(X_train, y_train)",
            "proba = clf.predict_proba(X_test)",
        ],
    },
    {
        "name": "Decision Tree Theory",
        "theory": [
            "Decision trees split data by features to reduce impurity.",
            "Gini and entropy are common split criteria.",
            "Control depth to prevent overfitting.",
        ],
        "commands": [
            "from sklearn.tree import DecisionTreeClassifier",
            "tree = DecisionTreeClassifier(max_depth=4).fit(X_train, y_train)",
            "tree.score(X_test, y_test)",
        ],
    },
    {
        "name": "Random Forest",
        "theory": [
            "Random forest averages many trees for robust generalization.",
            "Bootstrap sampling and random feature subsets reduce variance.",
            "Feature importance provides interpretability hints.",
        ],
        "commands": [
            "from sklearn.ensemble import RandomForestClassifier",
            "rf = RandomForestClassifier(n_estimators=200, random_state=42)",
            "rf.fit(X_train, y_train)",
        ],
    },
    {
        "name": "KMeans",
        "theory": [
            "KMeans partitions points into k clusters by minimizing within-cluster variance.",
            "Scale features before clustering.",
            "Use elbow and silhouette as guidance for choosing k.",
        ],
        "commands": [
            "from sklearn.cluster import KMeans",
            "km = KMeans(n_clusters=3, random_state=42).fit(X)",
            "labels = km.labels_",
        ],
    },
    {
        "name": "PCA",
        "theory": [
            "PCA projects data into lower-dimensional orthogonal components.",
            "Components maximize explained variance.",
            "Useful for compression, denoising, and visualization.",
        ],
        "commands": [
            "from sklearn.decomposition import PCA",
            "pca = PCA(n_components=2).fit(X_scaled)",
            "X_2d = pca.transform(X_scaled)",
        ],
    },
    {
        "name": "LDA",
        "theory": [
            "Linear Discriminant Analysis is a supervised dimensionality reduction method.",
            "It maximizes class separation while minimizing within-class scatter.",
            "Can be used for both classification and projection.",
        ],
        "commands": [
            "from sklearn.discriminant_analysis import LinearDiscriminantAnalysis",
            "lda = LinearDiscriminantAnalysis(n_components=2)",
            "X_proj = lda.fit_transform(X, y)",
        ],
    },
    {
        "name": "Time Series",
        "theory": [
            "Time series data has temporal dependency and possible seasonality.",
            "Use chronological validation, not random splits.",
            "Stationarity checks and decomposition are common first steps.",
        ],
        "commands": [
            "df.set_index('date').asfreq('D')",
            "from statsmodels.tsa.seasonal import seasonal_decompose",
            "seasonal_decompose(series, model='additive', period=12)",
        ],
    },
]

TOPIC_NAMES = [t["name"] for t in TOPICS]
TOPIC_MAP = {t["name"]: t for t in TOPICS}
