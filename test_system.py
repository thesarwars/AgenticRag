"""
Simple test to verify the RAG system components
"""
import os
import sys


def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        from document_processor import DocumentChunker
        from vector_store import VectorStore
        from retrieval_tool import RetrievalTool
        from agentic_rag import AgenticRAG
        print("✓ All imports successful")
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        return False


def test_document_chunking():
    """Test document chunking"""
    print("\nTesting document chunking...")
    try:
        from document_processor import DocumentChunker
        
        chunker = DocumentChunker(chunk_size=100, chunk_overlap=20)
        test_text = "This is a test. " * 50  # Long text
        
        chunks = chunker.chunk_text(test_text, metadata={"source": "test"})
        
        assert len(chunks) > 1, "Should create multiple chunks"
        assert all('text' in chunk for chunk in chunks), "All chunks should have text"
        assert all('metadata' in chunk for chunk in chunks), "All chunks should have metadata"
        
        print(f"✓ Chunking works - created {len(chunks)} chunks")
        return True
    except Exception as e:
        print(f"✗ Chunking failed: {e}")
        return False


def test_document_loading():
    """Test loading documents from directory"""
    print("\nTesting document loading...")
    try:
        from document_processor import DocumentChunker
        
        chunker = DocumentChunker()
        documents = chunker.load_documents_from_directory("./documents")
        
        if len(documents) == 0:
            print("⚠ No documents found in ./documents directory")
            return True
        
        print(f"✓ Loaded {len(documents)} documents")
        
        # Test processing
        chunks = chunker.process_documents(documents)
        print(f"✓ Processed into {len(chunks)} chunks")
        return True
    except Exception as e:
        print(f"✗ Document loading failed: {e}")
        return False


def test_vector_store_init():
    """Test vector store initialization (without adding documents)"""
    print("\nTesting vector store initialization...")
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠ Skipped - requires OPENAI_API_KEY")
        return True
    
    try:
        from vector_store import VectorStore
        
        # Use a test collection
        vector_store = VectorStore(collection_name="test_collection")
        count = vector_store.count_documents()
        
        print(f"✓ Vector store initialized with {count} documents")
        
        # Cleanup
        vector_store.clear_collection()
        print("✓ Collection cleared")
        return True
    except Exception as e:
        print(f"✗ Vector store initialization failed: {e}")
        return False


def test_retrieval_tool():
    """Test retrieval tool initialization"""
    print("\nTesting retrieval tool...")
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠ Skipped - requires OPENAI_API_KEY")
        return True
    
    try:
        from vector_store import VectorStore
        from retrieval_tool import RetrievalTool
        
        vector_store = VectorStore(collection_name="test_collection")
        retrieval_tool = RetrievalTool(vector_store)
        
        # Get tool definition
        tool_def = retrieval_tool.get_tool_definition()
        assert tool_def['type'] == 'function', "Should be a function tool"
        assert 'function' in tool_def, "Should have function definition"
        
        print("✓ Retrieval tool initialized")
        print(f"✓ Tool name: {tool_def['function']['name']}")
        
        # Cleanup
        vector_store.clear_collection()
        return True
    except Exception as e:
        print(f"✗ Retrieval tool failed: {e}")
        return False


def test_agent_init():
    """Test agent initialization"""
    print("\nTesting agent initialization...")
    
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠ Skipped - requires OPENAI_API_KEY")
        return True
    
    try:
        from vector_store import VectorStore
        from retrieval_tool import RetrievalTool
        from agentic_rag import AgenticRAG
        
        vector_store = VectorStore(collection_name="test_collection")
        retrieval_tool = RetrievalTool(vector_store)
        agent = AgenticRAG(retrieval_tool)
        
        print("✓ Agent initialized successfully")
        
        # Test reset
        agent.reset_conversation()
        print("✓ Conversation reset works")
        
        # Cleanup
        vector_store.clear_collection()
        return True
    except Exception as e:
        print(f"✗ Agent initialization failed: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("RAG SYSTEM TESTS")
    print("=" * 60)
    
    tests = [
        test_imports,
        test_document_chunking,
        test_document_loading,
        test_vector_store_init,
        test_retrieval_tool,
        test_agent_init
    ]
    
    results = []
    for test in tests:
        results.append(test())
    
    print("\n" + "=" * 60)
    print("TEST RESULTS")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("✓ All tests passed!")
        return 0
    else:
        print("✗ Some tests failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
