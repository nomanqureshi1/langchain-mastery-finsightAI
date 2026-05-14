import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

SECTION_RE = re.compile(r"Item\s+(\d+[A-Z]?)\.?\s+([A-Z][^\n]{2,80})", re.IGNORECASE)

def split_10k(docs: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
        chunk_size=512, chunk_overlap=64
    )
    out = []
    for doc in docs:
        # Find section markers
        text = doc.page_content
        markers = [(m.start(), m.group(1), m.group(2).strip())
                   for m in SECTION_RE.finditer(text)]
        markers.append((len(text), None, None))

        for i in range(len(markers) - 1):
            start, item, title = markers[i]
            end, _, _ = markers[i + 1]
            section_text = text[start:end]
            section_doc = Document(
                page_content=section_text,
                metadata={**doc.metadata, "item": item, "section_title": title},
            )
            out.extend(splitter.split_documents([section_doc]))
    return out
