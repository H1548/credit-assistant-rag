# Credit Risk RAG Assistant

Credit Risk RAG Assistant is a cloud-deployed AI prototype that allows users to upload a financial PDF document and ask questions about its contents.

The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant sections from the uploaded document and generate a structured, evidence-backed credit risk response.

The project is designed to explore how LLM-based systems can support financial research workflows by helping users extract key risks, supporting evidence, missing information, and confidence signals from long financial documents.

Available to use through this URL: https://credit-rag-frontend.politesmoke-cbbdad27.uksouth.azurecontainerapps.io

---

## Project Description

Financial analysts and research teams often work with large, text-heavy documents such as annual reports, financial statements, sector reports, and credit research documents. Reviewing these documents manually can be time-consuming, especially when users need to identify specific risks, evidence, or missing information.

This project demonstrates how a RAG-based system can assist with that workflow.

Users interact with a Streamlit frontend where they can upload a PDF and ask a question about the document. The frontend sends the request to a FastAPI backend, which handles document processing, retrieval, answer generation, and validation.

The backend extracts the PDF text, splits it into chunks, stores those chunks in ChromaDB, retrieves the most relevant sections for the user’s question, and passes the retrieved context to an LLM. The final answer is returned in a strict structured format.

---

## What the System Does

The system allows a user to:

- Upload a financial PDF document
- Ask natural-language questions about the document
- Retrieve answers based only on the uploaded document
- Receive key credit risks in a structured format
- View supporting evidence for generated claims
- See missing information when the document does not contain enough detail
- Receive a confidence level for the answer
- See whether the answer needs human review
- View validation warnings when the output may be incomplete or uncertain

---

## Example Questions

A user might ask:

```text
What are the main credit risks mentioned in this document?

What does the document say about liquidity risk?

Are there any risks related to debt or refinancing?

What information is missing for a full credit assessment?

Summarise the company’s key financial risks.
```

## Example Output
```json 
{
  "answer": "The document suggests that the main credit risks relate to liquidity pressure, increased leverage, and uncertainty around future cash flow generation.",
  "key_risks": [
    "Liquidity pressure",
    "Increased leverage",
    "Cash flow uncertainty"
  ],
  "evidence": [
    {
      "claim": "The company reported increased borrowing during the period.",
      "source": "annual_report.pdf",
      "page": 42
    }
  ],
  "missing_information": [
    "The document does not provide a detailed debt maturity schedule."
  ],
  "confidence": "medium",
  "needs_human_review": true,
  "validation_warnings": [
    "Some information required for a full credit assessment was missing."
  ]
}
```

## Structured Output
The system returns responses using a strict Pydantic schema:
```python 
class CreditRiskAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")

    answer: str
    key_risks: list[str]
    evidence: list[Evidence]
    missing_information: list[str]
    confidence: Literal["low", "medium", "high"]
    needs_human_review: bool
    validation_warnings: list[str]
```
This ensures the model output is consistent, structured, and easier to validate.

## How It works
```text
User uploads PDF
    ↓
Backend extracts document text
    ↓
Text is split into chunks
    ↓
Chunks are stored in ChromaDB
    ↓
User asks a question
    ↓
Relevant chunks are retrieved
    ↓
LLM generates a structured answer
    ↓
Validation checks are applied
    ↓
Structured response is returned to the frontend
```
## Architecture
The project uses a separate frontend and backend architecture.
```text
User
  ↓
Streamlit Frontend
  ↓
FastAPI Backend
  ↓
RAG Pipeline
  ↓
ChromaDB + LLM
  ↓
Structured Credit Risk Answer
```
The frontend is responsible for user interaction, while the backend handles the AI workflow.

This separation makes the system easier to test, deploy, and extend.

## Tech Stack 
- Python
- FastAPI
- Streamlit
- Pydantic
- ChromaDB
- Docker
- Azure Container Apps
- Azure Container Registry
- OpenAI API
- PDF text extraction (PymuPDF)

## Key Design Decisions
### RAG Instead of Direct LLM Prompting

The system does not ask the LLM to answer from general knowledge. Instead, it retrieves relevant sections from the uploaded PDF and uses those sections as context.

This makes the output more grounded in the source document.

### Structured Output

The answer is returned in a predefined schema rather than free-form text. This makes the output easier to validate and display in the frontend.

### Evidence-Based Responses

The system is designed to include supporting evidence for generated claims. This is important in financial workflows where users need to understand where an answer came from.

### Human Review Flag

The needs_human_review field is included because AI outputs in financial workflows should not always be trusted automatically. If the answer has low confidence, missing information, or validation warnings, it can be flagged for manual review.

### Frontend and Backend Separation

The system uses Streamlit for the user interface and FastAPI for the backend API. This demonstrates a more realistic application structure than keeping all logic inside one script.

## Current Limitations

This project is a prototype. Current limitations include:

- It supports PDF documents only
- It does not provide financial advice or official credit ratings
- It depends on the quality of the uploaded document and extracted text
- It does not yet include user authentication
- It does not yet support multi-document comparison
- Vector storage is currently designed for prototype use
- Human review is still required for any serious financial use

## Future Improvements

Possible improvements include:

- Add support for multiple documents
- Add document comparison
- Add persistent cloud storage for uploaded documents
- Add authentication
- Add better confidence scoring
- Add evaluation metrics for answer quality and evidence accuracy
- Add support for annual reports, earnings transcripts, and sector outlook documents
- Add a managed vector database
- Add monitoring and logging
- Add automated tests for the RAG pipeline

## Disclaimer

This project is for educational and portfolio purposes only.

It does not provide financial advice, investment advice, or official credit ratings. Outputs should be reviewed by a qualified human before being used for any financial decision-making.

## Author

Hasan Farooq  
MSc Cybersecurity | Machine Learning | AI 