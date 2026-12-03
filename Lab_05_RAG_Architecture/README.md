
# Lab 05 – Retrieval-Augmented Generation (RAG)

**Module:** PUSL3205 – Large Language Models and Generative AI

## 1. Objective

The objective of this laboratory was to understand, implement and evaluate Retrieval-Augmented Generation architectures for document-grounded university knowledge assistants.

The laboratory consisted of two parts, covering basic RAG implementation and advanced multilingual retrieval.

## 2. Laboratory Activities

### Part 01 – Basic RAG Architecture

Development of a University AI Assistant capable of processing multiple PDF documents, retrieving relevant information and generating context-based responses using a local language model.

Key features include:

- Multiple PDF uploads.
- Document chunking and embedding generation.
- Persistent vector storage using ChromaDB.
- Semantic similarity retrieval.
- Context-based answer generation.
- Duplicate document detection.
- Source and page number attribution.
- Interactive Streamlit interface.

[View Part 01 Implementation and Documentation](Part_01_Basic_RAG/README.md)

### Part 02 – Group 05: Multilingual University RAG

A group investigation comparing multilingual retrieval strategies for English, Sinhala and Tamil questions against an English-language university handbook.

Three retrieval approaches were evaluated:

- Direct multilingual retrieval.
- Verified English-equivalent retrieval.
- Combined retrieval using Reciprocal Rank Fusion.

[View Part 02 Implementation and Documentation](Part_02_Group_05_Multilingual_RAG/README.md)

[View Group 05 Technical Report](Part_02_Group_05_Multilingual_RAG/Lab05_report.pdf)

## 3. Results and Evidence

Part 01 demonstrated document-grounded question answering, multiple PDF processing and source attribution.

Part 02 produced the following experimental results:

| Retrieval Method | Hit@4 |
|---|---:|
| Direct Multilingual Retrieval | 66.7% |
| Verified English-Equivalent Retrieval | 100.0% |
| Combined Retrieval (RRF) | 77.8% |

These results represent retrieval success within a small, controlled evaluation dataset rather than generated-answer accuracy.

Detailed experimental evidence is available within the respective laboratory folders.

## 4. Observations

- RAG provides access to external knowledge without requiring model fine-tuning.
- Retrieval quality directly influences the reliability of document-grounded responses.
- Multilingual queries introduce additional retrieval challenges.
- Verified query equivalents can improve cross-lingual retrieval.
- More complex retrieval strategies do not necessarily produce better results.
- Retrieval accuracy and generated-answer accuracy require separate evaluation.

## 5. Learning Outcomes

- Understanding basic and advanced RAG architectures.
- Implementing document processing and vector retrieval pipelines.
- Integrating local language models with external knowledge sources.
- Developing interactive AI applications using Streamlit.
- Investigating multilingual retrieval techniques.
- Comparing retrieval approaches using quantitative evaluation.
- Critically analysing system limitations and reliability.

## 6. Conclusion

This laboratory provided practical experience in developing document-grounded AI applications and evaluating advanced retrieval strategies.

The two activities demonstrated the importance of document processing, embedding selection, retrieval quality, source attribution and critical evaluation when developing reliable RAG systems.
