# AI Story Generator

A web-based application that generates engaging, well-structured stories using AI based on user-provided inputs including story category, characters, setting, themes, and more.

## Features

- **Multiple Story Categories**: Fantasy, Science Fiction, Horror, Romance, Mystery/Thriller, Adventure, Superhero, Slice of Life, Historical, and Custom
- **Customizable Elements**: 
  - Characters
  - Setting
  - Themes
  - Powers/Abilities
  - Tone (dark, hopeful, comedic, tragic, etc.)
  - Specific plot points or twists
- **AI-Powered Generation**: Uses OpenAI's GPT-4 to create engaging stories
- **Beautiful UI**: Modern, responsive design with smooth animations

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

1. **Clone or download this repository**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**:
   - Create a `.env` file in the root directory
   - Add your API key:
     ```
     OPENAI_API_KEY=your_api_key_here
     ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

1. **Select a Story Category** from the dropdown menu
2. **Fill in the story elements** (all fields are optional except category):
   - Characters: Describe your main characters
   - Setting: Where does the story take place?
   - Themes: What themes should the story explore?
   - Powers/Abilities: If applicable, describe any special abilities
   - Tone: Choose the overall mood of the story
   - Plot Points: Add any specific events or twists you want included
3. **Click "Generate Story"** and wait for the AI to create your story
4. **Read and enjoy** your generated story!

## Story Generation Rules

The AI follows these guidelines when generating stories:

- Stories strongly follow the chosen category/genre
- All provided keywords are naturally integrated
- Consistent tone, pacing, and character behavior
- Vivid descriptions and immersive storytelling
- No contradictions or unresolved plot logic
- Default length: 800-1200 words

## Project Structure

```
ai_story/
├── app.py              # Flask backend server
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (create this)
├── README.md          # This file
└── static/
    ├── index.html     # Frontend HTML
    ├── style.css      # Styling
    └── script.js      # Frontend JavaScript
```

## Troubleshooting

- **"Failed to generate story" error**: Check that your OpenAI API key is correctly set in the `.env` file
- **Port already in use**: Change the port in `app.py` (line with `app.run(debug=True, port=5000)`)
- **Module not found errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`

## Notes

- The application uses OpenAI's GPT-4 model, which requires API credits
- Each story generation uses API tokens, so be mindful of usage
- Stories are generated fresh each time - they are not saved

## License

This project is open source and available for personal and educational use.



