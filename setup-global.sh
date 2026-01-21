#!/bin/bash

# ============================================================
# Crew Global Installation Script (Linux/macOS)
# Installs MCP servers + /crew commands globally
# ============================================================

echo ""
echo "============================================================"
echo "  Crew Global Installation"
echo "============================================================"
echo ""

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 not found. Please install Python 3.8+"
    exit 1
fi

# Run Python setup script
python3 "$SCRIPT_DIR/setup-global.py" "$@"
exit_code=$?

if [ $exit_code -ne 0 ]; then
    echo ""
    echo "Installation failed."
    exit 1
fi

exit 0
