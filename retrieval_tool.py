"""
Retrieval tool for the agent to access domain knowledge.
"""
from typing import List, Dict, Optional
from vector_store import VectorStore


class RetrievalTool:
    """Tool for retrieving relevant documents from the knowledge base."""
    
    def __init__(self, vector_store: VectorStore):
        """
        Initialize the retrieval tool.
        
        Args:
            vector_store: VectorStore instance to use for retrieval
        """
        self.vector_store = vector_store
    
    def retrieve(self, query: str, top_k: int = 5) -> str:
        """
        Retrieve relevant documents for a query.
        
        Args:
            query: The search query
            top_k: Number of documents to retrieve
            
        Returns:
            Formatted string of retrieved documents
        """
        results = self.vector_store.retrieve(query, top_k=top_k)
        
        if not results:
            return "No relevant documents found."
        
        # Format the results
        formatted_results = []
        for i, doc in enumerate(results, 1):
            source = doc['metadata'].get('source', 'Unknown')
            text = doc['text']
            formatted_results.append(
                f"[Document {i} - Source: {source}]\n{text}\n"
            )
        
        return "\n".join(formatted_results)
    
    def get_tool_definition(self) -> Dict:
        """
        Get the tool definition for OpenAI function calling.
        
        Returns:
            Tool definition dictionary
        """
        return {
            "type": "function",
            "function": {
                "name": "retrieve_knowledge",
                "description": "Retrieve relevant documents from the knowledge base to answer questions. Use this when you need domain-specific information to answer a question.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "The search query to find relevant documents"
                        },
                        "top_k": {
                            "type": "integer",
                            "description": "Number of documents to retrieve (default: 5)",
                            "default": 5
                        }
                    },
                    "required": ["query"]
                }
            }
        }
    
    def execute_tool_call(self, tool_call) -> str:
        """
        Execute a tool call from the agent.
        
        Args:
            tool_call: Tool call object from OpenAI
            
        Returns:
            Retrieved documents as a string
        """
        import json
        
        # Parse arguments
        args = json.loads(tool_call.function.arguments)
        query = args.get('query', '')
        top_k = args.get('top_k', 5)
        
        # Retrieve documents
        return self.retrieve(query, top_k)
