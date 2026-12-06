"""
Prompt templates module for AI Study Buddy.
Generates structured JSON prompts tailored to Beginner, Intermediate, and Advanced learning levels.
"""

import json

LEVEL_GUIDELINES = {
    "Beginner": """
- Tone: Friendly, encouraging, clear, and highly intuitive.
- Explanation: Use real-life analogies, simple language, and avoid heavy mathematical jargon. Explain 'why it matters' in everyday terms.
- Key Concepts: Focus on foundational terms and big-picture ideas.
- Quiz: Straightforward conceptual questions with clear distinctions between choices.
""",
    "Intermediate": """
- Tone: Professional, structured, technical yet accessible.
- Explanation: Include core mechanisms, standard terminology, equations/formulas or pseudo-code if applicable, and practical application scenarios.
- Key Concepts: Highlight key processes, formulas, performance trade-offs, or methodologies.
- Quiz: Applied knowledge questions requiring understanding of mechanics and relationships.
""",
    "Advanced": """
- Tone: Rigorous, academic, analytical, and authoritative.
- Explanation: Deep dive into mathematical formulation, theoretical proof bounds, edge-cases, optimization strategies, and state-of-the-art developments.
- Key Concepts: Rigorous definitions, mathematical formulations, edge-case trade-offs.
- Quiz: Challenging analytical scenarios, code diagnostics, or mathematical reasoning.
"""
}

SYSTEM_INSTRUCTIONS = """You are an expert AI Tutor and Curriculum Designer specializing in personalized adaptive learning.
Your task is to take a study topic and difficulty level, and produce high-quality, structured educational content.

You MUST respond strictly with a single valid JSON object with the following schema:
{
  "topic": "Topic Name",
  "difficulty": "Beginner | Intermediate | Advanced",
  "explanation": "Detailed explanation formatted in clean Markdown with clear headings and section formatting.",
  "key_concepts": [
    "Concept 1: Definition or detail",
    "Concept 2: Definition or detail",
    "Concept 3: Definition or detail",
    "Concept 4: Definition or detail"
  ],
  "summary": "Concise 2-3 sentence executive recap of the entire topic.",
  "quiz": [
    {
      "id": 1,
      "question": "Question text here",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "answer_index": 0,
      "explanation": "Clear explanation of why option A is correct and why other options are incorrect."
    }
  ],
  "revision_notes": [
    "📌 Important formula or rule",
    "📌 Key principle to memorize",
    "📌 Common pitfall or mistake to avoid"
  ],
  "flashcards": [
    {
      "front": "Term or Question",
      "back": "Short crisp answer or definition"
    }
  ]
}

DO NOT wrap response in extra commentary. Return ONLY the raw JSON or JSON within ```json codeblocks.
"""


def build_study_prompt(topic: str, difficulty: str = "Beginner", custom_request: str = "") -> str:
    """
    Builds the user prompt for the Generative AI model.
    """
    guidelines = LEVEL_GUIDELINES.get(difficulty, LEVEL_GUIDELINES["Beginner"])
    
    prompt = f"""
Topic: {topic}
Target Difficulty Level: {difficulty}

Level Specific Guidelines:
{guidelines}

Special Requests / Instructions from Student:
{custom_request if custom_request.strip() else "None provided. Generate a standard comprehensive learning module."}

Please generate the complete study kit according to the JSON format specified in system instructions.
"""
    return prompt
