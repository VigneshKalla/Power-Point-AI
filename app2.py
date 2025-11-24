from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_PARAGRAPH_ALIGNMENT
from pptx.dml.color import RGBColor

prs = Presentation()

# Common Styles Configuration
# Background color: Light Gray (RGB(245, 245, 245))
BG_COLOR = RGBColor(245, 245, 245)

# Title color: Blue (RGB(0, 51, 153))
TITLE_COLOR = RGBColor(0, 51, 153)
TITLE_FONT_SIZE = Pt(32)

# Body text color: Black
BODY_COLOR = RGBColor(0, 0, 0)
BODY_FONT_FAMILY = "Times New Roman"

# Body font sizes
LEVEL0_FONT_SIZE = Pt(22)
LEVEL1_FONT_SIZE = Pt(18)
LEVEL2_FONT_SIZE = Pt(16)

# Slide layouts (indices may vary slightly, but these are common defaults)
BLANK_SLIDE_LAYOUT = 6  # Typically a blank layout
TITLE_CONTENT_LAYOUT = 1  # Typically "Title and Content" layout

# Helper function to apply a consistent background color to slides
def apply_slide_background(slide):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BG_COLOR

# Helper function to format slide titles
def set_title_format(title_placeholder):
    title_frame = title_placeholder.text_frame
    p = title_frame.paragraphs[0]
    p.alignment = PP_PARAGRAPH_ALIGNMENT.CENTER
    p.font.color.rgb = TITLE_COLOR
    p.font.size = TITLE_FONT_SIZE
    p.font.name = BODY_FONT_FAMILY

# Helper function to add and format bullet points
def add_bullet_point(text_frame, text, level):
    p = text_frame.add_paragraph()
    p.text = text
    p.level = level
    p.alignment = PP_PARAGRAPH_ALIGNMENT.JUSTIFY
    p.font.name = BODY_FONT_FAMILY
    p.font.color.rgb = BODY_COLOR

    if level == 0:
        p.font.size = LEVEL0_FONT_SIZE
        p.font.bold = True
    elif level == 1:
        p.font.size = LEVEL1_FONT_SIZE
        p.font.bold = False
    elif level == 2:
        p.font.size = LEVEL2_FONT_SIZE
        p.font.bold = False

# Helper function for special centered text slides (Topic, Any Questions, Thank You)
def create_special_centered_slide(prs_obj, message):
    slide_layout = prs_obj.slide_layouts[BLANK_SLIDE_LAYOUT]
    slide = prs_obj.slides.add_slide(slide_layout)
    apply_slide_background(slide)

    left = Inches(0.5)
    top = Inches(2.5)
    width = prs_obj.slide_width - Inches(1)
    height = Inches(2)

    textbox = slide.shapes.add_textbox(left, top, width, height)
    tf = textbox.text_frame
    p = tf.paragraphs[0]
    p.text = message
    p.alignment = PP_PARAGRAPH_ALIGNMENT.CENTER
    p.font.color.rgb = RGBColor(40, 40, 40)
    p.font.size = Pt(40)
    p.font.name = BODY_FONT_FAMILY

# --- Topic Slide ---
create_special_centered_slide(prs, "Agentic AI & Generative AI: A Comprehensive Overview")

# --- Slide 1: Introduction to Agentic AI ---
slide_layout = prs.slide_layouts[TITLE_CONTENT_LAYOUT]
slide = prs.slides.add_slide(slide_layout)
apply_slide_background(slide)

title = slide.shapes.title
title.text = "Understanding Agentic AI 🤖"
set_title_format(title)

text_frame = slide.placeholders[1].text_frame
add_bullet_point(text_frame, "Definition: Agentic AI refers to systems designed to act autonomously towards a specified goal, making decisions and taking actions in dynamic environments without constant human intervention.", 0)
add_bullet_point(text_frame, "Key Characteristics:", 0)
add_bullet_point(text_frame, "Autonomy: Operates independently, often guided by high-level objectives and rules.", 1)
add_bullet_point(text_frame, "Goal-Oriented: Focuses on achieving specific tasks or objectives, involving planning and execution.", 1)
add_bullet_point(text_frame, "Memory & Learning: Retains information from past interactions and adapts strategies over time for better performance.", 1)
add_bullet_point(text_frame, "Perception & Action: Perceives its environment through sensors or data and takes actions to influence it, learning from feedback loops.", 1)
add_bullet_point(text_frame, "Examples & Applications:", 0)
add_bullet_point(text_frame, "Autonomous Agents: AI assistants managing complex workflows like travel booking or project management.", 1)
add_bullet_point(text_frame, "Robotics: Robots that navigate and perform physical tasks in unstructured or dynamic environments.", 1)
add_bullet_point(text_frame, "Gaming AI: Non-player characters (NPCs) exhibiting intelligent, adaptive behaviors and decision-making.", 1)

# --- Slide 2: Introduction to Generative AI ---
slide_layout = prs.slide_layouts[TITLE_CONTENT_LAYOUT]
slide = prs.slides.add_slide(slide_layout)
apply_slide_background(slide)

title = slide.shapes.title
title.text = "Exploring Generative AI 🎨"
set_title_format(title)

text_frame = slide.placeholders[1].text_frame
add_bullet_point(text_frame, "Definition: Generative AI refers to models capable of producing new, original content that closely resembles real-world data they were trained on.", 0)
add_bullet_point(text_frame, "Key Characteristics:", 0)
add_bullet_point(text_frame, "Content Creation: Specializes in generating diverse outputs such as text, images, audio, video, and code.", 1)
add_bullet_point(text_frame, "Pattern Learning: Identifies and replicates underlying statistical patterns and structures from massive datasets.", 1)
add_bullet_point(text_frame, "Creativity: Synthesizes novel combinations of learned patterns to create unique and often innovative artifacts.", 1)
add_bullet_point(text_frame, "Diversity: Aims to produce varied outputs for a given prompt, reflecting the breadth and richness of its training data.", 1)
add_bullet_point(text_frame, "Examples & Applications:", 0)
add_bullet_point(text_frame, "Large Language Models (LLMs): Generating human-like text, summaries, translations, and creative writing (e.g., ChatGPT).", 1)
add_bullet_point(text_frame, "Diffusion Models: Creating photorealistic images from text descriptions or modifying existing images (e.g., DALL-E, Midjourney, Stable Diffusion).", 1)
add_bullet_point(text_frame, "Generative Adversarial Networks (GANs): Used for deepfakes, style transfer, synthetic data generation, and drug discovery.", 1)

# --- Slide 3: Agentic vs. Generative AI Comparison ---
slide_layout = prs.slide_layouts[TITLE_CONTENT_LAYOUT]
slide = prs.slides.add_slide(slide_layout)
apply_slide_background(slide)

title = slide.shapes.title
title.text = "Agentic vs. Generative AI: A Comparison ⚖️"
set_title_format(title)

text_frame = slide.placeholders[1].text_frame
add_bullet_point(text_frame, "Core Purpose:", 0)
add_bullet_point(text_frame, "Agentic AI: Primarily focused on 'doing'—executing actions, making decisions, and achieving goals in dynamic environments.", 1)
add_bullet_point(text_frame, "Generative AI: Primarily focused on 'creating'—synthesizing new content, data, or media based on learned patterns.", 1)
add_bullet_point(text_frame, "Operational Model:", 0)
add_bullet_point(text_frame, "Agentic AI: Employs planning, reasoning, monitoring, and adapting based on continuous feedback and environmental changes.", 1)
add_bullet_point(text_frame, "Generative AI: Learns complex data distributions to produce novel samples that fit those distributions, often in a single pass.", 1)
add_bullet_point(text_frame, "Primary Output:", 0)
add_bullet_point(text_frame, "Agentic AI: Actions, executed tasks, completed objectives, strategic decisions, and changes within an environment.", 1)
add_bullet_point(text_frame, "Generative AI: Text, images, audio, video, code, 3D models, or other forms of synthetic digital content.", 1)
add_bullet_point(text_frame, "Typical Applications:", 0)
add_bullet_point(text_frame, "Agentic AI: Autonomous driving, intelligent personal assistants, business process automation, robotic control systems.", 1)
add_bullet_point(text_frame, "Generative AI: Content creation, artistic endeavors, data augmentation, creative design, personalized marketing materials.", 1)

# --- Slide 4: Introduction to Prompt Engineering ---
slide_layout = prs.slide_layouts[TITLE_CONTENT_LAYOUT]
slide = prs.slides.add_slide(slide_layout)
apply_slide_background(slide)

title = slide.shapes.title
title.text = "Introduction to Prompt Engineering 📝"
set_title_format(title)

text_frame = slide.placeholders[1].text_frame
add_bullet_point(text_frame, "What is Prompt Engineering?", 0)
add_bullet_point(text_frame, "The specialized discipline of designing and refining inputs (prompts) to guide AI models, especially large language models (LLMs) and generative models, to produce desired, high-quality outputs.", 1)
add_bullet_point(text_frame, "It involves understanding how models interpret instructions and contexts to elicit specific responses.", 1)
add_bullet_point(text_frame, "Why is it Important? 💡", 0)
add_bullet_point(text_frame, "Maximizing Output Quality: Poorly constructed prompts lead to irrelevant, inaccurate, or low-quality AI responses.", 1)
add_bullet_point(text_frame, "Controlling AI Behavior: Directing the model to adhere to specific tones, styles, formats, or constraints.", 1)
add_bullet_point(text_frame, "Unlocking Full Potential: Enabling users to leverage AI for complex reasoning, creative generation, and efficient problem-solving.", 1)
add_bullet_point(text_frame, "Core Goals of Prompt Engineering:", 0)
add_bullet_point(text_frame, "Clarity: Ensuring the AI understands the user's request precisely and unambiguously.", 1)
add_bullet_point(text_frame, "Specificity: Guiding the AI towards particular aspects, details, or examples relevant to the task.", 1)
add_bullet_point(text_frame, "Efficiency: Obtaining optimal results with fewer iterations and less refinement.", 1)
add_bullet_point(text_frame, "Robustness: Creating prompts that are resilient to minor variations or ambiguities in phrasing.", 1)

# --- Slide 5: Effective Prompting Techniques ---
slide_layout = prs.slide_layouts[TITLE_CONTENT_LAYOUT]
slide = prs.slides.add_slide(slide_layout)
apply_slide_background(slide)

title = slide.shapes.title
title.text = "Effective Prompting Techniques ✨"
set_title_format(title)

text_frame = slide.placeholders[1].text_frame
add_bullet_point(text_frame, "Zero-Shot Prompting:", 0)
add_bullet_point(text_frame, "Providing a task description without any examples. Relies solely on the model's pre-trained knowledge to generate a response.", 1)
add_bullet_point(text_frame, "Example: 'Translate the following English text to French: \"Hello, how are you today?\"'", 2)
add_bullet_point(text_frame, "Few-Shot Prompting:", 0)
add_bullet_point(text_frame, "Including a few illustrative examples within the prompt to demonstrate the desired output format, style, or reasoning pattern.", 1)
add_bullet_point(text_frame, "Example: 'The capital of France is Paris. The capital of Japan is Tokyo. The capital of Germany is ____.'", 2)
add_bullet_point(text_frame, "Chain-of-Thought (CoT) Prompting:", 0)
add_bullet_point(text_frame, "Instructing the model to 'think step-by-step' or 'explain its reasoning' before providing the final answer. Greatly improves performance on complex multi-step reasoning tasks.", 1)
add_bullet_point(text_frame, "Role-Playing / Persona Prompting:", 0)
add_bullet_point(text_frame, "Assigning a specific persona or role to the AI model to influence its tone, expertise, and knowledge base for the interaction.", 1)
add_bullet_point(text_frame, "Example: 'You are a seasoned marketing expert. Advise me on effective strategies for launching a new tech product.'", 2)
add_bullet_point(text_frame, "Instruction Tuning & Delimiters:", 0)
add_bullet_point(text_frame, "Using clear, direct, and unambiguous instructions, often incorporating delimiters (e.g., triple quotes, XML tags) to separate instructions from context.", 1)
add_bullet_point(text_frame, "Techniques include specifying output format (JSON, bullet points), length constraints, or negative constraints.", 1)

# --- Slide 6: Conclusion and Key Takeaways ---
slide_layout = prs.slide_layouts[TITLE_CONTENT_LAYOUT]
slide = prs.slides.add_slide(slide_layout)
apply_slide_background(slide)

title = slide.shapes.title
title.text = "Conclusion & Key Takeaways ✅"
set_title_format(title)

text_frame = slide.placeholders[1].text_frame
add_bullet_point(text_frame, "Distinct but Complementary AI Paradigms:", 0)
add_bullet_point(text_frame, "Agentic AI excels in autonomous decision-making, planning, and task execution within dynamic environments.", 1)
add_bullet_point(text_frame, "Generative AI specializes in creating novel and diverse content, learning intricate patterns from vast datasets.", 1)
add_bullet_point(text_frame, "The synergy between these two fields promises to build more sophisticated AI systems capable of both intelligent action and creative output.", 1)
add_bullet_point(text_frame, "The Indispensable Role of Prompt Engineering:", 0)
add_bullet_point(text_frame, "Prompt engineering is crucial for effectively interacting with and maximizing the utility of powerful Generative AI models.", 1)
add_bullet_point(text_frame, "Well-crafted prompts are the key to ensuring accuracy, relevance, and creativity in AI-generated content, bridging the gap between human intent and machine output.", 1)
add_bullet_point(text_frame, "Continuous Evolution & Future Impact:", 0)
add_bullet_point(text_frame, "Both Agentic and Generative AI are rapidly advancing, pushing the boundaries of what artificial intelligence can achieve.", 1)
add_bullet_point(text_frame, "A clear understanding of these concepts and techniques is vital for individuals and organizations navigating the evolving landscape of AI development and application.", 1)

# --- Any Questions? Slide ---
create_special_centered_slide(prs, "Any Questions? 🤔")

# --- Thank You Slide ---
create_special_centered_slide(prs, "Thank You! 🙏")

# Save the presentation
prs.save("powerpointai_ppt.pptx")