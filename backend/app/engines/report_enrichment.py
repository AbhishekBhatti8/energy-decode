"""Optional reflection, practical-remedy and crystal guidance for the paid report.

These are Energyy Decode editorial recommendations, not calculations from the
user-provided numerology course PDFs and not evidence-based treatments.
"""
from __future__ import annotations

from typing import Any


CRYSTAL_GUIDANCE = {
    "general": [
        {"crystal": "Clear quartz", "traditional_association": "clarity and intention-setting",
         "simple_use": "Keep it on a desk as a visual reminder of one priority."},
        {"crystal": "Amethyst", "traditional_association": "reflection and quiet",
         "simple_use": "Use as a meditation-space object or a cue for a short pause."},
    ],
    "career": [
        {"crystal": "Tiger's eye", "traditional_association": "confidence and grounded action",
         "simple_use": "Keep it near your work area as a reminder to take one concrete next step."},
        {"crystal": "Citrine", "traditional_association": "optimism and abundance symbolism",
         "simple_use": "Use as a visual cue to review goals and track progress."},
    ],
    "business": [
        {"crystal": "Citrine", "traditional_association": "abundance and optimism symbolism",
         "simple_use": "Place near your planning space as a reminder to review cash flow and priorities."},
        {"crystal": "Tiger's eye", "traditional_association": "confidence and decisiveness",
         "simple_use": "Use as a cue to make decisions from documented information, not impulse."},
    ],
    "money": [
        {"crystal": "Citrine", "traditional_association": "abundance symbolism",
         "simple_use": "Keep near your budget notebook as a reminder to review spending and savings."},
        {"crystal": "Green aventurine", "traditional_association": "opportunity and growth symbolism",
         "simple_use": "Use as a cue to identify one practical opportunity each week."},
    ],
    "relationship": [
        {"crystal": "Rose quartz", "traditional_association": "compassion and kindness",
         "simple_use": "Use as a reminder to practise active listening and express appreciation."},
        {"crystal": "Sodalite", "traditional_association": "clear communication",
         "simple_use": "Use as a cue to pause, clarify and communicate respectfully."},
    ],
    "wellbeing": [
        {"crystal": "Amethyst", "traditional_association": "calm and reflection",
         "simple_use": "Use as a visual cue for a quiet, screen-free wind-down routine."},
        {"crystal": "Black tourmaline", "traditional_association": "grounding and boundaries",
         "simple_use": "Use as a reminder to maintain healthy boundaries and organise your space."},
    ],
}


def build_report_enrichment(full_name: str, goal: str, birth_number: int,
                            destiny_number: int, missing_digits: list[int]) -> dict[str, Any]:
    """Build clearly labelled reflection prompts and low-cost optional practices."""
    focus = (goal or "general").strip().lower()
    if focus not in CRYSTAL_GUIDANCE:
        focus = "general"

    practices = [
        {"practice": "Daily intention", "frequency": "5 minutes each morning",
         "action": "Write one priority for the day and the smallest action that moves it forward."},
        {"practice": "Weekly review", "frequency": "Once a week",
         "action": "Review what worked, what needs attention and one practical adjustment."},
        {"practice": "Gratitude and seva", "frequency": "Choose a sustainable weekly practice",
         "action": "Practise gratitude and, if meaningful to you, offer time or help without expecting a return."},
        {"practice": "Prayer or mantra", "frequency": "Optional; according to personal tradition",
         "action": "Choose a familiar prayer or mantra you already trust; consistency matters more than buying objects."},
        {"practice": "Space reset", "frequency": "10 minutes weekly",
         "action": "Clear one work or rest area and keep only items that support its purpose."},
    ]
    action_plan = [
        {"horizon": "Next 7 days", "actions": [
            "Choose one priority area and write a realistic outcome.",
            "Start a five-minute daily intention and reflection practice.",
            "Avoid purchasing gemstones or costly rituals under pressure."
        ]},
        {"horizon": "Next 30 days", "actions": [
            "Track one practical habit related to your chosen focus.",
            "Review progress weekly and adjust one behaviour.",
            "Use any chosen crystal only as a symbolic reminder, if it feels meaningful."
        ]},
        {"horizon": "Next 90 days", "actions": [
            "Review measurable progress against the goal you selected.",
            "Keep the practices that are useful and discontinue those that are not.",
            "Set the next quarter's priorities using real-world information."
        ]},
    ]
    return {
        "executive_summary": {
            "profile": f"{full_name}: Birth Number {birth_number}, Destiny Number {destiny_number}.",
            "missing_digits": missing_digits,
            "focus_area": focus,
            "interpretation_note": "A concise orientation, not a fixed personality label or prediction."
        },
        "life_area_reflections": [
            {"area": "Career and work", "prompt": "Which skills, responsibilities and work conditions help you perform at your best? What is one skill to strengthen?"},
            {"area": "Business and money", "prompt": "Are your goals, cash flow, savings and risks clearly documented? What decision needs better information?"},
            {"area": "Relationships", "prompt": "Where would clearer communication, listening or boundaries improve your relationships?"},
            {"area": "Personal growth", "prompt": "Which habit supports your energy and attention, and which habit would you like to change?"},
            {"area": "Wellbeing", "prompt": "What sustainable routines support rest and balance? For health concerns, use qualified healthcare support."}
        ],
        "remedy_plan": {
            "status": "general_traditional_practices",
            "note": "These optional, low-cost practices are general Energyy Decode guidance. They are not remedies extracted from the uploaded numerology course PDFs and are not guaranteed to change outcomes.",
            "practices": practices,
            "crystal_guidance": CRYSTAL_GUIDANCE[focus],
            "crystal_safety": [
                "Crystals are optional symbolic or decorative objects; there is no good clinical evidence that they treat disease or reliably change life outcomes.",
                "Do not ingest crystals, make crystal-infused drinking water, grind stones or use unknown mineral powders.",
                "Keep small stones away from young children and pets; check mineral-specific cleaning and sunlight sensitivity before care."
            ]
        },
        "90_day_action_plan": action_plan,
        "reflection_questions": [
            "Which insight in this report feels most useful to act on?",
            "What evidence from everyday life supports or challenges that interpretation?",
            "What is one small action you can complete this week?"
        ]
    }
