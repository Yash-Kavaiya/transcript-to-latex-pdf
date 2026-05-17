---
name: transcript-to-latex-pdf
description: Converts any text, transcript, meeting notes, or educational content into a detailed, professional LaTeX PDF with full information, tables, charts, diagrams, and plotted visualizations. Use when you need polished, visual, publication-ready notes from raw content.
---

# Transcript to LaTeX PDF Notes

Converts raw text or transcripts into comprehensive, visually rich LaTeX PDF documents with expert-level formatting.

## Overview

This skill transforms unstructured content (talks, videos, meetings, research notes) into structured, professional PDF notes using LaTeX. It includes:
- Full detailed explanations and sections
- Beautiful `tcolorbox` highlighted key concept and info boxes
- Professional tables using booktabs
- Expert-level TikZ diagrams with rounded corners, proper alignment, and clean styling
- Clean Google-inspired color theme with consistent primary colors
- Professional headers, footers, and page numbering
- High-quality typography and layout suitable for publication or educational use

## When to Use

- Summarizing long transcripts or video content
- Creating study notes or educational materials
- Turning meeting notes into actionable reports
- Preparing content for the "30 Days of CX Agent Studio" series or book chapters
- Any scenario requiring visual, detailed, shareable PDF output

**When NOT to use:** Simple one-paragraph summaries or quick text exports.

## Core Workflow

1. **Receive Input** — Accept raw text, transcript, or notes from user
2. **Analyze Content** — Identify key themes, data points, comparisons, processes, and statistics
3. **Plan Structure** — Decide on sections, tables, visuals needed
4. **Generate Visuals** — Create plots, charts, and diagrams using Python or TikZ
5. **Build LaTeX Source** — Write a complete .tex file using professional template
6. **Compile PDF** — Run pdflatex (twice for references and TOC)
7. **Review & Iterate** — Offer to refine based on output

## Requirements

- `pdflatex` (texlive or equivalent)
- Python 3 with: matplotlib, numpy, pandas (for charts)
- TikZ for high-quality diagrams (included in modern TeX distributions)

## Usage

Provide the content directly or point to a file. The agent will generate a polished PDF using the professional template featuring:

- Rounded boxes for key concepts
- Expert TikZ network diagrams
- Clean Google color palette
- Proper headers and footers
- No generation meta-text in final output

## Output Format

- Professional LaTeX document (A4)
- Title page with date and source
- Table of Contents
- Numbered sections with rich explanations
- Embedded tables, figures, and diagrams
- Google-inspired color theme
- Clean, readable typography suitable for sharing or printing

## Output Quality Standards (User Preference)

Always produce expert-level LaTeX output with these characteristics:

- Use `tcolorbox` for highlighted key concept boxes and info boxes with rounded corners and proper padding.
- All TikZ diagrams must have rounded corners (minimum 4–6pt), consistent node alignment, balanced spacing, and professional visual hierarchy.
- Apply a cohesive Google-inspired color palette (primary blue #4285F4, green #34A853, red #EA4335, yellow #FBBC05) across boxes, diagrams, and headings.
- Include professional headers and footers with section title on the left and page numbers on the right.
- Never include any meta-generation text (e.g., “This document was generated using...”) in the final PDF.
- Tables must use booktabs with proper alignment and spacing.
- Table of Contents must follow a clean **index style** (simple list with page numbers), not boxed or heavily bordered designs.
- Content must be significantly expanded with rich, detailed explanations rather than short summaries. Each section should provide substantial context, technical depth, and system design relevance.

These standards were established after iterative user feedback requesting higher visual quality, cleaner formatting, and more detailed content.

This skill is ideal for your CX Agent Studio book and educational series.