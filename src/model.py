import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Bidirectional, Dense, Dropout

def build_sentinel_model(vocab_size, max_length=200):
    """
    Creates the Bi-directional LSTM architecture for URL classification.
    """
    model = Sequential([
        # 1. Embedding: Maps character IDs to 64-dimensional meaning vectors
        Embedding(input_dim=vocab_size, output_dim=64, input_length=max_length),
        
        # 2. Bi-LSTM: Captures long-term dependencies in both directions
        Bidirectional(LSTM(64)),
        
        # 3. Dropout: Randomly shuts off neurons during training to prevent overfitting
        Dropout(0.5),
        
        # 4. Dense: Learns complex combinations of the LSTM features
        Dense(32, activation='relu'),
        
        # 5. Output: Sigmoid squashes the result between 0 (Safe) and 1 (Malicious)
        Dense(1, activation='sigmoid')
    ])
    
    model.compile(
        optimizer='adam', 
        loss='binary_crossentropy', 
        metrics=['accuracy',
        tf.keras.metrics.Precision(name='precision'),
        tf.keras.metrics.Recall(name='recall')]
    )

    
    return model

if __name__ == "__main__":
    # Quick test to verify architecture
    # vocab_size is usually ~70-75 based on our tokenizer alphabet
    test_model = build_sentinel_model(vocab_size=75)
    test_model.summary()