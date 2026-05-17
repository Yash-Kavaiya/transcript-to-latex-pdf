#!/bin/bash
# Install transcript-to-latex-pdf skill

set -e

SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/transcript-to-latex-pdf"
HERMES_DIR="$HOME/.hermes/skills/transcript-to-latex-pdf"

echo "Installing transcript-to-latex-pdf skill..."
mkdir -p "$HERMES_DIR"
cp -r "$SKILL_DIR/"* "$HERMES_DIR/"
echo "✓ Skill installed successfully!"
echo "You can now use: skill_view(name='transcript-to-latex-pdf')"