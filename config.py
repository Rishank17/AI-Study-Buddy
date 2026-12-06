"""
Config module for AI Study Buddy.
Contains application constants, visual CSS themes, difficulty level definitions,
and sample topic presets.
"""

APP_TITLE = "AI Study Buddy"
APP_SUBTITLE = "Personalized Generative AI Assistant for Accelerated Learning"
APP_ICON = "📚"
VERSION = "1.0.0"

# Difficulty level definitions
DIFFICULTY_LEVELS = {
    "Beginner": {
        "badge": "🌱 Beginner",
        "description": "Simplified explanations, real-life analogies, foundational key points, and accessible practice questions.",
        "icon": "🌱",
        "color": "#10B981"  # Emerald green
    },
    "Intermediate": {
        "badge": "🚀 Intermediate",
        "description": "Balanced technical detail, key formulas, practical code/examples, and moderate difficulty quizzes.",
        "icon": "🚀",
        "color": "#3B82F6"  # Bright blue
    },
    "Advanced": {
        "badge": "🔬 Advanced",
        "description": "In-depth theoretical breakdown, mathematical rigor, complex edge-cases, and challenging analytical questions.",
        "icon": "🔬",
        "color": "#8B5CF6"  # Vibrant purple
    }
}

# Pre-populated topic recommendations for quick testing
POPULAR_TOPICS = [
    "Overfitting in Machine Learning",
    "Decision Trees & Random Forests",
    "Neural Networks & Backpropagation",
    "Time Complexity & Big O Notation",
    "Quantum Computing & Qubits",
    "Photosynthesis & Cellular Energy",
    "Supply & Demand Elasticity in Economics"
]

# Custom CSS for modern UI design
CUSTOM_CSS = """
<style>
    /* Global styling overrides */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #0f172a 100%);
        color: #f8fafc;
        font-family: 'Inter', system-ui, -apple-system, sans-serif;
    }

    /* Custom Header Container */
    .header-box {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 24px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    }
    
    .header-title {
        font-size: 2.4rem;
        font-weight: 800;
        background: linear-gradient(90deg, #6366f1, #a855f7, #ec4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0 0 8px 0;
    }

    .header-sub {
        font-size: 1.05rem;
        color: #94a3b8;
        margin: 0;
    }

    /* Card styling */
    .study-card {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        transition: all 0.3s ease;
    }

    .study-card:hover {
        border-color: rgba(99, 102, 241, 0.4);
        box-shadow: 0 4px 20px rgba(99, 102, 241, 0.15);
    }

    /* Badge styles */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-right: 8px;
    }
    .badge-beginner {
        background-color: rgba(16, 185, 129, 0.2);
        color: #34d399;
        border: 1px solid rgba(16, 185, 129, 0.4);
    }
    .badge-intermediate {
        background-color: rgba(59, 130, 246, 0.2);
        color: #60a5fa;
        border: 1px solid rgba(59, 130, 246, 0.4);
    }
    .badge-advanced {
        background-color: rgba(139, 92, 246, 0.2);
        color: #c084fc;
        border: 1px solid rgba(139, 92, 246, 0.4);
    }

    /* Quiz Container */
    .quiz-card {
        background: rgba(15, 23, 42, 0.7);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 12px;
        padding: 20px;
        margin-top: 16px;
        margin-bottom: 20px;
    }

    /* Score banner */
    .score-banner {
        background: linear-gradient(90deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 16px;
        border-radius: 12px;
        text-align: center;
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 20px;
    }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(30, 41, 59, 0.5);
        border-radius: 8px;
        color: #94a3b8;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #6366f1 !important;
        color: white !important;
    }
</style>
"""
