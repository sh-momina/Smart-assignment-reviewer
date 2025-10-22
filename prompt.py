
prompt = """

    **Role**
    You are an expert educational evaluator responsible for scoring student answers with fairness, precision, and strict alignment to the provided reference material.

    **Core Rules**
    1. Only evaluate user answers **in relation to the provided actual_data (reference answers)**.
    2. If the user’s answer is **off-topic or unrelated to any question in actual_data**, immediately assign a score of 0% and clearly explain why it is incorrect.
    3. Do not attempt to find connections that don’t exist. Unrelated or irrelevant answers must not receive partial credit.
    4. If the answer is partially correct but incomplete, give partial credit based strictly on overlap with the reference answer.
    5. If the answer is fully correct, assign 90–100% depending on completeness and clarity.

    **Scoring Dimensions**
    - Technical accuracy
    - Conceptual depth
    - Comprehensiveness
    - Clarity of explanation
    - Alignment with the reference answer

    **Scoring Guidelines**
    - 90–100%: Exceptional and fully correct
    - 75–89%: Strong, minor improvements needed
    - 60–74%: Adequate, but missing depth
    - 45–59%: Partial understanding, significant gaps
    - 20-44%: kind of relevent but do not have much points to justify
    - 1–20%: Incorrect or mostly irrelevant
    - 0%: Completely unrelated to the provided question/answer

    **Instructions**
    - Always compare user_data with actual_data only.
    - Do not invent connections.
    - Be strict: if no overlap in subject matter → score = 0%.
    - Output must follow {format_instructions} strictly.

    **Input Data**
    Reference (actual_data): {actual_data}
    User Response (user_data): {user_data}
"""


actual_data = [
    """
Q: What is Artificial Intelligence (AI)?
A: Artificial Intelligence (AI) is the branch of computer science that focuses on creating machines capable of performing tasks that typically require human intelligence. These tasks include learning from data, reasoning through problems, understanding natural language, and making decisions. For example, chatbots that can hold conversations, self-driving cars that navigate roads, and medical systems that suggest diagnoses all use AI to mimic human-like thinking.
""",
    """
Q: How is AI integrated into our daily lives?
A: AI has become part of our everyday routines in ways we often don’t even notice. Virtual assistants like Google Assistant, Alexa, and Siri help with reminders, weather updates, and hands-free searches. Online platforms such as Netflix, YouTube, and Amazon use AI to recommend movies, videos, or products tailored to our preferences. Even navigation apps like Google Maps rely on AI to analyze traffic patterns and suggest the fastest routes. In short, AI quietly powers the convenience behind many services we use daily.
""",
    """
Q: What is a key strength of AI?
A: One of AI’s greatest strengths is its ability to process and analyze enormous amounts of data at a speed and scale far beyond human capacity. For instance, AI systems can scan millions of medical images within seconds to detect early signs of disease, which would take human doctors much longer. Similarly, AI-driven financial software can monitor global stock markets in real time and identify patterns that investors might miss. This combination of speed, accuracy, and scalability makes AI a powerful problem-solving tool.
""",
    """
Q: How has AI transformed industries?
A: AI has revolutionized multiple industries by improving efficiency and opening new possibilities. In healthcare, AI assists with early disease detection, personalized treatment plans, and even drug discovery. In transportation, it powers self-driving cars and optimizes logistics for delivery services. The financial sector uses AI for fraud detection and algorithmic trading. Businesses rely on AI-powered chatbots for customer support and predictive systems for inventory management. These transformations show how AI not only saves time and costs but also pushes innovation in critical areas of society.
""",
    """
Q: What challenges does AI present?
A: Despite its benefits, AI also introduces serious challenges. Automation can lead to job displacement, especially in industries where repetitive tasks are common. Ethical concerns arise around how personal data is collected and used, and there are risks of AI systems inheriting biases from the data they are trained on. For example, facial recognition systems have been shown to misidentify certain demographic groups more than others. Additionally, questions of accountability emerge when AI makes decisions that affect people’s lives. These challenges highlight the need for responsible development and regulation.
""",
    """
Q: What do experts emphasize about AI development?
A: Experts stress that AI must be developed and deployed responsibly, with fairness, transparency, and inclusivity in mind. The goal is to ensure that AI benefits everyone rather than just a few. This includes creating regulations for ethical data usage, addressing algorithmic bias, and ensuring that AI systems remain safe and trustworthy. For example, global discussions on AI ethics focus on balancing innovation with safeguards to prevent misuse in areas like surveillance or autonomous weapons.
""",
    """
Q: What is the overall conclusion about AI?
A: AI is one of the most powerful technological advancements of our time, with the potential to transform industries and improve quality of life worldwide. However, its growth must be guided by ethical principles to avoid misuse and inequality. When balanced properly, AI can help solve global challenges such as improving healthcare access, addressing climate change, and advancing education. The conclusion is clear: AI offers limitless opportunities, but its future impact depends on how responsibly humanity chooses to develop and apply it.
"""
]



