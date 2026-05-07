class Chunking():
    def chunk_text(self, pages:list[dict], chunk_size = 800, overlap = 200) -> list[dict]:

        chunks = []

        for page in pages:
            text = page["text"]
            start = 0

            while start < len(text):
                end = start + chunk_size
                chunk = text[start:end]

                chunks.append(
                    {
                        "text": chunk,
                        "source": page["source"],
                        "page": page["page"],
                    }
                )

                start += chunk_size - overlap

        return chunks

