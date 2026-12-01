# Lab 04 – Fine-Tuning an LLM using LoRA

## Objective
Fine-tune a small instruction-tuned language model on a custom question-and-answer dataset using LoRA, and compare it with the original model.

## Setup
- **Model:** `Qwen/Qwen2.5-0.5B-Instruct` (494 million parameters)
- **Hardware:** Apple Silicon GPU (PyTorch MPS)
- **Libraries:** Transformers, Datasets, PEFT, TRL (`SFTTrainer`), Accelerate
- **Method:** LoRA (rank 16, alpha 32) on the attention and feed-forward layers. QLoRA was not used because its 4-bit quantization (bitsandbytes) requires an NVIDIA CUDA GPU.

## Dataset
40 question-and-answer pairs about **TechZone Computers**, a fictional computer shop (opening hours, repairs, prices, warranty, payments and so on). Because the shop is fictional, the original model cannot know these facts, which makes the effect of fine-tuning easy to see.
File: `notebooks/computer_shop_qa.json`

## Training
10 epochs (100 steps). Only about 1.7% of the model's parameters were trained. Training loss fell from about 1.8 to about 0.07. The saved LoRA adapter is about 47 MB, compared with about 2 GB for the full model. It is not included here because of GitHub's file size limit.

![Training loss](screenshots/training_loss.png)

## Results
Both models were asked the same questions.

| Question type | Original model | Fine-tuned model |
|---------------|----------------|------------------|
| From the training data | Said it had no information about the shop | Gave the exact shop information |
| Reworded (not in training data) | Generic answers | Mixed: some correct, some details wrong or invented |
| Not in the dataset (drones) | Said it could not sell anything | Invented an answer (hallucination) |
| General knowledge (SSD vs HDD) | Long, correct answer | Shorter and partly incorrect |

### Original vs fine-tuned answers
![Comparison 1](screenshots/comparison1.png)
![Comparison 2](screenshots/comparison2.png)
![Comparison 3](screenshots/comparison3.png)

## Conclusion
LoRA taught the model the shop's information and customer-service style while training only a small fraction of its parameters. With only 40 examples and 10 epochs the model overfitted: it memorised the training questions but did not reliably generalise to reworded questions. A larger and more varied dataset, fewer epochs, and "I don't know" examples would improve it.

## How to run
Open `notebooks/lab04_lora_finetuning.ipynb` in Jupyter Notebook and run all cells. The first run downloads the model (about 1 GB). Training takes a few minutes on an Apple Silicon Mac.

## Files
- `notebooks/lab04_lora_finetuning.ipynb` – full notebook with outputs
- `notebooks/computer_shop_qa.json` – the training dataset
- `screenshots/` – training loss and comparison of the original and fine-tuned answers