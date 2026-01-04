"""
Document processing module for chunking and preparing documents for RAG.
"""
from typing import List, Dict
import os


class DocumentChunker:
    """Chunks documents into smaller pieces for embedding."""
    
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        """
        Initialize the document chunker.
        
        Args:
            chunk_size: Maximum size of each chunk in characters
            chunk_overlap: Number of characters to overlap between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def chunk_text(self, text: str, metadata: Dict = None) -> List[Dict]:
        """
        Chunk a single text into smaller pieces.
        
        Args:
            text: The text to chunk
            metadata: Optional metadata to attach to each chunk
            
        Returns:
            List of dictionaries with 'text' and 'metadata' keys
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + self.chunk_size
            chunk_text = text[start:end]
            
            # Try to break at sentence boundaries
            if end < len(text):
                last_period = chunk_text.rfind('.')
                last_newline = chunk_text.rfind('\n')
                break_point = max(last_period, last_newline)
                
                if break_point > self.chunk_size * 0.5:  # Only break if we're past halfway
                    chunk_text = chunk_text[:break_point + 1]
                    end = start + break_point + 1
            
            chunk_metadata = metadata.copy() if metadata else {}
            chunk_metadata['chunk_index'] = len(chunks)
            
            chunks.append({
                'text': chunk_text.strip(),
                'metadata': chunk_metadata
            })
            
            start = end - self.chunk_overlap
            
        return chunks
    
    def load_documents_from_directory(self, directory: str) -> List[Dict]:
        """
        Load all text documents from a directory.
        
        Args:
            directory: Path to directory containing text files
            
        Returns:
            List of document dictionaries
        """
        documents = []
        
        if not os.path.exists(directory):
            print(f"Directory {directory} does not exist")
            return documents
        
        for filename in os.listdir(directory):
            if filename.endswith('.txt') or filename.endswith('.md'):
                filepath = os.path.join(directory, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        documents.append({
                            'text': content,
                            'metadata': {'source': filename, 'filepath': filepath}
                        })
                except Exception as e:
                    print(f"Error loading {filename}: {e}")
        
        return documents
    
    def process_documents(self, documents: List[Dict]) -> List[Dict]:
        """
        Process a list of documents into chunks.
        
        Args:
            documents: List of document dictionaries with 'text' and 'metadata'
            
        Returns:
            List of chunked documents
        """
        all_chunks = []
        
        for doc in documents:
            chunks = self.chunk_text(doc['text'], doc.get('metadata', {}))
            all_chunks.extend(chunks)
        
        return all_chunks
