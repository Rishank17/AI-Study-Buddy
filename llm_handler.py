"""
LLM Handler module for AI Study Buddy.
Provides unified integration with Google Gemini API, OpenAI API,
and a rich built-in Offline Demo Provider.
"""

import os
import json
import re
from typing import Dict, Any, Tuple
from prompt_templates import SYSTEM_INSTRUCTIONS, build_study_prompt


def parse_json_response(raw_text: str) -> Dict[str, Any]:
    """
    Cleans and extracts JSON content from model output string.
    """
    cleaned = raw_text.strip()
    # Strip markdown codeblock backticks if present
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
        cleaned = re.sub(r"\s*```$", "", cleaned)
        
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        # Fallback regex search for json block
        match = re.search(r"\{.*\}", cleaned, re.DOTALL)
        if match:
            return json.loads(match.group(0))
        raise ValueError("Failed to parse structured JSON response from LLM output.")


class MockDemoProvider:
    """
    High-quality offline demo generator for instant testing without API keys.
    """
    @staticmethod
    def generate(topic: str, difficulty: str = "Beginner", custom_request: str = "") -> Dict[str, Any]:
        topic_lower = topic.lower()
        
        # Customized demo content for Overfitting
        if "overfit" in topic_lower:
            if difficulty == "Beginner":
                return {
                    "topic": topic,
                    "difficulty": difficulty,
                    "explanation": """### What is Overfitting? 🎯
Imagine studying for a history test by memorizing the exact page numbers, font styles, and commas in your textbook instead of learning the actual historical events. 

When you get to the test with new questions, you fail—because you memorized the *noise* and specific layout of your study guide rather than understanding the general concepts!

In **Machine Learning**, **Overfitting** happens when an AI model learns the training data *too well*. It memorizes specific data points, quirks, and random noise in the training dataset. Consequently, it achieves 100% accuracy on training data but fails miserably on new, unseen test data.

#### Real-World Analogy 🚗
Think of a tailor making a custom suit. If they measure every tiny wrinkle in your shirt while taking measurements, the suit will fit *only* that exact crumpled shirt on that exact day. If you wear a different shirt, the suit won't fit!""",
                    "key_concepts": [
                        "🎯 **High Training Accuracy vs. Low Test Accuracy**: The textbook signature of an overfitted model.",
                        "📈 **Model Complexity**: Overfitted models are often overly complex with too many parameters.",
                        "🔊 **Memorizing Noise**: Learning random fluctuations in training data rather than underlying patterns.",
                        "🛑 **Generalization Gap**: The difference between performance on training vs validation/test datasets."
                    ],
                    "summary": "Overfitting occurs when a machine learning model memorizes training data including its noise, resulting in excellent training scores but poor performance on new data.",
                    "quiz": [
                        {
                            "id": 1,
                            "question": "What is the primary indicator that a machine learning model is overfitted?",
                            "options": [
                                "Low training accuracy and low test accuracy",
                                "High training accuracy but significantly lower test accuracy",
                                "High training accuracy and equally high test accuracy",
                                "The model trains very slowly"
                            ],
                            "answer_index": 1,
                            "explanation": "Overfitting causes the model to perform exceptionally well on training data (high training accuracy) but poorly on unseen test data."
                        },
                        {
                            "id": 2,
                            "question": "Which real-life analogy best describes overfitting?",
                            "options": [
                                "Reading a summary of a book",
                                "Memorizing exact exam questions instead of understanding concepts",
                                "Practicing multiple different sports to stay fit",
                                "Translating a paragraph word by word using a dictionary"
                            ],
                            "answer_index": 1,
                            "explanation": "Memorizing exact questions means you can only answer those specific questions, failing when new questions appear."
                        },
                        {
                            "id": 3,
                            "question": "How can you prevent a model from overfitting?",
                            "options": [
                                "Add more noise to the test data",
                                "Use cross-validation, regularization, and simpler models",
                                "Train the model for 1000 more epochs",
                                "Remove all test data"
                            ],
                            "answer_index": 1,
                            "explanation": "Regularization techniques, simpler model architectures, and cross-validation help models generalize better."
                        }
                    ],
                    "revision_notes": [
                        "📌 Rule of Thumb: If Train Acc >> Test Acc ➔ Model is Overfitted!",
                        "📌 Remedies: Get more data, simplify model, use Regularization (L1/L2), Early Stopping.",
                        "📌 Cross-Validation: Always split data into Train, Validation, and Test sets."
                    ],
                    "flashcards": [
                        {"front": "Overfitting Definition", "back": "When a model memorizes training data noise, failing on new test data."},
                        {"front": "Generalization Gap", "back": "The discrepancy between training performance and test performance."},
                        {"front": "Regularization", "back": "Technique used to penalize model complexity and reduce overfitting."}
                    ]
                }
            elif difficulty == "Intermediate":
                return {
                    "topic": topic,
                    "difficulty": difficulty,
                    "explanation": f"""### Technical Analysis of Overfitting 📊

Overfitting represents high **variance** in the Bias-Variance tradeoff. The model's decision boundary is overly complex and fits random variance in the training distribution $P_{{train}}(X, Y)$.

#### Mathematical Representation
Consider fitting a polynomial function $f(x) = \\sum_{{i=0}}^{{d}} w_i x^i$:
- When $d=1$ (Linear): Underfitting (High Bias)
- When $d=2$ (Quadratic): Optimal Fit
- When $d=15$ (High Degree): Overfitting (High Variance) - passes through every single data point $y_i$.

#### Common Causes & Mitigation Strategies:
1. **Regularization ($L_1$ / $L_2$ Penalty):**
   - $L_2$ (Ridge): $\\mathcal{{L}}_{{total}} = \\mathcal{{L}}_{{MSE}} + \\lambda \\sum w_i^2$
   - $L_1$ (Lasso): $\\mathcal{{L}}_{{total}} = \\mathcal{{L}}_{{MSE}} + \\lambda \\sum |w_i|$
2. **Dropout (Neural Networks):** Randomly deactivates neurons during training to prevent co-adaptation.
3. **Early Stopping:** Halts training when validation loss starts increasing.""",
                    "key_concepts": [
                        "⚖️ **Bias-Variance Tradeoff**: Overfitting corresponds to low bias and high variance.",
                        "📉 **L1 & L2 Regularization**: Penalizes large weight values to maintain smoother decision boundaries.",
                        "✂️ **Dropout & Early Stopping**: Practical neural network techniques to enforce generalization.",
                        "🔄 **K-Fold Cross-Validation**: Validates model across $K$ distinct data splits."
                    ],
                    "summary": "Intermediate analysis shows overfitting as high variance in the Bias-Variance tradeoff. Mitigation requires L1/L2 regularization, dropout, data augmentation, and early stopping.",
                    "quiz": [
                        {
                            "id": 1,
                            "question": "In terms of the Bias-Variance tradeoff, overfitting corresponds to:",
                            "options": ["High Bias, Low Variance", "Low Bias, High Variance", "High Bias, High Variance", "Low Bias, Low Variance"],
                            "answer_index": 1,
                            "explanation": "Overfitted models have high variance because small changes in training data lead to large fluctuations in predictions."
                        },
                        {
                            "id": 2,
                            "question": "How does L2 Regularization (Ridge) combat overfitting?",
                            "options": [
                                "By setting random parameters to zero completely",
                                "By adding a penalty proportional to the square of weight coefficients",
                                "By increasing the degree of the polynomial",
                                "By doubling the learning rate"
                            ],
                            "answer_index": 1,
                            "explanation": "L2 regularization adds a squared magnitude penalty to the loss function, shrinking weights toward zero."
                        }
                    ],
                    "revision_notes": [
                        "📌 Loss = Data Loss + Regularization Loss ($\\lambda ||W||^2$)",
                        "📌 High Variance ➔ Add regularization, collect more data, simplify hypothesis space.",
                        "📌 Early Stopping: Monitor Validation Loss curve at each epoch."
                    ],
                    "flashcards": [
                        {"front": "Bias-Variance Tradeoff", "back": "Total Error = Bias² + Variance + Irreducible Error"},
                        {"front": "L1 (Lasso) vs L2 (Ridge)", "back": "L1 creates sparse weights (feature selection); L2 shrinks weights smoothly."}
                    ]
                }
            else: # Advanced
                return {
                    "topic": topic,
                    "difficulty": difficulty,
                    "explanation": f"""### Advanced Theoretical Insights: Overfitting & Generalization 🔬

In statistical learning theory, overfitting is formally characterized by the divergence between Empirical Risk $\\hat{{\\mathcal{{R}}}}_S(h)$ and True Risk $\\mathcal{{R}}_D(h)$ over hypothesis space $\\mathcal{{H}}$:

$$\\mathcal{{R}}_D(h) = \\mathbb{{E}}_{{(x,y)\\sim D}} [\\ell(h(x), y)]$$

#### Rademacher Complexity & VC-Dimension
The Vapnik-Chervonenkis (VC) dimension measure the capacity of $\\mathcal{{H}}$. By Uniform Convergence bounds:

$$P\\left( \\sup_{{h \\in \\mathcal{{H}}}} |\\mathcal{{R}}_D(h) - \\hat{{\\mathcal{{R}}}}_S(h)| \\le O\\left(\\sqrt{{\\frac{{\\text{{VC}}(\\mathcal{{H}}) \\ln(n) + \\ln(1/\\delta)}}{{n}}}}\\right) \\right) \\ge 1 - \\delta$$

When model parameter count $d \\gg n$ (samples), classical bounds suggest severe overfitting. However, modern deep learning exhibits **Double Descent** where overparameterized regimes implicit regularization via SGD converges to minimum-norm interpolating solutions.""",
                    "key_concepts": [
                        "📐 **Rademacher Complexity & VC-Dimension**: Bounds on generalization error given hypothesis capacity.",
                        "📉 **Double Descent Phenomenon**: Interpolation threshold beyond which overparameterization improves test performance.",
                        "⚡ **Implicit Regularization of SGD**: Gradient descent naturally selects low-norm solutions in overparameterized models.",
                        "🛡️ **PAC-Bayesian Generalization Bounds**: Probabilistic bounds based on prior and posterior distribution over weights."
                    ],
                    "summary": "Advanced theoretical analysis frames overfitting through Statistical Learning Theory (VC-Dimension, PAC-Bayes bounds) and explores modern double-descent & implicit SGD regularization phenomena.",
                    "quiz": [
                        {
                            "id": 1,
                            "question": "What modern empirical phenomenon challenges classical VC-dimension generalization bounds?",
                            "options": [
                                "The Central Limit Theorem",
                                "Double Descent in overparameterized neural networks",
                                "Gradient Vanishing in deep networks",
                                "Curse of Dimensionality in KNN"
                            ],
                            "answer_index": 1,
                            "explanation": "Double descent demonstrates that increasing parameter count far past the interpolation threshold can decrease test error."
                        }
                    ],
                    "revision_notes": [
                        "📌 Generalization Bound: True Risk ≤ Empirical Risk + Rademacher Complexity term.",
                        "📌 Double Descent Regimes: Underparameterized ➔ Interpolation Peak ➔ Overparameterized Descent."
                    ],
                    "flashcards": [
                        {"front": "VC-Dimension", "back": "Measure of the cardinality of the largest set of points a hypothesis class can shatter."},
                        {"front": "Double Descent", "back": "Performance improves, degrades near interpolation boundary, then improves again in hyper-parameterized regime."}
                    ]
                }
        
        # Generic dynamic generator for any other topic in demo mode
        return {
            "topic": topic,
            "difficulty": difficulty,
            "explanation": f"""### Overview of {topic} ({difficulty} Level) 💡

Welcome to your study guide on **{topic}**! This module is tailored specifically for a **{difficulty}** learning level.

#### Key Breakdown
{topic} is an essential subject in modern education and application. 
- **Context**: Understanding {topic} allows students to grasp underlying core mechanics and build practical problem-solving skills.
- **Core Principle**: At the {difficulty.lower()} level, we focus on establishing clear foundational mental models, structural rules, and step-by-step applications.

#### Working Example
Consider applying {topic} to a real-world scenario. By breaking down the process into modular steps, we can isolate cause-and-effect relationships and observe outcomes under different conditions.""",
            "key_concepts": [
                f"🔑 **Foundational Rule of {topic}**: Core theoretical foundation.",
                "📊 **Structural Component**: Primary mechanics and data/process flow.",
                "⚡ **Practical Application**: Real-world utility and execution context.",
                "🎯 **Evaluation & Optimization**: Assessing performance and efficiency."
            ],
            "summary": f"This study guide covers {topic} at a {difficulty} level, establishing key definitions, core concepts, and interactive assessment questions.",
            "quiz": [
                {
                    "id": 1,
                    "question": f"What is the central focus when studying {topic} at a {difficulty} level?",
                    "options": [
                        f"Understanding core concepts and principles of {topic}",
                        "Ignoring all foundational definitions",
                        "Memorizing unrelated random facts",
                        "Applying completely inverse mathematical logic"
                    ],
                    "answer_index": 0,
                    "explanation": f"Studying {topic} focuses on mastering its core principles and applying them systematically."
                },
                {
                    "id": 2,
                    "question": f"Which of the following best describes the practical application of {topic}?",
                    "options": [
                        "Solving real-world problems using structured techniques",
                        "Executing random unverified steps",
                        "Disregarding inputs and expected outputs",
                        "Limiting analysis strictly to synthetic tests"
                    ],
                    "answer_index": 0,
                    "explanation": "Practical applications utilize structured techniques to achieve predictable, optimized results."
                }
            ],
            "revision_notes": [
                f"📌 Key Takeaway 1: Master the foundational definitions of {topic}.",
                "📌 Key Takeaway 2: Review core formulas and operational workflows.",
                "📌 Key Takeaway 3: Practice self-assessment using the quiz tab."
            ],
            "flashcards": [
                {"front": f"What is {topic}?", "back": f"A key subject analyzed at the {difficulty} level to build practical and theoretical mastery."},
                {"front": "Study Strategy", "back": "Read explanation ➔ Review key concepts ➔ Complete quiz ➔ Review flashcards."}
            ]
        }


class GoogleGeminiProvider:
    """
    Google Gemini LLM provider.
    """
    def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash"):
        self.api_key = api_key
        self.model_name = model_name

    def generate(self, topic: str, difficulty: str = "Beginner", custom_request: str = "") -> Dict[str, Any]:
        prompt = build_study_prompt(topic, difficulty, custom_request)
        
        # Try google-genai package first
        try:
            from google import genai
            from google.genai import types
            
            client = genai.Client(api_key=self.api_key)
            response = client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTIONS,
                    temperature=0.4,
                    response_mime_type="application/json"
                )
            )
            return parse_json_response(response.text)
        except ImportError:
            # Fallback to google-generativeai legacy package
            import google.generativeai as genai_legacy
            genai_legacy.configure(api_key=self.api_key)
            model = genai_legacy.GenerativeModel(
                model_name=self.model_name,
                system_instruction=SYSTEM_INSTRUCTIONS
            )
            response = model.generate_content(prompt)
            return parse_json_response(response.text)


class OpenAIProvider:
    """
    OpenAI GPT provider.
    """
    def __init__(self, api_key: str, model_name: str = "gpt-4o-mini"):
        self.api_key = api_key
        self.model_name = model_name

    def generate(self, topic: str, difficulty: str = "Beginner", custom_request: str = "") -> Dict[str, Any]:
        from openai import OpenAI
        client = OpenAI(api_key=self.api_key)
        
        user_prompt = build_study_prompt(topic, difficulty, custom_request)
        
        response = client.chat.completions.create(
            model=self.model_name,
            messages=[
                {"role": "system", "content": SYSTEM_INSTRUCTIONS},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.4
        )
        content = response.choices[0].message.content
        return parse_json_response(content)


def generate_study_kit(
    provider_type: str,
    topic: str,
    difficulty: str,
    custom_request: str = "",
    api_key: str = "",
    model_name: str = ""
) -> Tuple[Dict[str, Any], str]:
    """
    Unified entry point for content generation.
    Returns tuple of (study_kit_dict, status_message).
    """
    provider_clean = provider_type.lower().strip()
    
    # 1. Offline Demo Provider
    if provider_clean == "demo" or not api_key:
        result = MockDemoProvider.generate(topic, difficulty, custom_request)
        return result, "Generated using Built-in Offline Demo Mode 🚀"
        
    # 2. Google Gemini Provider
    if "gemini" in provider_clean:
        try:
            m_name = model_name if model_name else "gemini-2.5-flash"
            provider = GoogleGeminiProvider(api_key=api_key, model_name=m_name)
            result = provider.generate(topic, difficulty, custom_request)
            return result, f"Successfully generated using Google Gemini ({m_name}) ✨"
        except Exception as e:
            # On error, gracefully fallback to Demo Provider with clear warning message
            result = MockDemoProvider.generate(topic, difficulty, custom_request)
            return result, f"⚠️ Gemini API Error ({str(e)}). Used Offline Demo Mode instead."

    # 3. OpenAI Provider
    if "openai" in provider_clean:
        try:
            m_name = model_name if model_name else "gpt-4o-mini"
            provider = OpenAIProvider(api_key=api_key, model_name=m_name)
            result = provider.generate(topic, difficulty, custom_request)
            return result, f"Successfully generated using OpenAI ({m_name}) ✨"
        except Exception as e:
            result = MockDemoProvider.generate(topic, difficulty, custom_request)
            return result, f"⚠️ OpenAI API Error ({str(e)}). Used Offline Demo Mode instead."

    # Default fallback
    result = MockDemoProvider.generate(topic, difficulty, custom_request)
    return result, "Generated using Offline Demo Mode 🚀"
