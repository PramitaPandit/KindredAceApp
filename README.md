# Kindred

Kindred is a Streamlit prototype for a boundary-first connection app designed around ace-spectrum users. It helps people explore friendship, dating, queerplatonic partnership, life partnership, and community through compatibility and consent rather than sexual pressure.

## Problem statement

Most mainstream connection apps push speed, ambiguity, and physical escalation. That creates friction for ace-spectrum users who often need clearer pacing, stronger boundaries, and more explicit communication norms. Kindred reframes matching around relational intent, privacy, emotional pace, affection comfort, and shared interests.

## Features

- Warm landing page that explains the concept and value proposition
- Profile builder for goals, orientation, pace, affection comfort, communication style, interests, and boundaries
- Explainable compatibility scoring from 0 to 100
- Heavier weighting for boundary alignment and connection goal
- Top 3 synthetic matches with shared interests, boundary alignment, and a suggested first message
- Dedicated safety and privacy section for demo conversations
- No API keys, sign-in flow, or backend required

## Tech stack

- Python
- Streamlit

## How to run

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the app:

```bash
streamlit run app.py
```

4. Open the local Streamlit URL shown in your terminal.

## Demo workflow

1. Open the app and review the landing page.
2. Go to the `Build Profile` tab.
3. Select a connection goal, orientation, pace, boundaries, and interests.
4. Submit the form to generate the top 3 matches.
5. Use the match explanations and first-message prompts to walk through the product concept.
6. Open the `Safety` tab to discuss trust, consent, and privacy principles.

## Privacy note

This prototype uses fully synthetic demo profiles only. It does not store real sensitive identity data, and it is intended for local demonstration rather than production use.

## Future work

- Add profile saving and session history
- Add filtering for geography, accessibility needs, and group formats
- Add explicit trust and reporting flows
- Add richer compatibility logic with adjustable weighting
- Add onboarding language tailored for different ace-spectrum experiences
