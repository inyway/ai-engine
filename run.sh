#!/bin/bash
# Local development script for ai-engine

set -e

# Check if ai-core is installed
if ! python -c "import ai_core" 2>/dev/null; then
    echo "ai-core not found. Installing from local source..."
    pip install -e ../ai-core
fi

# Install ai-engine dependencies
pip install -e ".[local]"

# Run the server
echo "Starting ai-engine on http://localhost:8000"
echo "API docs: http://localhost:8000/docs"
echo ""
uvicorn app.main:app --reload --port 8000
