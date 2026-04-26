# 🎵 RAG-Powered Music Recommender

## Original Project
This project extends the **Module 3 Music Recommender Simulation** from CodePath's AI110 course. The original system represented songs and user taste profiles as data, then used a weighted scoring algorithm to match songs from a small CSV catalog to a hardcoded user profile based on genre, mood, energy, valence, tempo, danceability, and acousticness.

## Title and Summary
The RAG-Powered Music Recommender is an AI system that takes natural language input from a user and returns personalized music recommendations with explanations. Instead of matching numbers to numbers like the original, this system understands what you mean when you say "late night vibes" or "sad and heartbroken" by retrieving relevant musical context before generating a response. It is faster, more flexible, and far more human to interact with.

## 📹 Demo Walkthrough
[Watch the full video walkthrough here](https://www.loom.com/share/fa5b4236b9c940f38aa14a618543c071)

## Architecture Overview
![System Architecture](assets/architecture.png)

The system works in four stages:
1. The user types a natural language mood or genre description
2. The input validator checks that the input is meaningful
3. The RAG retriever searches a local knowledge base of genre and mood descriptions using semantic similarity via ChromaDB and sentence-transformers
4. The retrieved context plus the user input are sent to Claude which generates three personalized song or artist recommendations with explanations
5. Every interaction is logged to app.log for reliability tracking

## Setup Instructions

**1. Clone the repository**
```bash
git clone https://github.com/HunterMena/applied-ai-system-project.git
cd applied-ai-system-project
```

**2. Install dependencies**
```bash
pip install anthropic chromadb sentence-transformers python-dotenv
```

**3. Add your API key**

Create a `.env` file in the root of the project:
ANTHROPIC_API_KEY=your-api-key-here

**4. Run the app**
```bash
py -m src.main
```

**5. Run the tests**
```bash
py tests/test_recommender.py
```

## Sample Interactions

 RAG-Powered Music Recommender

What are you in the mood for? (or type 'quit'): Late Night
Batches: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 1/1 [00:00<00:00, 106.95it/s]

# Late Night Vibes 🌙

Great choice! Here are three perfect picks for winding down:

**1. Frank Ocean - "Thinkin Bout You"**
This smooth R&B track has that dreamy, moody quality that's perfect for late night reflection, with a warm vibe that just melts into the background.

**2. Shlohmo - "Buried"**
A gorgeous lo-fi instrumental that's atmospheric and introspective—ideal for those quiet, contemplative late night moments when you want something that feels intimate without demanding attention.

**3. Cory Wong - "Butterfly"**
This jazzy, soulful track has just enough warmth and melody to keep things interesting while maintaining that mellow energy that won't keep you wired when you're trying to wind down.

Hope these help set the mood! 🎵

What are you in the mood for? (or type 'quit'): Road Trip
Batches: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 1/1 [00:00<00:00, 86.05it/s]

# Road Trip Playlist Recommendations 🚗

Here are three awesome picks to keep the energy up on your adventure:

**1. "Don't Stop Believin'" by Journey**
This is the ultimate road trip anthem with its soaring vocals, infectious energy, and that chorus that basically demands singalongs—it's a classic for a reason!

**2. "Walking on Sunshine" by Katrina & The Waves**
Pure upbeat pop joy with an irresistible melody and feel-good vibes that'll have you and your passengers smiling the whole way there.

**3. "Seven Nation Army" by The White Stripes**
This rock track has that perfect mid-to-high energy with a catchy, memorable riff that's easy to get hyped about without being exhausting over long drives.

All three have that sweet spot of being energetic, singalong-worthy, and just the right amount of fun to keep you engaged on the road. Have an amazing trip! 🎵

What are you in the mood for? (or type 'quit'): Relaxing
Batches: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 1/1 [00:00<00:00, 78.93it/s]

# Relaxing Music Picks for You 🎵

Here are three perfect picks to help you unwind:

**1. Nujabes - "Feather"**
This lo-fi jazz classic has that dreamy, warm vibe with smooth instrumentation and a laid-back tempo that just melts stress away. It's the definition of cozy background music!

**2. Sade - "The Sweetest Taboo"**
Sade's silky-smooth R&B vocals paired with minimal, elegant production create the perfect low-energy atmosphere for pure relaxation. Her voice alone is like a warm hug.

**3. Chill Vibes by Ólafur Arnalds**
This ambient piano piece is incredibly gentle with soft strings that create an almost meditative space—perfect when you want zero energy and maximum calm. It's like musical comfort food.

Hope these help you find your zen! 😊 Let me know if you'd like more recommendations!

What are you in the mood for? (or type 'quit'): 

## Design Decisions

**Why RAG?**
The original system was limited to songs in a small CSV file and required hardcoded numeric profiles. RAG allows the system to understand natural language and ground its responses in real musical knowledge rather than guessing.

**Why ChromaDB and sentence-transformers?**
ChromaDB is lightweight and runs locally with no external database needed. The `all-MiniLM-L6-v2` sentence transformer model is small, fast, and accurate enough for this use case without requiring a GPU.

**Why Claude Haiku?**
Haiku is the fastest and most cost-efficient Claude model, which is ideal for a conversational app where low latency matters more than long-form reasoning.

**Trade-offs**
The knowledge base is manually written and small. A larger or automatically updated knowledge base would improve recommendation quality. The system also has no memory between sessions, so it cannot learn from past interactions.

## Testing Summary
![Test output](assets/tests.png)


The system handled all tested inputs correctly. The main limitation discovered during testing is that the knowledge base only covers 8 genres and 8 moods, so very niche queries may not retrieve highly specific context.

## Reflection
Building this project taught me that the gap between a rule-based system and an AI-powered one is not just about intelligence — it is about flexibility. The original recommender was transparent and explainable but completely rigid. Adding RAG meant the system could handle inputs it was never explicitly programmed for, which felt like a meaningful leap.

It also taught me that retrieval quality matters as much as generation quality. If the knowledge base returns irrelevant context, even a powerful language model will give a worse answer. The pipeline is only as strong as its weakest link.

## Ethics and Limitations

**Limitations and biases**
The knowledge base reflects mainstream Western music genres. Genres like Afrobeats, K-pop, Cumbia, or Qawwali are not represented, which means users asking for those styles will get poor results. The system also has no content filtering, so it could recommend music with explicit lyrics to any user.

**Potential misuse**
The system could be used to build filter bubbles by always recommending the same genres. To prevent this, future versions could add a diversity score that ensures recommendations span multiple genres.

**What surprised me during testing**
The retriever was better than expected at matching vague emotional language like "sad" to relevant mood descriptions. It was worse at handling very specific technical requests like "songs in 7/8 time signature" because that level of detail was not in the knowledge base.

**AI collaboration**
Claude was helpful when suggesting the structure for the RAG pipeline — specifically the idea of splitting the knowledge base into separate genre and mood files made retrieval more accurate. One instance where its suggestion was flawed was the original use of `chromadb.Client()` which is deprecated in newer versions of ChromaDB and caused an import error that had to be debugged manually.