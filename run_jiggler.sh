#!/bin/bash

# Mouse Jiggler Runner Script
# Simple script to run the mouse jiggler using uv

set -e  # Exit on error

# Colors for output (optional, works on most terminals)
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🎯 Starting Mouse Jiggler...${NC}"
echo "📍 Working directory: $(pwd)"

# Check if we're in the right directory
if [ ! -f "mouse_jiggler.py" ]; then
    echo -e "${RED}❌ Error: mouse_jiggler.py not found in current directory${NC}"
    echo "Please run this script from the jiggler directory"
    exit 1
fi

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}⚠️  Warning: uv not found. Trying with python/pip instead...${NC}"
    if command -v python3 &> /dev/null; then
        python3 mouse_jiggler.py "$@"
    else
        echo -e "${RED}❌ Error: Neither uv nor python3 found. Please install uv or Python.${NC}"
        exit 1
    fi
else
    # Run the mouse jiggler using uv
    echo "🚀 Running mouse jiggler with uv..."
    uv run python mouse_jiggler.py "$@"
fi