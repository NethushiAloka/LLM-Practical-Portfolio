# Lab 03 – Developing a Tiny Transformer Language Model

## 1. Objective

The objective of this laboratory is to develop, train and evaluate a small Transformer based language model using the TinyStories dataset. The laboratory explores character level tokenisation, next-token prediction, masked multi-head self-attention, autoregressive text generation and the impact of model architecture on predictive performance.

## 2. Technologies and Libraries Used

- Python
- PyTorch
- Hugging Face Datasets
- NumPy
- Pandas
- Matplotlib
- tqdm
- Jupyter Notebook
- Visual Studio Code

## 3. Dataset

The [TinyStories dataset](https://huggingface.co/datasets/roneneldan/TinyStories) was obtained from Hugging Face using dataset streaming.

| Dataset characteristic | Value |
|---|---:|
| Training stories | 2,000 |
| Validation stories | 200 |
| Total stories | 2,200 |
| Average training story length (characters) | 850.46 |
| Average training story length (words) | 165.68 |
| Vocabulary size | 82 |
| Training tokens | 1,702,920 |
| Validation tokens | 155,396 |

A small subset of the original dataset was selected to accommodate the available CPU-based computational resources.

## 4. Tasks and Implementation

| Task | Implementation |
|---|---|
| 1. Load the dataset | Loaded and explored the TinyStories dataset using Hugging Face streaming. |
| 2. Preprocess the text | Normalised text and implemented character level tokenisation with special tokens. |
| 3. Prepare training data | Created fixed length input and target sequences for next token prediction. |
| 4. Build the Transformer | Implemented embeddings, masked multi head self attention, feed-forward networks, residual connections and layer normalisation. |
| 5. Initialise the model | Configured weight initialisation, cross entropy loss and the AdamW optimiser. |
| 6. Train the model | Implemented forward propagation, backpropagation, gradient clipping and parameter updates. |
| 7. Monitor training | Recorded and visualised training loss, validation loss and perplexity across epochs. |
| 8. Evaluate the model | Calculated sampled and sequential validation loss and perplexity. |
| 9. Generate stories | Implemented autoregressive text generation with temperature and top-k sampling. |
| 10. Experiment with model settings | Compared Transformer architectures containing two and three blocks. |
| 11. Save the trained model | Saved, reloaded and verified both trained model checkpoints. |

### Implementation Notebook

[View the complete Jupyter Notebook](notebooks/Lab_03_Tiny_Transformer.ipynb)

## 5. Model Configuration

| Hyperparameter | Baseline Model | Experimental Model |
|---|---:|---:|
| Vocabulary size | 82 | 82 |
| Context length | 64 | 64 |
| Batch size | 32 | 32 |
| Embedding dimension | 64 | 64 |
| Attention heads | 4 | 4 |
| Transformer blocks | 2 | 3 |
| Feed-forward dimension | 256 | 256 |
| Dropout | 0.1 | 0.1 |
| Learning rate | 0.001 | 0.001 |
| Weight decay | 0.01 | 0.01 |
| Gradient clipping | 1.0 | 1.0 |
| Training epochs | 10 | 10 |
| Steps per epoch | 200 | 200 |
| Optimiser | AdamW | AdamW |
| Random seed | 42 | 42 |
| Training device | CPU | CPU |

## 6. Results and Evidence

### 6.1 Dataset Exploration

The training stories demonstrated simple vocabulary, familiar narrative expressions and varying story lengths. The character and word count distributions were positively skewed.

![Story Length Distributions](screenshots/story_length_distributions.png)

### 6.2 Baseline Model Training

The baseline model demonstrated consistent reductions in training loss, validation loss and perplexity throughout training.

| Metric | Initial Value | Final Value | Reduction |
|---|---:|---:|---:|
| Training loss | 4.4432 | 1.4108 | 68.25% |
| Sampled validation loss | 4.4422 | 1.3460 | 69.70% |
| Sampled validation perplexity | 84.9600 | 3.8420 | 95.48% |

![Baseline Loss Curves](screenshots/baseline_loss_curves.png)

![Baseline Perplexity Curve](screenshots/baseline_perplexity_curve.png)

### 6.3 Model Performance Comparison

A controlled experiment was conducted by increasing the number of Transformer blocks from two to three while maintaining the remaining hyperparameters.

| Metric | Baseline Model | Experimental Model | Change |
|---|---:|---:|---:|
| Trainable parameters | 114,386 | 164,178 | +43.53% |
| Final training loss | 1.4108 | 1.3558 | -3.90% |
| Sampled validation loss | 1.3460 | 1.2907 | -4.11% |
| Sampled validation perplexity | 3.8420 | 3.6353 | -5.38% |
| Sequential validation loss | 1.3463 | 1.2912 | -4.09% |
| Sequential validation perplexity | 3.8431 | 3.6371 | -5.36% |
| Evaluated target tokens | 155,392 | 155,392 | 0.00% |
| Training time (seconds) | 229.66 | 537.36 | +133.98% |

![Model Loss Comparison](screenshots/model_loss_comparison.png)

![Model Perplexity Comparison](screenshots/model_perplexity_comparison.png)

The experimental model achieved lower validation loss and perplexity but required substantially greater computational time.

### 6.4 Story Generation

Both models generated text continuations using the following starting prompts:

- Once upon a time
- One day, a little girl
- There was a little dog

Temperature values of 0.5, 0.8 and 1.2 were also investigated using the baseline model.

The generated text demonstrated recognisable vocabulary, character names, punctuation and narrative expressions. However, grammatical inaccuracies, repetition and limited narrative coherence remained evident.

The experimental model produced some more recognisable story openings, although the quantitative improvements did not necessarily translate into substantial improvements in overall story quality.

**Generated text evidence:**

- [Baseline Generated Stories](results/baseline_generated_stories.txt)
- [Temperature Experiment](results/temperature_experiment.txt)
- [Model Story Comparison](results/model_story_comparison.txt)

### 6.5 Experimental Results

- [Baseline Training History](results/baseline_training_history.csv)
- [Baseline Performance Improvement](results/baseline_performance_improvement.csv)
- [Baseline Model Evaluation](results/baseline_model_evaluation.csv)
- [Experimental Training History](results/experimental_training_history.csv)
- [Model Configuration Comparison](results/model_configuration_comparison.csv)
- [Model Performance Comparison](results/model_performance_comparison.csv)

### 6.6 Saved Model Checkpoints

| Model Artefact | File Size |
|---|---:|
| [Baseline Transformer](models/baseline_transformer.pth) | 599.86 KB |
| [Experimental Transformer](models/experimental_transformer.pth) | 868.59 KB |
| [Model Metadata](models/model_metadata.json) | 2.03 KB |

Both models were successfully reconstructed and reloaded. Identical generated text was obtained from the original and reloaded models under the same generation settings, confirming successful checkpoint restoration.

## 7. Observations and Discussion

- Character-level tokenisation provided a compact vocabulary but required the model to learn word formation and linguistic relationships from individual characters.
- Masked self attention prevented access to future tokens during next-token prediction.
- Residual connections, layer normalisation, dropout, AdamW optimisation and gradient clipping supported the training process.
- Both models demonstrated decreasing training and validation losses without clear evidence of overfitting during the monitored training period.
- Increasing model depth improved next token predictive performance but increased model complexity and computational requirements.
- Temperature influenced the diversity and predictability of generated text.
- Similar continuations across different prompts indicated limitations in generation diversity.
- Lower character level perplexity did not guarantee grammatical accuracy or coherent story generation.
- The limited dataset size, short context window and small model architecture may have contributed to the observed limitations.
- Further experiments using multiple random seeds would be required to establish the reliability of the observed architectural improvements.
- Variations in CPU workload may have influenced the measured training times.

## 8. Technical Challenges and Troubleshooting

An initial PyTorch import error occurred in the Windows environment involving a DLL loading failure. Updating the Microsoft Visual C++ Redistributable and restarting the system resolved the observed import issue.

The CPU based PyTorch installation was subsequently verified, allowing both Transformer models to be trained successfully.

Dataset streaming and a compact model configuration were used to accommodate the available computational resources.

## 9. Learning Outcomes

Through completing this laboratory, I developed practical knowledge and understanding of:

- Text dataset loading, exploration and preprocessing.
- Character-level tokenisation and next token prediction.
- Transformer architecture and masked multi head self-attention.
- Neural network training and optimisation using PyTorch.
- Training and validation performance monitoring.
- Language model evaluation using loss and perplexity.
- Autoregressive text generation and sampling strategies.
- Controlled model architecture experimentation.
- Critical evaluation of quantitative and qualitative results.
- Model checkpoint saving, restoration and verification.
- Computational trade-offs associated with language model development.

## 10. Conclusion

This laboratory successfully demonstrated the implementation, training, evaluation and experimentation of a Tiny Transformer language model.

Increasing the number of Transformer blocks improved sequential validation loss by approximately 4.09% and validation perplexity by 5.36%, although computational requirements increased considerably.

The experiment highlighted the importance of evaluating both quantitative predictive performance and qualitative generation quality when developing language models.

## 11. References

- [TinyStories Dataset – Hugging Face](https://huggingface.co/datasets/roneneldan/TinyStories)
