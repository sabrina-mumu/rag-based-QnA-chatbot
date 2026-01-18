from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.logger import logger


def get_text_chunks(page_metadata, chunk_size=7000, chunk_overlap=700):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = []
    metadatas = []

    for item in page_metadata:
        split = splitter.split_text(item["text"])

        for ch in split:
            chunks.append(ch)
            metadatas.append({
                "source": item["source"],
                "page": item["page"]
            })

    logger.info(f"Created {len(chunks)} chunks")
    return chunks, metadatas
