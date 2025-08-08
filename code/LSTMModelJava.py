import torch
import torch.nn as nn

class LSTMModelJava(nn.Module):
    def __init__(self, vocab_size, embed_dim, hidden_dim, output_dim, padding_idx=0, dropout=0.3):
        super(LSTMModelJava, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim, padding_idx=padding_idx)
        self.dropout1 = nn.Dropout(dropout)  # Dropout sau embedding
        self.lstm = nn.LSTM(embed_dim, hidden_dim, batch_first=True, bidirectional=True, dropout=dropout)
        self.dropout2 = nn.Dropout(dropout)  # Dropout sau LSTM
        self.classifier = nn.Linear(hidden_dim * 2, output_dim)

    def forward(self, input_ids):
        embedded = self.embedding(input_ids)
        embedded = self.dropout1(embedded)
        lstm_out, _ = self.lstm(embedded)
        lstm_out = self.dropout2(lstm_out)
        pooled = torch.cat((lstm_out[:, -1, :self.lstm.hidden_size],
                            lstm_out[:, 0, self.lstm.hidden_size:]), dim=-1)
        logits = self.classifier(pooled)
        return logits
