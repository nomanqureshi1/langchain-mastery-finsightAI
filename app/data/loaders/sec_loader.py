from sec_edgar_downloader import Downloader
from langchain_community.document_loaders import UnstructuredHTMLLoader
from langchain_core.documents import Document
import os, glob, re

def fetch_filings(ticker: str, filing_type: str = "10-K", count: int = 3, dest="./filings"):
    dl = Downloader("FinSight", "research@finsight.local", dest)
    dl.get(filing_type, ticker, limit=count)

def load_filing_docs(ticker: str, filing_type: str = "10-K") -> list[Document]:
    pattern = f"./filings/sec-edgar-filings/{ticker}/{filing_type}/*/full-submission.txt"
    docs = []
    for path in glob.glob(pattern):
        with open(path, "r", errors="ignore") as f:
            raw = f.read()
        # Strip XBRL/HTML to readable text
        text = re.sub(r"<[^>]+>", " ", raw)
        text = re.sub(r"\s+", " ", text).strip()
        accession = os.path.basename(os.path.dirname(path))
        docs.append(Document(
            page_content=text,
            metadata={
                "source": path,
                "ticker": ticker,
                "filing_type": filing_type,
                "accession": accession,
            },
        ))
    return docs
