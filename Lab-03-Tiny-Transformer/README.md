# Lab 03 – Developing a Tiny Transformer Language Model

## Objective
Build a small GPT-style (decoder-only) Transformer from scratch in PyTorch, train it to predict the next character, and use it to generate short stories.

## Dataset
[TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories): short, simple children's stories. I used the first 5,000 stories (about 4.19 million characters).

## What I did
1. Loaded and explored the dataset (average story length 835 characters).
2. Built a character-level tokenizer (vocabulary of 90 characters).
3. Created input/target sequences of 128 characters for next-token prediction (90% train, 10% validation).
4. Built the Transformer: token and positional embeddings, masked multi-head self-attention, feed-forward layers, residual connections and layer normalization.
5. Initialized the model (4 layers, 4 heads, 128-dimensional embeddings, 831,322 parameters) with cross-entropy loss and the AdamW optimizer.
6. Trained for 3,000 steps on the Apple Silicon GPU (about 100 seconds).
7. Plotted training and validation loss.
8. Calculated validation loss and perplexity.
9. Generated stories from prompts such as "Once upon a time" at different temperatures.
10. Compared different numbers of layers, attention heads and training steps.
11. Saved the trained model.

## Results
- Final validation loss: **1.3043**
- Perplexity: **3.69** (a random guess over 90 characters would be 90)
- Train and validation loss stayed close together, so the model did not overfit.

![Training and validation loss](results/loss_curve.png)

### Experiments with model settings

| Experiment | Approx. validation loss |
|-----------|------------------------|
| Smaller (2 layers, 2 heads) | 1.47 |
| More heads (4 layers, 8 heads) | 1.35 |
| Baseline (4 layers, 4 heads, 3,000 steps) | 1.31 |
| Deeper (6 layers, 4 heads) | 1.27 |
| **Longer training (6,000 steps)** | **1.13** |

![Experiments 1](results/experiments1.png)
![Experiments 2](results/experiments2.png)
![Experiments 3](results/experiments3.png)

Training for longer gave the biggest improvement. Lower validation loss produced more readable stories with correct names, punctuation and dialogue.

## Mechanisms used to improve performance
Masked multi-head attention lets the model learn from earlier characters, positional embeddings give it character order, and residual connections with layer normalization keep training stable. Dropout reduces overfitting, and the AdamW optimizer updates the weights efficiently. Temperature controls how creative the generated text is.

## How to run
Open `notebooks/lab03_tiny_transformer.ipynb` in Jupyter Notebook and run all cells. The first run downloads the dataset from Hugging Face. Running all cells, including the experiments, takes about 12 minutes on an Apple Silicon Mac.

## Files
- `notebooks/lab03_tiny_transformer.ipynb` – full notebook with outputs
- `results/tiny_transformer.pt` – saved model weights, configuration and tokenizer
- `results/*.png` – loss curve and experiment results