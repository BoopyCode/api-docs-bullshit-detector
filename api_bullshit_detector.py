#!/usr/bin/env python3
"""
API Docs Bullshit Detector - Because "self-explanatory" docs should explain something.
"""

import re
import sys
from typing import List, Dict

# The sacred texts of API documentation bullshit
BULLSHIT_PATTERNS = [
    (r"\bsimple\b|\beasy\b|\bstraightforward\b", "OVERPROMISING", "If it were simple, you wouldn't need this tool"),
    (r"\bjust\s+\w+\b", "MINIMIZING", "'Just' add 47 headers and pray"),
    (r"\bTODO\b|\bTBD\b|\bcoming soon\b", "UNFINISHED", "The most honest part of the docs"),
    (r"\bobvious\b|\bself-explanatory\b", "CONDESCENDING", "Obvious to whom? The API author's cat?"),
    (r"\bcontact support\b|\breach out\b", "DEFLECTING", "Translation: 'We don't know either'"),
    (r"\bexample.*not.*provided\b|\bexample.*missing\b", "USELESS", "Examples: the only part anyone reads"),
    (r"\bauthentication.*not.*documented\b", "SECRET_CLUB", "Auth? It's a surprise feature!"),
    (r"\bresponse.*format.*varies\b", "SCHRODINGER'S_RESPONSE", "Could be JSON, XML, or interpretive dance"),
]


def detect_bullshit(text: str) -> List[Dict]:
    """Find the bullshit so you don't have to."""
    findings = []
    
    for pattern, bullshit_type, snark in BULLSHIT_PATTERNS:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            findings.append({
                "type": bullshit_type,
                "count": len(matches),
                "snark": snark,
                "examples": matches[:3]  # First 3 examples only
            })
    
    return findings


def analyze_file(filename: str) -> None:
    """Read docs and expose the truth."""
    try:
        with open(filename, 'r') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: Can't find '{filename}'. Much like the API endpoints it documents.")
        return
    
    findings = detect_bullshit(content)
    
    if not findings:
        print("No bullshit detected! Either these are amazing docs or you're reading fiction.")
        return
    
    print(f"\n🔍 Found {len(findings)} types of documentation bullshit in '{filename}':\n")
    
    total_score = 0
    for finding in findings:
        score = finding["count"] * 10
        total_score += score
        print(f"{finding['type']}: {finding['count']} instances (Score: +{score})")
        print(f"   💬 {finding['snark']}")
        if finding["examples"]:
            print(f"   📝 Examples: {', '.join(finding['examples'])}")
        print()
    
    print(f"\n📊 TOTAL BULLSHIT SCORE: {total_score}")
    if total_score > 100:
        print("🚨 CRITICAL: These docs will waste at least 3 hours of your life")
    elif total_score > 50:
        print("⚠️  WARNING: Stock up on coffee before reading further")
    else:
        print("✅ MILD: You might only cry a little")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python api_bullshit_detector.py <docs_file>")
        print("Example: python api_bullshit_detector.py README.md")
        sys.exit(1)
    
    analyze_file(sys.argv[1])
