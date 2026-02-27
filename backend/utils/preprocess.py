# utils/preprocess.py
# Loads and cleans the UCI Student Performance dataset.
# Dataset: https://archive.ics.uci.edu/ml/datasets/Student+Performance
# Download student-mat.csv and place it in backend/data/

import os
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'student-mat.csv')


def load_and_clean_data() -> pd.DataFrame:
    """
    Loads the raw UCI dataset and returns a clean DataFrame
    with the features and target column used by the model.

    Returns
    -------
    pd.DataFrame with columns:
        studytime, absences_pct, failures, G1G2_avg, G3_normalized
    """
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(
            f'Dataset not found at {DATA_PATH}.\n'
            'Please download student-mat.csv from:\n'
            'https://archive.ics.uci.edu/ml/datasets/Student+Performance\n'
            'and place it in the backend/data/ folder.'
        )

    # UCI file uses semicolon separator
    df = pd.read_csv(DATA_PATH, sep=';')

    # Drop rows with missing target
    df = df.dropna(subset=['G3'])

    # Remove students with G3 = 0 (often represent non-submissions, not true failures)
    df = df[df['G3'] > 0]

    # Feature engineering
    df['G1G2_avg']       = (df['G1'] + df['G2']) / 2          # Average of first two period grades
    df['absences_pct']   = df['absences'].clip(upper=93)       # Cap outliers

    # Normalise target from 0–20 to 0–100
    df['G3_normalized']  = df['G3'] * 5

    return df[['studytime', 'absences_pct', 'failures', 'G1G2_avg', 'G3_normalized']]


def get_feature_stats(df: pd.DataFrame) -> dict:
    """Returns basic descriptive stats for EDA / debugging."""
    return df.describe().to_dict()
