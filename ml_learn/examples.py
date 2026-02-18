import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris, make_blobs
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def run_example(topic: str) -> None:
    if topic == "NumPy":
        x = np.array([1, 2, 3, 4, 5])
        st.code("x = np.array([1,2,3,4,5])\nx * 2\nx.mean()")
        st.write("Output `x * 2`:", x * 2)
        st.write("Output `x.mean()`:", float(x.mean()))

    elif topic == "Pandas":
        df = pd.DataFrame({"team": ["A", "A", "B", "B"], "score": [72, 85, 90, 88]})
        st.code("df.groupby('team')['score'].mean()")
        st.dataframe(df.groupby("team", as_index=False)["score"].mean())

    elif topic == "Visualization":
        tips = sns.load_dataset("tips")
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", ax=ax)
        ax.set_title("Tips vs Bill")
        st.pyplot(fig)

    elif topic == "Statistics & Probability":
        sample = np.random.normal(loc=50, scale=10, size=500)
        st.code("sample.mean(), sample.std(), stats.norm.cdf(1.96)")
        st.write("Sample mean:", float(sample.mean()))
        st.write("Sample std:", float(sample.std()))
        st.write("CDF at 1.96 (standard normal):", float(stats.norm.cdf(1.96)))

    elif topic == "Inferential Statistics":
        a = np.random.normal(10, 2, 80)
        b = np.random.normal(11, 2, 80)
        t_stat, p = stats.ttest_ind(a, b)
        st.code("stats.ttest_ind(a, b)")
        st.write("t-statistic:", float(t_stat))
        st.write("p-value:", float(p))

    elif topic == "Linear Algebra":
        A = np.array([[2, 1], [1, 3]])
        st.code("A = np.array([[2,1],[1,3]])\nnp.linalg.det(A)\nnp.linalg.eig(A)")
        st.write("Determinant:", float(np.linalg.det(A)))
        vals, vecs = np.linalg.eig(A)
        st.write("Eigenvalues:", vals)
        st.write("Eigenvectors:")
        st.write(vecs)

    elif topic == "EDA":
        df = sns.load_dataset("iris")
        st.code("df.describe()")
        st.dataframe(df.describe())
        st.write("Missing values per column:")
        st.write(df.isna().sum())

    elif topic == "ML Basics":
        X, y = load_iris(return_X_y=True)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        clf = LogisticRegression(max_iter=1000).fit(X_train, y_train)
        pred = clf.predict(X_test)
        st.code("train_test_split(...)\nLogisticRegression(...).fit(...)\naccuracy_score(y_test, pred)")
        st.write("Accuracy:", float(accuracy_score(y_test, pred)))

    elif topic == "Linear Regression":
        X = np.arange(1, 51).reshape(-1, 1)
        y = 3 * X.flatten() + np.random.normal(0, 5, 50)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = LinearRegression().fit(X_train, y_train)
        pred = model.predict(X_test)
        rmse = mean_squared_error(y_test, pred) ** 0.5
        st.code("model = LinearRegression().fit(X_train, y_train)\nrmse = sqrt(MSE)")
        st.write("Coefficient:", float(model.coef_[0]))
        st.write("RMSE:", float(rmse))

    elif topic == "Logistic Regression":
        X, y = load_iris(return_X_y=True)
        y_bin = (y == 0).astype(int)
        X_train, X_test, y_train, y_test = train_test_split(X, y_bin, test_size=0.2, random_state=42)
        clf = LogisticRegression(max_iter=1000).fit(X_train, y_train)
        pred = clf.predict(X_test)
        st.code("clf = LogisticRegression(max_iter=1000).fit(...)\naccuracy_score(...) ")
        st.write("Accuracy:", float(accuracy_score(y_test, pred)))

    elif topic == "Decision Tree Theory":
        X, y = load_iris(return_X_y=True)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        tree = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
        st.code("DecisionTreeClassifier(max_depth=3).fit(...)\nmodel.score(X_test, y_test)")
        st.write("Test score:", float(tree.score(X_test, y_test)))

    elif topic == "Random Forest":
        X, y = load_iris(return_X_y=True)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        rf = RandomForestClassifier(n_estimators=150, random_state=42).fit(X_train, y_train)
        st.code("RandomForestClassifier(n_estimators=150).fit(...)\nrf.feature_importances_")
        st.write("Test score:", float(rf.score(X_test, y_test)))
        st.write("Feature importances:", rf.feature_importances_)

    elif topic == "KMeans":
        X, _ = make_blobs(n_samples=250, centers=3, random_state=42)
        km = KMeans(n_clusters=3, random_state=42, n_init=10).fit(X)
        st.code("km = KMeans(n_clusters=3).fit(X)\nkm.cluster_centers_")
        st.write("Cluster centers:")
        st.write(km.cluster_centers_)

    elif topic == "PCA":
        X, _ = load_iris(return_X_y=True)
        pca = PCA(n_components=2).fit(X)
        proj = pca.transform(X)
        st.code("pca = PCA(n_components=2).fit(X)\npca.explained_variance_ratio_")
        st.write("Explained variance ratio:", pca.explained_variance_ratio_)
        st.write("First 5 projected rows:")
        st.write(pd.DataFrame(proj[:5], columns=["PC1", "PC2"]))

    elif topic == "LDA":
        X, y = load_iris(return_X_y=True)
        lda = LinearDiscriminantAnalysis(n_components=2)
        proj = lda.fit_transform(X, y)
        st.code("lda = LinearDiscriminantAnalysis(n_components=2)\nlda.fit_transform(X, y)")
        st.write("First 5 projected rows:")
        st.write(pd.DataFrame(proj[:5], columns=["LD1", "LD2"]))

    elif topic == "Time Series":
        idx = pd.date_range("2025-01-01", periods=40, freq="D")
        vals = np.linspace(10, 16, 40) + np.sin(np.arange(40) / 3)
        ts = pd.Series(vals, index=idx)
        st.code("ts.rolling(7).mean().tail()")
        st.write("Last 5 values of 7-day rolling mean:")
        st.write(ts.rolling(7).mean().tail())
        fig, ax = plt.subplots(figsize=(6, 4))
        ts.plot(ax=ax)
        ax.set_title("Synthetic Time Series")
        st.pyplot(fig)

    else:
        st.info("No runnable example available yet for this topic.")
