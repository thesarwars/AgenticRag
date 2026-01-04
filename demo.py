#!/usr/bin/env python3
"""
Demo script showing the Agentic RAG system capabilities
Run this to see the system in action (requires OPENAI_API_KEY)
"""
import os
import sys


def check_setup():
    """Check if the system is properly set up"""
    print("🔍 Checking setup...")
    
    # Check API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not set")
        print("\nPlease set your API key:")
        print("  export OPENAI_API_KEY='your-key-here'")
        print("\nOr the system will prompt you when running main.py")
        return False
    
    print("✓ OPENAI_API_KEY is set")
    
    # Check modules
    try:
        from document_processor import DocumentChunker
        from vector_store import VectorStore
        from retrieval_tool import RetrievalTool
        from agentic_rag import AgenticRAG
        print("✓ All modules available")
    except ImportError as e:
        print(f"❌ Module import failed: {e}")
        return False
    
    # Check documents
    if not os.path.exists("./documents"):
        print("❌ Documents directory not found")
        return False
    
    doc_count = len([f for f in os.listdir("./documents") if f.endswith(('.txt', '.md'))])
    print(f"✓ Found {doc_count} documents")
    
    return True


def demo_questions():
    """Return demo questions to ask"""
    return [
        {
            "question": "What is Python?",
            "description": "Basic question about Python"
        },
        {
            "question": "Explain the difference between supervised and unsupervised learning",
            "description": "Machine learning concepts comparison"
        },
        {
            "question": "What is backpropagation and why is it important?",
            "description": "Deep learning technical question"
        },
        {
            "question": "How do I prevent overfitting in machine learning models?",
            "description": "Practical ML question"
        }
    ]


def run_demo():
    """Run the demo"""
    print("\n" + "="*60)
    print("🤖 AGENTIC RAG SYSTEM DEMO")
    print("="*60 + "\n")
    
    if not check_setup():
        print("\n❌ Setup incomplete. Please fix the issues above.")
        return
    
    print("\n✅ Setup complete! Starting demo...\n")
    print("="*60)
    print("This demo will:")
    print("1. Index the knowledge base documents")
    print("2. Ask several questions")
    print("3. Show the agent using retrieval + self-reflection")
    print("="*60)
    
    input("\nPress ENTER to continue...")
    
    # Import and setup
    from document_processor import DocumentChunker
    from vector_store import VectorStore
    from retrieval_tool import RetrievalTool
    from agentic_rag import AgenticRAG
    
    print("\n📚 Loading and indexing documents...")
    chunker = DocumentChunker(chunk_size=500, chunk_overlap=50)
    documents = chunker.load_documents_from_directory("./documents")
    chunks = chunker.process_documents(documents)
    print(f"   Created {len(chunks)} chunks from {len(documents)} documents")
    
    print("\n🗄️  Setting up vector store...")
    vector_store = VectorStore(collection_name="demo_kb")
    
    existing = vector_store.count_documents()
    if existing == 0:
        print("   No existing embeddings found, generating...")
        vector_store.add_documents(chunks)
    else:
        print(f"   Using existing {existing} embeddings")
    
    print("\n🤖 Initializing agentic RAG system...")
    retrieval_tool = RetrievalTool(vector_store)
    agent = AgenticRAG(retrieval_tool, model="gpt-4o-mini")
    
    # Run demo questions
    questions = demo_questions()
    
    print("\n" + "="*60)
    print("🎯 DEMO QUESTIONS")
    print("="*60)
    
    for i, q in enumerate(questions, 1):
        print(f"\n{'='*60}")
        print(f"Question {i}/{len(questions)}: {q['description']}")
        print(f"{'='*60}")
        print(f"\n❓ {q['question']}")
        
        # Ask with verbose mode for first question
        verbose = (i == 1)
        
        if verbose:
            print("\n[Verbose mode enabled - showing full agentic process]\n")
        
        result = agent.answer_question(
            q['question'],
            use_reflection=True,
            verbose=verbose
        )
        
        if not verbose:
            print(f"\n💡 Answer:\n{result['answer']}")
        
        if result.get('evaluation'):
            eval_data = result['evaluation']
            print(f"\n📊 Quality Metrics:")
            print(f"   Confidence: {eval_data.get('confidence_score', 'N/A')}/10")
            print(f"   Grounded: {'✓' if eval_data.get('is_grounded') else '✗'}")
            print(f"   Accurate: {'✓' if eval_data.get('is_accurate') else '✗'}")
        
        if i < len(questions):
            input("\n⏵ Press ENTER for next question...")
    
    print("\n" + "="*60)
    print("✅ Demo Complete!")
    print("="*60)
    print("\nTo try it yourself, run:")
    print("  python main.py")
    print("\nFor more examples, see examples.py")
    print("="*60 + "\n")


if __name__ == "__main__":
    try:
        run_demo()
    except KeyboardInterrupt:
        print("\n\n👋 Demo cancelled")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
