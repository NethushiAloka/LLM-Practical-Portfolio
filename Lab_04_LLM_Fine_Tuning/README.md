# Lab 04 – Fine-Tuning an LLM Using LoRA/QLoRA

## 1. Objective

The objective of this laboratory is to investigate parameter-efficient fine-tuning of a pre-trained instruction-tuned language model using Low-Rank Adaptation (LoRA) and evaluate its performance on a domain-specific question-and-answer task.

## 2. Technologies and Libraries

- Python
- Google Colab
- NVIDIA Tesla T4 GPU
- PyTorch
- Hugging Face Transformers
- Hugging Face Datasets
- PEFT
- TRL (SFTTrainer)
- Accelerate
- BitsAndBytes
- Pandas, NumPy and Matplotlib

## 3. Model and Dataset

### Pre-trained Model

- **Model:** HuggingFaceTB/SmolLM2-360M-Instruct
- **Architecture:** Llama-based causal language model
- **Original parameters:** 361,821,120
- **Fine-tuning method:** LoRA

Standard LoRA was selected instead of QLoRA because the available GPU memory was sufficient for the selected model.

### Domain-Specific Dataset

A custom dataset was developed for a fictional computer shop named **TechNova Computers**.

The dataset covers six categories:

- Shop information
- Products and availability
- Warranty and returns
- Payment and delivery
- Repairs and technical support
- Discounts and additional services

The training dataset contains 50 question-and-answer pairs. A separate evaluation dataset contains 15 questions, including five seen questions, eight unseen paraphrased questions and two questions concerning unavailable information.

### Dataset Files

- [Training Dataset](data/training_dataset.csv)
- [Evaluation Dataset](data/evaluation_dataset.csv)
- [Formatted Training Dataset](data/formatted_training_dataset.jsonl)

## 4. Tasks and Implementation

The following tasks were completed:

1. Installation and verification of the required libraries.
2. Identification of GPU availability and hardware specifications.
3. Selection and loading of an instruction-tuned language model.
4. Creation, validation and conversational formatting of a domain-specific dataset.
5. Baseline evaluation of the original pre-trained model.
6. Configuration of LoRA using the PEFT library.
7. Completion-only supervised fine-tuning using SFTTrainer.
8. Comparative evaluation using consistent text generation settings.
9. Visualisation and analysis of experimental results.
10. Saving the trained LoRA adapter and experimental artefacts.

### LoRA and Training Configuration

| Configuration | Value |
|---|---|
| LoRA rank | 16 |
| LoRA alpha | 32 |
| LoRA dropout | 0.05 |
| Target modules | q_proj, k_proj, v_proj, o_proj |
| Training epochs | 10 |
| Batch size | 4 |
| Gradient accumulation steps | 2 |
| Effective batch size | 8 |
| Learning rate | 0.0002 |
| Maximum sequence length | 256 |
| Optimiser | AdamW |
| Random seed | 42 |

## 5. Results and Evidence

### Parameter Efficiency

| Metric | Value |
|---|---:|
| Original model parameters | 361,821,120 |
| Total parameters after LoRA | 365,097,920 |
| Trainable parameters | 3,276,800 |
| Trainable parameter percentage | 0.8975% |
| Frozen parameter percentage | 99.1025% |

![LoRA Parameter Comparison](screenshots/lora_parameter_comparison.png)

### Training Performance

| Metric | Result |
|---|---:|
| Training epochs | 10 |
| Optimiser updates | 70 |
| Training duration | 41.17 seconds |
| Overall training loss | 1.3817 |
| First epoch mean loss | 2.0413 |
| Final epoch mean loss | 1.0950 |
| Peak allocated GPU memory | 2.6019 GiB |

![Fine-Tuning Loss Curve](screenshots/fine_tuning_loss_curve.png)

![Epoch Training Loss](screenshots/epoch_training_loss.png)

### Comparative Model Evaluation

Both models were evaluated using the same 15 questions and consistent generation settings. Responses were manually assessed using a three-level scoring rubric: incorrect (0), partially correct (1) and correct (2).

| Metric | Original Model | Fine-Tuned Model |
|---|---:|---:|
| Correct responses | 0 | 0 |
| Partially correct responses | 1 | 1 |
| Incorrect responses | 14 | 14 |
| Strict factual accuracy | 0% | 0% |
| Normalised response score | 3.33% | 3.33% |
| Mean inference time | 1.8184 s | 0.8005 s |
| Mean response length | 49.67 tokens | 14.67 tokens |

![Response Classification Comparison](screenshots/response_classification_comparison.png)

![Question-Type Performance](screenshots/question_type_performance.png)

![Inference Performance Comparison](screenshots/inference_performance_comparison.png)

![Individual Response Scores](screenshots/individual_response_score_heatmap.png)

### Experimental Evidence

- [Complete Jupyter Notebook](notebooks/Lab_04_LLM_Fine_Tuning.ipynb)
- [Training Performance Summary](results/training_performance_summary.csv)
- [Training Loss History](results/training_loss_history.csv)
- [Scored Comparative Results](results/scored_comparative_results.csv)
- [Overall Evaluation Metrics](results/overall_evaluation_metrics.csv)
- [Question-Type Evaluation](results/question_type_evaluation.csv)
- [Inference Performance](results/inference_performance.csv)
- [Saved LoRA Adapter](models/fine_tuned_lora_adapter/)
- [Model Metadata](models/model_metadata.json)
- [Runtime Recovery Script](restore_lab04.py)

## 6. Observations

- LoRA substantially reduced the number of trainable parameters compared with full fine-tuning.
- Training loss decreased throughout the fine-tuning process.
- Despite the reduction in training loss, overall factual accuracy did not improve.
- Fine-tuning improved one response, deteriorated one response and left the scores of 13 responses unchanged.
- Both models generated unsupported information when answering questions concerning unavailable information.
- Mean inference time decreased by 55.98%, while mean response length decreased by 70.47%.
- Shorter responses may explain the reduced inference time rather than improved computational efficiency.

### Technical Challenges and Resolutions

Several technical challenges were encountered during implementation:

- Initial GPU allocation difficulties in Google Colab were resolved by reconnecting to a Tesla T4 GPU runtime.
- A missing TRL library following a runtime change was resolved by reinstalling the required libraries.
- An incompatible SFTConfig argument was resolved by inspecting the installed library's supported parameters and replacing `warmup_ratio` with `warmup_steps`.
- A GPU runtime disconnection occurred after comparative evaluation. Saved artefacts and recorded evaluation outputs were recovered using a CPU runtime without repeating model training or inference.

The recovery process is documented in the notebook, and the recovery script is included in the laboratory directory.

### Limitations

The small training and evaluation datasets, absence of explicit unknown-information training examples, manual scoring and lack of hyperparameter optimisation limited the effectiveness and generalisability of the experiment.

Future improvements could include larger and more diverse training datasets, explicit examples of unavailable information and experimentation with alternative fine-tuning configurations.

## 7. Learning Outcomes

Through completing this laboratory, the following knowledge and practical skills were developed:

- Understanding GPU requirements for LLM fine-tuning.
- Selecting and loading instruction-tuned language models.
- Creating and formatting domain-specific datasets.
- Understanding parameter-efficient fine-tuning techniques.
- Configuring LoRA using the PEFT library.
- Implementing supervised fine-tuning using SFTTrainer.
- Analysing training loss and parameter efficiency.
- Evaluating factual accuracy and generalisation.
- Identifying hallucinations and limitations in generated responses.
- Saving model adapters and experimental evidence.
- Recovering experimental artefacts following runtime disconnection.

## 8. Conclusion

This laboratory successfully implemented a parameter-efficient fine-tuning workflow using LoRA. Although the fine-tuned model demonstrated reduced training loss and shorter generated responses, it did not achieve improved overall factual accuracy.

The findings highlight that successful optimisation of training loss does not necessarily translate into improved domain-specific performance. Appropriate dataset design, training configurations and independent evaluation remain essential for effective language model adaptation.

## 9. Reproducibility

The original training and comparative inference experiments were conducted using an NVIDIA Tesla T4 GPU in Google Colab. Subsequent comparative analysis and visualisation were completed using a CPU runtime following GPU usage restrictions.

The notebook, datasets, trained adapter, configuration files and experimental results are included in this directory. The saved adapter files were verified, although a separate model reloading experiment was not conducted.
