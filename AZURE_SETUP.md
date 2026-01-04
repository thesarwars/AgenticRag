# Azure OpenAI Configuration Guide

The system now supports both **Standard OpenAI** and **Azure OpenAI**. Here's how to configure Azure OpenAI:

## Option 1: Using Environment Variables (Recommended)

Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env
```

Edit `.env` and add your Azure OpenAI credentials:

```bash
# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=your-azure-api-key-here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_NAME=your-gpt-deployment-name
AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME=your-embedding-deployment-name
```

### How to Get These Values:

1. **AZURE_OPENAI_API_KEY**: 
   - Go to Azure Portal → Your OpenAI Resource → Keys and Endpoint
   - Copy either KEY 1 or KEY 2

2. **AZURE_OPENAI_ENDPOINT**: 
   - Same location as API key
   - Format: `https://YOUR-RESOURCE-NAME.openai.azure.com/`

3. **AZURE_OPENAI_DEPLOYMENT_NAME**: 
   - Go to Azure OpenAI Studio → Deployments
   - Use the name of your GPT model deployment (e.g., "gpt-4", "gpt-35-turbo")

4. **AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME**: 
   - Same as above, but for your embedding model
   - Usually "text-embedding-ada-002"

5. **AZURE_OPENAI_API_VERSION**: 
   - Use `2024-02-15-preview` (default)
   - Or check Azure docs for latest version

### Load Environment Variables

Then load the variables before running:

```bash
# If you have python-dotenv installed
pip install python-dotenv

# Or manually export
export AZURE_OPENAI_API_KEY="your-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_DEPLOYMENT_NAME="gpt-4"
export AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME="text-embedding-ada-002"
export AZURE_OPENAI_API_VERSION="2024-02-15-preview"
```

## Option 2: Interactive Prompt

Simply run the program without setting environment variables:

```bash
python main.py
```

The system will detect no API key and prompt you to choose:
1. Standard OpenAI
2. Azure OpenAI

Select option 2 and enter your credentials when prompted.

## Option 3: Export in Terminal

Set environment variables directly in your terminal session:

```bash
export AZURE_OPENAI_API_KEY="your-azure-api-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_DEPLOYMENT_NAME="gpt-4"
export AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME="text-embedding-ada-002"
export AZURE_OPENAI_API_VERSION="2024-02-15-preview"

# Then run
python main.py
```

## Option 4: Add to Shell Profile (Permanent)

Add to your `~/.zshrc` or `~/.bashrc`:

```bash
# Azure OpenAI Configuration
export AZURE_OPENAI_API_KEY="your-azure-api-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_DEPLOYMENT_NAME="gpt-4"
export AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME="text-embedding-ada-002"
export AZURE_OPENAI_API_VERSION="2024-02-15-preview"
```

Then reload your shell:
```bash
source ~/.zshrc  # or source ~/.bashrc
```

## Verify Configuration

The system will automatically detect Azure OpenAI when `AZURE_OPENAI_API_KEY` is set.

You can verify by running:

```bash
python -c "import os; print('Using Azure OpenAI:', bool(os.getenv('AZURE_OPENAI_API_KEY')))"
```

## Example .env File

Here's a complete example `.env` file:

```bash
# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=abc123def456ghi789jkl012mno345pqr678stu901vwx234yz
AZURE_OPENAI_ENDPOINT=https://my-company-openai.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME=text-embedding-ada-002

# Optional: ChromaDB settings
# CHROMA_PERSIST_DIR=./chroma_db
# COLLECTION_NAME=knowledge_base
```

## Common Deployment Names

**GPT Models** (for chat/completions):
- `gpt-4`
- `gpt-35-turbo` (note: 35, not 3.5)
- `gpt-4-turbo`
- `gpt-4o`

**Embedding Models**:
- `text-embedding-ada-002`
- `text-embedding-3-small`
- `text-embedding-3-large`

⚠️ **Important**: Use the **deployment name** you created in Azure OpenAI Studio, not the model name. These can be different!

## Troubleshooting

### Error: "Resource not found"
- Check your `AZURE_OPENAI_ENDPOINT` is correct
- Ensure it ends with a `/`
- Verify the resource exists in Azure Portal

### Error: "Deployment not found"
- Verify deployment names in Azure OpenAI Studio → Deployments
- Deployment names are case-sensitive
- Make sure deployments are in "Succeeded" state

### Error: "Invalid API key"
- Regenerate key in Azure Portal
- Make sure there are no extra spaces
- Try the other key (KEY 1 vs KEY 2)

### Error: "API version not supported"
- Try `2024-02-15-preview`
- Check Azure docs for supported versions

## Running the System

Once configured, run normally:

```bash
# Start the chat interface
python main.py

# Run the demo
python demo.py

# Run tests
python test_system.py
```

The system will automatically use Azure OpenAI for both embeddings and chat completions!

## Benefits of Azure OpenAI

- ✅ Enterprise-grade security
- ✅ Data privacy and compliance
- ✅ No data used for model training
- ✅ Azure integration and management
- ✅ Regional deployment options
- ✅ SLA guarantees

---

Need help? Check the [main README](README.md) or create an issue.
