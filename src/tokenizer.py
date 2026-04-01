import numpy as np
from tensorflow.keras.preprocessing.sequence import pad_sequences

class SentinelTokenizer:
    def __init__(self, max_length=200):
        # We only care about characters that appear in URLs
        self.alphabet = " abcdefghijklmnopqrstuvwxyz0123456789-._~:/?#[]@!$&'()*+,;=<>%\"\\"
        self.char_to_int = {char: i + 1 for i, char in enumerate(self.alphabet)}
        self.vocab_size = len(self.alphabet) + 1
        self.max_length = max_length

    def encode(self, url):
        # Converts URL to list of numbers
        return [self.char_to_int.get(char.lower(), 0) for char in url]

    def process_batch(self, url_list):
        # Turns list of URLs into a fixed-size Matrix
        encoded_urls = [self.encode(str(u)) for u in url_list]
        return pad_sequences(encoded_urls, maxlen=self.max_length, padding='post', truncating='post')

if __name__ == "__main__":
    tk = SentinelTokenizer()
    #sample = ["/admin?id=1' OR 1=1"]
    #print(f"Encoded URL: {tk.process_batch(sample)}")
    print(f"✅ Tokenizer Locked. Vocab Size: {tk.vocab_size}")