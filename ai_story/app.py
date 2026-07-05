from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Story categories
STORY_CATEGORIES = [
    'Fantasy',
    'Science Fiction',
    'Horror',
    'Romance',
    'Mystery / Thriller',
    'Adventure',
    'Superhero',
    'Slice of Life',
    'Historical',
    'Custom'
]

def build_story_prompt(category, keywords_data):
    """Build a comprehensive prompt for story generation."""
    
    prompt = f"""You are an expert storyteller. Generate a well-structured, engaging story based on the following specifications:

STORY CATEGORY: {category}

STORY REQUIREMENTS:
1. The story must strongly follow the {category} genre conventions.
2. All provided elements must be naturally integrated into the story.
3. Maintain consistent tone, pacing, and character behavior throughout.
4. Use vivid descriptions and immersive storytelling techniques.
5. Avoid contradictions or unresolved plot logic.
6. Do not introduce new major characters unless necessary for the plot.

STORY ELEMENTS TO INCLUDE:"""

    if keywords_data.get('characters'):
        prompt += f"\n- Characters: {keywords_data['characters']}"
    
    if keywords_data.get('setting'):
        prompt += f"\n- Setting: {keywords_data['setting']}"
    
    if keywords_data.get('themes'):
        prompt += f"\n- Themes: {keywords_data['themes']}"
    
    if keywords_data.get('powers'):
        prompt += f"\n- Powers/Abilities: {keywords_data['powers']}"
    
    if keywords_data.get('tone'):
        prompt += f"\n- Tone: {keywords_data['tone']}"
    
    if keywords_data.get('plot_points'):
        prompt += f"\n- Specific Plot Points/Twists: {keywords_data['plot_points']}"

    prompt += """

OUTPUT FORMAT:
- Title (compelling and genre-appropriate)
- Story (structured into clear paragraphs, 800-1200 words)
- Optional ending hook or cliffhanger

STYLE GUIDELINES:
- Match the writing style to the chosen category.
- Show, don't tell.
- Dialogue should feel natural and purposeful.
- Keep the story engaging from start to finish.
- Use vivid, immersive descriptions.

Generate the story now. Format the output with:
1. TITLE: [title]
2. STORY: [story content in paragraphs]
3. ENDING: [optional hook/cliffhanger]
"""

    return prompt

def generate_manual_story(category, keywords_data):
    """Generate a story manually using templates when API is unavailable."""
    import random
    
    # Extract keywords with defaults
    characters = keywords_data.get('characters', 'a protagonist')
    setting = keywords_data.get('setting', 'a mysterious place')
    themes = keywords_data.get('themes', 'journey and discovery')
    powers = keywords_data.get('powers', '')
    tone = keywords_data.get('tone', 'hopeful')
    plot_points = keywords_data.get('plot_points', '')
    
    # Story templates by category
    story_templates = {
        'Fantasy': {
            'title': f"The Quest of {characters.split(',')[0].strip() if ',' in characters else characters}",
            'opening': f"In the realm of {setting}, where ancient magic still flowed through the very air, {characters} found themselves at a crossroads. The themes of {themes} weighed heavily upon their heart as they gazed upon the path ahead.",
            'middle': f"Through trials and tribulations, {characters} discovered hidden truths about themselves and the world around them. The {setting} revealed secrets long forgotten, and the power of {themes} guided their every step.",
            'climax': f"When the moment of truth arrived, {characters} faced their greatest challenge. {plot_points if plot_points else 'The fate of everything they held dear hung in the balance.'}",
            'ending': f"And so, {characters} emerged changed, carrying the lessons of {themes} forward into a new chapter of their life."
        },
        'Science Fiction': {
            'title': f"Beyond the {setting}",
            'opening': f"In the year 2157, aboard the {setting}, {characters} received a transmission that would change everything. The message spoke of {themes}, concepts that challenged everything they thought they knew about the universe.",
            'middle': f"As {characters} delved deeper into the mystery, they uncovered evidence of {plot_points if plot_points else 'an ancient civilization'} that defied explanation. The {setting} became both their sanctuary and their prison as they raced against time.",
            'climax': f"The revelation came when {characters} discovered the truth about {themes}. Everything they believed was about to be shattered, and the future of humanity depended on their next decision.",
            'ending': f"With the mission complete, {characters} looked out at the stars, knowing that the journey of {themes} was only just beginning."
        },
        'Horror': {
            'title': f"The Shadows of {setting}",
            'opening': f"The old {setting} had stood abandoned for decades, but when {characters} decided to investigate, they had no idea what awaited them. The air itself seemed to whisper warnings about {themes}.",
            'middle': f"Strange occurrences began to plague {characters} as they explored deeper into the {setting}. Each step revealed more about the dark history tied to {themes}, and escape seemed less likely with every passing moment.",
            'climax': f"The truth emerged in the darkest hour: {plot_points if plot_points else 'the entity that haunted the place was not what it seemed'}. {characters} realized they were part of something far more sinister than they could have imagined.",
            'ending': f"Though {characters} survived, the experience left them forever changed. The {setting} would remain in their nightmares, a constant reminder of the {tone} nature of {themes}."
        },
        'Romance': {
            'title': f"Hearts in {setting}",
            'opening': f"In the beautiful {setting}, {characters} found themselves drawn together by fate. The themes of {themes} seemed to guide their paths, bringing them closer despite the obstacles that stood in their way.",
            'middle': f"As {characters} spent more time together, they discovered that {themes} was more than just a concept—it was the foundation of something real. The {setting} became the backdrop for moments they would cherish forever.",
            'climax': f"Just when everything seemed perfect, {plot_points if plot_points else 'a misunderstanding threatened to tear them apart'}. {characters} had to decide whether {themes} was worth fighting for.",
            'ending': f"In the end, {characters} realized that true {themes} meant facing challenges together. The {setting} would always hold a special place in their hearts, where their story truly began."
        },
        'Mystery / Thriller': {
            'title': f"The Secret of {setting}",
            'opening': f"When {characters} arrived at {setting}, they expected a routine investigation. But the case surrounding {themes} proved to be far more complex than anyone could have anticipated.",
            'middle': f"Each clue {characters} uncovered led to more questions. The {setting} held secrets that someone was desperate to keep hidden, and the deeper they dug, the more dangerous it became.",
            'climax': f"The breakthrough came when {characters} connected the dots: {plot_points if plot_points else 'the truth was hidden in plain sight all along'}. But revealing it meant risking everything, including their own lives.",
            'ending': f"With the mystery solved, {characters} left {setting} forever changed. The case of {themes} would go down in history, but the scars would remain."
        },
        'Adventure': {
            'title': f"The Journey to {setting}",
            'opening': f"The map had been passed down through generations, leading to the legendary {setting}. {characters} knew this was the adventure they had been waiting for, a quest that would test their resolve and teach them about {themes}.",
            'middle': f"Through treacherous terrain and unexpected challenges, {characters} pressed onward. The {setting} drew closer with each passing day, and the lessons of {themes} became their guiding light.",
            'climax': f"At the final destination, {characters} discovered that {plot_points if plot_points else 'the real treasure was not what they expected'}. The true value of {themes} revealed itself in ways they never imagined.",
            'ending': f"Returning home, {characters} carried with them not just memories of {setting}, but the wisdom of {themes} that would shape the rest of their days."
        },
        'Superhero': {
            'title': f"{characters.split(',')[0].strip() if ',' in characters else characters}: The {setting} Crisis",
            'opening': f"When {setting} came under threat, {characters} knew it was time to act. With {powers if powers else 'their incredible abilities'}, they prepared to face a challenge that would test everything they believed about {themes}.",
            'middle': f"As the battle raged, {characters} discovered that {themes} was not just a concept—it was the source of their true power. The {setting} became a battleground where the fate of many hung in the balance.",
            'climax': f"In the final confrontation, {characters} faced {plot_points if plot_points else 'their greatest enemy'}. It would take more than {powers if powers else 'their abilities'} to prevail; it would require understanding the true meaning of {themes}.",
            'ending': f"Victory came at a cost, but {characters} emerged stronger. The {setting} was safe, and the lessons of {themes} would guide them in battles yet to come."
        },
        'Slice of Life': {
            'title': f"Days in {setting}",
            'opening': f"Life in {setting} had always been ordinary for {characters}, until the day everything changed. The simple act of {themes} opened their eyes to possibilities they had never considered.",
            'middle': f"As {characters} navigated the ups and downs of daily life, they found that {themes} was woven into every moment. The {setting} became a place of growth, where small moments held great meaning.",
            'climax': f"When {plot_points if plot_points else 'an unexpected opportunity arose'}, {characters} had to decide whether to embrace change or stay in their comfort zone. The choice would define their understanding of {themes}.",
            'ending': f"Looking back, {characters} realized that the journey through {setting} had taught them that {themes} was found not in grand gestures, but in the quiet moments of everyday life."
        },
        'Historical': {
            'title': f"The {setting} Chronicles",
            'opening': f"In the year {random.randint(1800, 1950)}, {setting} was a place of great significance. {characters} found themselves caught in the currents of history, where {themes} shaped the course of events.",
            'middle': f"As {characters} navigated the complexities of their time, they witnessed firsthand how {themes} influenced the world around them. The {setting} became a witness to moments that would be remembered for generations.",
            'climax': f"When {plot_points if plot_points else 'a pivotal moment in history arrived'}, {characters} played a role they never expected. The themes of {themes} came to a head, and their actions would echo through time.",
            'ending': f"Though {characters} would eventually fade into history, their story in {setting} remained, a testament to how {themes} shaped not just their lives, but the world itself."
        }
    }
    
    # Get template for category or use default
    # If Custom category, use Adventure template but incorporate more user creativity
    if category == 'Custom' or category not in story_templates:
        template = story_templates['Adventure']
        # For custom, make it more flexible
        template['title'] = f"The Tale of {characters.split(',')[0].strip() if ',' in characters else characters}"
    else:
        template = story_templates.get(category, story_templates['Adventure'])
    
    # Build the story
    story_parts = [
        template['opening'],
        "",
        template['middle'],
        "",
        template['climax'],
        "",
        template['ending']
    ]
    
    story = "\n".join(story_parts)
    
    # Add tone adjustments
    if tone == 'dark':
        story = story.replace("discovered", "uncovered dark truths about")
        story = story.replace("beautiful", "ominous")
    elif tone == 'comedic':
        story = story.replace("found themselves", "somehow found themselves")
        story = story.replace("realized", "suddenly realized, much to their own surprise")
    elif tone == 'tragic':
        story = story.replace("emerged changed", "emerged forever scarred")
        story = story.replace("victory came", "victory came, but at great cost")
    
    return {
        'title': template['title'],
        'story': story,
        'ending': f"Note: This story was generated using our fallback system. The themes of {themes} continue to resonate, leaving {characters} with questions that may never be fully answered."
    }

@app.route('/')
def index():
    """Serve the main HTML page."""
    return send_from_directory('static', 'index.html')

@app.route('/style.css')
def style_css():
    """Serve CSS file."""
    return send_from_directory('static', 'style.css')

@app.route('/script.js')
def script_js():
    """Serve JavaScript file."""
    return send_from_directory('static', 'script.js')

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Return available story categories."""
    return jsonify({'categories': STORY_CATEGORIES})

@app.route('/api/generate', methods=['POST'])
def generate_story():
    """Generate a story based on user inputs."""
    try:
        data = request.json
        
        # Validate required fields
        if not data.get('category'):
            return jsonify({'error': 'Story category is required'}), 400
        
        category = data['category']
        keywords = data.get('keywords', {})
        
        # Build the prompt
        prompt = build_story_prompt(category, keywords)
        
        # Generate story using OpenAI
        # Try different models in order of preference
        models_to_try = ["gpt-4o", "gpt-4-turbo", "gpt-4", "gpt-3.5-turbo"]
        response = None
        last_error = None
        
        for model in models_to_try:
            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a creative and skilled storyteller who writes engaging, well-structured stories across all genres."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=0.8,
                    max_tokens=2000
                )
                break  # Success, exit the loop
            except Exception as e:
                last_error = e
                continue  # Try next model
        
        if response is None:
            # API failed, use manual fallback
            print(f"API unavailable, using manual story generator. Last error: {str(last_error)}")
            manual_story = generate_manual_story(category, keywords)
            return jsonify({
                'success': True,
                'title': manual_story['title'],
                'story': manual_story['story'],
                'ending': manual_story['ending'],
                'fallback': True  # Indicate this was generated manually
            })
        
        story_text = response.choices[0].message.content
        
        # Parse the response to extract title, story, and ending
        title = ""
        story = ""
        ending = ""
        
        lines = story_text.split('\n')
        current_section = None
        
        for line in lines:
            line_upper = line.upper().strip()
            if 'TITLE:' in line_upper:
                title = line.split(':', 1)[1].strip() if ':' in line else line.strip()
                current_section = 'title'
            elif 'STORY:' in line_upper:
                current_section = 'story'
                if ':' in line:
                    story += line.split(':', 1)[1].strip() + '\n'
            elif 'ENDING:' in line_upper:
                current_section = 'ending'
                if ':' in line:
                    ending += line.split(':', 1)[1].strip() + '\n'
            else:
                if current_section == 'story':
                    story += line + '\n'
                elif current_section == 'ending':
                    ending += line + '\n'
                elif current_section == 'title' and not title:
                    title = line.strip()
        
        # If parsing failed, use the whole response as story
        if not story:
            story = story_text
        
        return jsonify({
            'success': True,
            'title': title or 'Untitled Story',
            'story': story.strip(),
            'ending': ending.strip() if ending else None
        })
            
    except Exception as e:
        # If all else fails, try manual fallback
        try:
            data = request.json
            category = data.get('category', 'Adventure')
            keywords = data.get('keywords', {})
            manual_story = generate_manual_story(category, keywords)
            return jsonify({
                'success': True,
                'title': manual_story['title'],
                'story': manual_story['story'],
                'ending': manual_story['ending'],
                'fallback': True
            })
        except:
            return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)

