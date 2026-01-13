---
name: skill-editor
description: Review, append, and rewrite SKILL.md files to improve quality and effectiveness. Use when Claude needs to (1) audit an existing skill against best practices, (2) add new sections, examples, or references to a skill, (3) refactor or rewrite a skill for clarity, conciseness, or better structure, or (4) fix common skill anti-patterns.
---

# Skill Editor

Edit and improve SKILL.md files for maximum effectiveness.

## Core Editing Principles

1. **Context window is precious** - Every token must justify its cost
2. **Claude is smart** - Only include what Claude doesn't already know
3. **Progressive disclosure** - Keep SKILL.md lean, split details into references
4. **Imperative form** - Use "Do X" not "You should do X"

## Operations

### Review Mode

Audit a skill against this checklist:

**Frontmatter**
- [ ] Has `name` and `description` fields only
- [ ] Description includes WHAT the skill does AND WHEN to use it
- [ ] No "When to Use" section in body (belongs in description)

**Structure**
- [ ] Under 500 lines (split if exceeding)
- [ ] References are one level deep from SKILL.md
- [ ] Files >100 lines have table of contents
- [ ] No duplicate info between SKILL.md and references

**Content Quality**
- [ ] Concise examples over verbose explanations
- [ ] Freedom level matches task fragility (see below)
- [ ] No obvious facts Claude already knows
- [ ] Scripts are tested and functional

**Anti-patterns to Flag**
- README.md, CHANGELOG.md, INSTALLATION_GUIDE.md (delete these)
- "When to Use This Skill" sections in body
- Deeply nested reference chains
- Untested scripts
- Redundant explanations of common concepts

Output format for reviews:
```
## Skill Review: [name]

### ✅ Strengths
- [what's working well]

### ⚠️ Issues
- [problem]: [fix]

### 📋 Recommendations
- [priority improvements]
```

### Append Mode

When adding content to an existing skill:

1. **Determine content type**:
   - Core workflow → SKILL.md body
   - Detailed reference → `references/[topic].md`
   - Reusable code → `scripts/[name].py`
   - Output templates → `assets/[name].[ext]`

2. **Integration checklist**:
   - Add navigation link in SKILL.md if creating new reference
   - Update description if scope expands
   - Remove redundancy with existing content
   - Maintain consistent voice (imperative)

3. **Placement rules**:
   - New sections: logical flow, not just appended
   - Examples: immediately after the concept they illustrate
   - Warnings: inline where the danger occurs

### Rewrite Mode

Transform skills using these patterns:

**Verbosity → Conciseness**
```markdown
# Before
You should always make sure to validate input before processing. 
This is important because invalid input can cause errors.

# After  
Validate input before processing.
```

**Passive → Imperative**
```markdown
# Before
The PDF should be rotated using the rotate_pdf.py script.

# After
Rotate PDFs with `scripts/rotate_pdf.py`.
```

**Explanation → Example**
```markdown
# Before
When creating documents, you need to first import the library,
then create a document object, then add content to it.

# After
from docx import Document
doc = Document()
doc.add_paragraph("Hello")
doc.save("output.docx")
```

**Monolithic → Progressive Disclosure**
```markdown
# Before (500+ lines in SKILL.md)
## Feature A [100 lines of detail]
## Feature B [150 lines of detail]

# After
## Feature A
Basic usage: [10 lines]
Advanced: See references/feature-a.md

## Feature B  
Basic usage: [10 lines]
Advanced: See references/feature-b.md
```

## Freedom Level Guide

Match specificity to task fragility:

| Freedom | When to Use | Format |
|---------|-------------|--------|
| High | Multiple valid approaches | Text guidance |
| Medium | Preferred pattern exists | Pseudocode with params |
| Low | Fragile/error-prone ops | Specific tested scripts |

## Quick Reference: Common Fixes

| Problem | Fix |
|---------|-----|
| Description missing triggers | Add "Use when..." with specific scenarios |
| Body has "When to Use" section | Move to frontmatter description |
| >500 lines | Split into SKILL.md + references/ |
| Untested scripts | Run and verify before including |
| README.md exists | Delete (skill IS the documentation) |
| Verbose explanations | Replace with concise examples |
| Passive voice | Rewrite in imperative form |
| Duplicate info | Single source of truth, reference it |

## Workflow

1. **Load** the skill directory
2. **Review** against checklist (Review Mode)
3. **Plan** changes based on findings
4. **Edit** using Append/Rewrite patterns
5. **Validate** with `scripts/quick_validate.py` if available
6. **Test** any scripts by executing them