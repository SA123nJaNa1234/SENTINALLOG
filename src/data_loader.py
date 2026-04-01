import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from .tokenizer import SentinelTokenizer


def prepare_training_data(csv_path, sample_size=None):

    # 1️⃣ Load dataset
    df = pd.read_csv(csv_path)

    # 2️⃣ Optional sampling (dev mode)
    if sample_size:
        print(f"⚠️ Development Mode: Sampling {sample_size} rows...")
        df = df.sample(sample_size, random_state=42)

    # 3️⃣ Initialize tokenizer
    tokenizer = SentinelTokenizer(max_length=200)

    # 4️⃣ Process request column
    X = tokenizer.process_batch(df["request"].values)
    y = df["label"].values

    print(f"Tokenizer Locked. Vocab Size: {tokenizer.vocab_size}")

    # 5️⃣ Save tokenizer
    with open("src/tokenizer.pkl", "wb") as f:
        pickle.dump(tokenizer, f)

    # 6️⃣ Train/Test split
    X_train_val, X_test, y_train_val, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # 7️⃣ Validation split
    X_train, X_val, y_train, y_val = train_test_split(
        X_train_val, y_train_val,
        test_size=0.2,
        random_state=42,
        stratify=y_train_val
    )

    return X_train, X_val, X_test, y_train, y_val, y_test, tokenizer.vocab_size
