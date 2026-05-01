from __future__ import annotations

from pathlib import Path

import streamlit as st

from matcher import build_user_profile, find_top_matches, load_profiles


st.set_page_config(
    page_title="Kindred",
    page_icon="💛",
    layout="wide",
    initial_sidebar_state="collapsed",
)


CONNECTION_GOALS = [
    "friendship",
    "dating",
    "queerplatonic partnership",
    "life partner",
    "community",
]
ROMANTIC_ORIENTATIONS = [
    "romantic",
    "aromantic",
    "demiromantic",
    "gray-romantic",
    "questioning",
    "prefer not to say",
]
EMOTIONAL_PACE = ["slow", "moderate", "open to faster connection"]
AFFECTION_COMFORT = [
    "none",
    "hand-holding",
    "cuddling",
    "kissing",
    "open to discussion",
]
COMMUNICATION_STYLES = [
    "texting often",
    "occasional check-ins",
    "voice calls",
    "in-person first",
    "slow replies okay",
]
INTERESTS = [
    "books",
    "gaming",
    "art",
    "museums",
    "hiking",
    "tennis",
    "movies",
    "cafes",
    "volunteering",
    "tech",
    "travel",
]
BOUNDARIES = [
    "no pressure",
    "friendship first",
    "public first meetups",
    "no sexual expectations",
    "privacy-focused",
]
HERO_IMAGE = Path("assets/hero.png")
MATCH_IMAGE = Path("assets/match.png")
SAFETY_IMAGE = Path("assets/safety.png")
ROMANTIC_IMAGE = Path("assets/romantic.png")
PICNIC_IMAGE = Path("assets/picnic.png")
TENNIS_IMAGE = Path("assets/tennis.png")
QUEER_ROMANTIC_IMAGE = Path("assets/queer_romantic.png")
QUEER_PICNIC_IMAGE = Path("assets/queer_picnic.png")


def inject_styles() -> None:
    st.markdown(
        """
        <style>
            :root {
                --bg: #FAF6F1;
                --card: #FFFDFC;
                --primary: #C97C6D;
                --secondary: #CBBFD9;
                --blush: #F3D9D2;
                --text: #352B3B;
                --muted: #6E5E6A;
                --line: rgba(53, 43, 59, 0.09);
                --shadow: 0 18px 50px rgba(53, 43, 59, 0.08);
            }
            .stApp {
                background:
                    radial-gradient(circle at 1px 1px, rgba(201, 124, 109, 0.05) 1px, transparent 0),
                    radial-gradient(circle at 10% 10%, rgba(243, 217, 210, 0.9), transparent 24%),
                    radial-gradient(circle at 88% 8%, rgba(203, 191, 217, 0.6), transparent 22%),
                    linear-gradient(180deg, var(--bg) 0%, #f8f2eb 100%);
                background-size: 18px 18px, auto, auto, auto;
                color: var(--text);
                overflow-x: hidden;
            }
            html, body {
                overflow-x: hidden;
            }
            header[data-testid="stHeader"],
            [data-testid="stToolbar"],
            [data-testid="stDecoration"],
            [data-testid="stStatusWidget"],
            [data-testid="stAppDeployButton"],
            #MainMenu,
            footer {
                display: none !important;
                visibility: hidden !important;
                height: 0 !important;
            }
            .stAppViewContainer > .main {
                padding-top: 0 !important;
            }
            .block-container {
                max-width: 1180px;
                padding-top: 0.55rem;
                padding-bottom: 4rem;
                padding-left: 2rem;
                padding-right: 2rem;
            }
            html, body, [class*="css"] {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            }
            h1, h2, h3, h4 {
                color: var(--text);
                letter-spacing: -0.02em;
            }
            p, label, li {
                color: var(--text);
            }
            .small-note {
                color: var(--muted);
                font-size: 0.96rem;
                line-height: 1.55;
            }
            .story-block {
                position: relative;
                margin-bottom: 1.5rem;
            }
            .story-block::before {
                content: "";
                position: absolute;
                left: -14px;
                top: 12px;
                bottom: -14px;
                width: 2px;
                background: linear-gradient(180deg, rgba(201,124,109,0.18), rgba(203,191,217,0.12), transparent);
                border-radius: 999px;
            }
            .section-kicker {
                display: inline-flex;
                align-items: center;
                gap: 0.45rem;
                color: #9A5B4F;
                font-size: 0.82rem;
                font-weight: 750;
                letter-spacing: 0.04em;
                text-transform: uppercase;
                margin-bottom: 0.65rem;
            }
            .section-kicker::before {
                content: "✦";
                font-size: 0.9rem;
                color: var(--primary);
            }
            .editorial-headline {
                font-size: clamp(1.9rem, 3vw, 3rem);
                line-height: 1.02;
                margin: 0 0 0.55rem;
            }
            .section-transition {
                height: 56px;
                position: relative;
                overflow: hidden;
                margin: 0.8rem 0 1rem;
            }
            .section-transition::before {
                content: "";
                position: absolute;
                left: 0;
                right: 0;
                top: 50%;
                height: 1px;
                background: linear-gradient(90deg, transparent, rgba(201,124,109,0.2), rgba(203,191,217,0.16), transparent);
            }
            .section-transition::after {
                content: "♡";
                position: absolute;
                left: 50%;
                top: 50%;
                transform: translate(-50%, -54%);
                color: rgba(201,124,109,0.6);
                background: var(--bg);
                padding: 0 0.75rem;
                font-size: 0.95rem;
            }
            .section-title {
                position: relative;
                display: inline-block;
                margin-bottom: 1rem;
            }
            .section-title::after {
                content: "";
                position: absolute;
                left: 0;
                bottom: -8px;
                width: 72px;
                height: 3px;
                border-radius: 999px;
                background: linear-gradient(90deg, rgba(201,124,109,0.8), rgba(203,191,217,0.6));
            }
            .section-title::before {
                content: "✦";
                position: absolute;
                right: -18px;
                top: 0.2rem;
                font-size: 0.7rem;
                color: rgba(201,124,109,0.56);
            }
            .top-brand {
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 1rem;
                margin-bottom: 1.1rem;
            }
            .wordmark {
                display: inline-flex;
                align-items: center;
                gap: 0.7rem;
            }
            .wordmark-mark {
                width: 46px;
                height: 46px;
                border-radius: 16px;
                background:
                    radial-gradient(circle at top left, rgba(243,217,210,0.7), transparent 36%),
                    linear-gradient(135deg, rgba(201,124,109,0.18), rgba(203,191,217,0.32));
                border: 1px solid rgba(201,124,109,0.18);
                display: inline-flex;
                align-items: center;
                justify-content: center;
                box-shadow: 0 12px 28px rgba(53, 43, 59, 0.08);
                position: relative;
            }
            .wordmark-mark span {
                font-size: 1.12rem;
                line-height: 1;
            }
            .wordmark-mark::after {
                content: "♡";
                position: absolute;
                right: -8px;
                top: -7px;
                font-size: 0.75rem;
                color: rgba(201,124,109,0.58);
            }
            .wordmark-text {
                display: flex;
                flex-direction: column;
                gap: 0.08rem;
            }
            .wordmark-name {
                font-size: 1.16rem;
                font-weight: 800;
                color: var(--text);
                letter-spacing: -0.03em;
            }
            .wordmark-tag {
                font-size: 0.82rem;
                color: var(--muted);
            }
            .top-divider {
                height: 1px;
                background: linear-gradient(90deg, rgba(201,124,109,0.18), rgba(203,191,217,0.1), transparent);
                margin: 0.2rem 0 0.85rem;
            }
            .eyebrow {
                display: inline-block;
                background: #FFF4EF;
                color: #9A5B4F;
                border: 1px solid #EBCFC7;
                border-radius: 999px;
                padding: 0.42rem 0.8rem;
                margin-bottom: 0.9rem;
                font-weight: 700;
                font-size: 0.9rem;
            }
            .hero-title {
                font-size: clamp(2.7rem, 4.5vw, 4.9rem);
                line-height: 0.9;
                margin: 0;
            }
            .hero-headline {
                font-size: 1.55rem;
                font-weight: 750;
                margin: 0.65rem 0 0.45rem;
            }
            .hero-subtitle {
                max-width: 42rem;
                color: var(--muted);
                font-size: 1.04rem;
                line-height: 1.72;
                margin-bottom: 1.1rem;
            }
            .chip-row, .pill-row {
                display: flex;
                flex-wrap: wrap;
                gap: 0.55rem;
            }
            .kindred-chip, .pill {
                display: inline-flex;
                align-items: center;
                background: #FFF4EF;
                color: #9A5B4F;
                border: 1px solid #EBCFC7;
                border-radius: 999px;
                padding: 0.42rem 0.8rem;
                font-weight: 650;
                font-size: 0.88rem;
            }
            .kindred-chip::before {
                content: "✦";
                margin-right: 0.38rem;
                font-size: 0.76rem;
                color: rgba(154, 91, 79, 0.9);
            }
            .hero-caption {
                margin-top: 0.55rem;
                color: var(--muted);
                font-size: 0.92rem;
            }
            .hero-panel {
                background:
                    radial-gradient(circle at top right, rgba(203,191,217,0.22), transparent 28%),
                    linear-gradient(180deg, rgba(255,253,252,0.99), rgba(250,240,236,0.92));
                border: 1px solid rgba(201,124,109,0.14);
                border-radius: 30px;
                padding: 1.35rem;
                box-shadow: 0 22px 48px rgba(53, 43, 59, 0.08);
                position: relative;
                overflow: hidden;
            }
            .hero-panel::after {
                content: "";
                position: absolute;
                inset: 0;
                background:
                    radial-gradient(circle at 80% 18%, rgba(243,217,210,0.28), transparent 20%),
                    radial-gradient(circle at 18% 86%, rgba(184,201,176,0.14), transparent 18%);
                pointer-events: none;
            }
            .hero-callout {
                position: relative;
                z-index: 1;
                border-radius: 18px;
                padding: 0.85rem 0.95rem;
                margin-top: 0.85rem;
                box-shadow: 0 10px 24px rgba(53, 43, 59, 0.04);
            }
            .hero-callout.story {
                background:
                    radial-gradient(circle at top right, rgba(203,191,217,0.18), transparent 28%),
                    linear-gradient(135deg, rgba(243,217,210,0.42), rgba(203,191,217,0.18), rgba(255,252,250,0.96));
                border: 1px solid rgba(201,124,109,0.14);
                box-shadow: 0 14px 30px rgba(53, 43, 59, 0.06);
            }
            .hero-callout-label {
                font-size: 0.74rem;
                font-weight: 800;
                letter-spacing: 0.05em;
                text-transform: uppercase;
                color: #9A5B4F;
                margin-bottom: 0.25rem;
            }
            .hero-callout.story .hero-callout-label::before {
                content: "♡";
                margin-right: 0.35rem;
                color: rgba(201,124,109,0.76);
            }
            .hero-image-note {
                margin-top: 0.6rem;
                padding-left: 0.2rem;
                color: var(--muted);
                font-size: 0.9rem;
                line-height: 1.5;
            }
            .hero-side-stack {
                display: flex;
                flex-direction: column;
                gap: 0.9rem;
            }
            .hero-side-card {
                background: linear-gradient(180deg, rgba(255,253,252,0.98), rgba(249,243,238,0.92));
                border: 1px solid rgba(201,124,109,0.12);
                border-radius: 22px;
                padding: 1rem;
                box-shadow: 0 14px 30px rgba(53, 43, 59, 0.06);
            }
            .shape-grid {
                display: grid;
                grid-template-columns: repeat(2, minmax(0, 1fr));
                gap: 0.55rem;
                margin-top: 0.7rem;
            }
            .shape-pill {
                background: linear-gradient(135deg, rgba(255,244,239,0.92), rgba(245,238,248,0.88));
                border: 1px solid rgba(201,124,109,0.12);
                border-radius: 16px;
                padding: 0.72rem 0.78rem;
                font-size: 0.9rem;
                font-weight: 650;
                color: var(--text);
                box-shadow: 0 8px 18px rgba(53, 43, 59, 0.03);
            }
            .shape-pill::before {
                content: "✦";
                color: var(--primary);
                margin-right: 0.35rem;
                font-size: 0.78rem;
            }
            .hero-feature-row {
                display: flex;
                flex-wrap: wrap;
                gap: 0.55rem;
                margin-top: 0.75rem;
            }
            .hero-feature {
                display: inline-flex;
                align-items: center;
                gap: 0.35rem;
                background: rgba(255,253,252,0.92);
                border: 1px solid rgba(201,124,109,0.12);
                border-radius: 999px;
                padding: 0.5rem 0.78rem;
                font-size: 0.88rem;
                font-weight: 700;
                color: var(--text);
            }
            .hero-feature::before {
                content: "♡";
                color: rgba(201,124,109,0.72);
                font-size: 0.8rem;
            }
            .hero-shapes-note {
                margin-top: 0.75rem;
                color: var(--muted);
                font-size: 0.9rem;
                line-height: 1.45;
            }
            .hero-cta-row {
                margin-top: 0.9rem;
            }
            .section-card,
            .feature-card,
            .match-card,
            .score-card,
            .safety-card,
            .editorial-card,
            .gallery-card,
            .floating-note {
                background:
                    linear-gradient(180deg, rgba(255,253,252,0.98), rgba(252,247,242,0.94)),
                    repeating-linear-gradient(
                        180deg,
                        rgba(255,255,255,0.02) 0px,
                        rgba(255,255,255,0.02) 1px,
                        rgba(0,0,0,0.0) 1px,
                        rgba(0,0,0,0.0) 12px
                    );
                border: 1px solid #EFE3DD;
                border-radius: 24px;
                box-shadow: 0 12px 30px rgba(53, 43, 59, 0.06);
            }
            .section-card,
            .score-card,
            .safety-card,
            .editorial-card,
            .gallery-card,
            .floating-note {
                padding: 1.3rem;
            }
            .editorial-card {
                background: linear-gradient(180deg, rgba(255,253,252,0.98), rgba(250,240,236,0.86));
                position: relative;
                overflow: hidden;
            }
            .editorial-card::after {
                content: "";
                position: absolute;
                width: 160px;
                height: 160px;
                right: -45px;
                top: -48px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(203,191,217,0.3), transparent 68%);
                pointer-events: none;
            }
            .editorial-card::before {
                content: "♡";
                position: absolute;
                left: 18px;
                top: 16px;
                color: rgba(201,124,109,0.16);
                font-size: 2rem;
                pointer-events: none;
            }
            .gallery-card {
                background: linear-gradient(180deg, rgba(255,253,252,0.98), rgba(249,243,238,0.9));
            }
            .floating-note {
                background: linear-gradient(135deg, rgba(255,250,247,0.96), rgba(248,241,250,0.88));
            }
            .feature-card {
                padding: 1.35rem;
                height: 100%;
                min-height: 320px;
                display: flex;
                flex-direction: column;
                background: linear-gradient(180deg, rgba(255,253,252,0.98), rgba(250,245,241,0.9));
                box-shadow: 0 18px 40px rgba(53, 43, 59, 0.06);
            }
            .feature-card h3 {
                min-height: 5.1rem;
                margin-bottom: 0.65rem;
            }
            .feature-card p {
                margin-top: 0;
            }
            .feature-icon {
                width: 42px;
                height: 42px;
                border-radius: 14px;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                background: linear-gradient(135deg, rgba(243,217,210,0.7), rgba(203,191,217,0.34));
                color: var(--primary);
                font-size: 1rem;
                margin-bottom: 0.9rem;
                box-shadow: 0 10px 20px rgba(53, 43, 59, 0.05);
            }
            [data-testid="stRadio"] {
                gap: 0.65rem;
                margin-bottom: 1rem;
            }
            [data-testid="stHorizontalBlock"] {
                gap: 1rem;
            }
            [data-testid="stRadio"] label {
                background: rgba(255, 253, 252, 0.96);
                border: 1px solid rgba(201,124,109,0.18);
                border-radius: 999px;
                color: var(--text) !important;
                font-weight: 700;
                padding: 0.88rem 1.05rem;
                box-shadow: 0 10px 22px rgba(53, 43, 59, 0.03);
            }
            [data-testid="stRadio"] label:has(input:checked) {
                background: linear-gradient(135deg, rgba(243,217,210,0.8), rgba(203,191,217,0.28));
                border-color: rgba(201,124,109,0.32);
                box-shadow: 0 14px 30px rgba(53, 43, 59, 0.06);
            }
            .score-card {
                background:
                    radial-gradient(circle at top right, rgba(203,191,217,0.24), transparent 30%),
                    linear-gradient(135deg, rgba(201,124,109,0.14), rgba(203,191,217,0.22));
                border-color: rgba(201,124,109,0.18);
                margin: 1rem 0 1.2rem;
                box-shadow: 0 20px 42px rgba(53, 43, 59, 0.07);
            }
            .score-hero {
                display: flex;
                align-items: center;
                gap: 1rem;
                margin-bottom: 0.9rem;
            }
            .score-ring {
                width: 86px;
                height: 86px;
                border-radius: 50%;
                background:
                    conic-gradient(var(--primary) 0deg 230deg, rgba(203,191,217,0.42) 230deg 360deg);
                display: grid;
                place-items: center;
                box-shadow: inset 0 0 0 8px rgba(255,253,252,0.8), 0 12px 24px rgba(53, 43, 59, 0.08);
                flex: 0 0 auto;
            }
            .score-ring::before {
                content: "Fit";
                width: 56px;
                height: 56px;
                border-radius: 50%;
                display: grid;
                place-items: center;
                background: rgba(255,253,252,0.96);
                color: var(--text);
                font-size: 0.88rem;
                font-weight: 800;
            }
            .gallery-meta {
                margin-top: 0.75rem;
                padding: 0.95rem 1rem;
                border-radius: 18px;
                background: linear-gradient(135deg, rgba(255,253,252,0.96), rgba(249,243,238,0.88));
                border: 1px solid rgba(201,124,109,0.12);
                box-shadow: 0 12px 26px rgba(53, 43, 59, 0.04);
            }
            .gallery-title {
                font-size: 1.02rem;
                font-weight: 760;
                margin-bottom: 0.2rem;
                color: var(--text);
            }
            .gallery-shell {
                margin-top: 0.35rem;
            }
            .gallery-shell .small-note {
                font-size: 0.9rem;
            }
            .dot-path {
                height: 24px;
                margin: 0.55rem 0 0.25rem;
                background-image: radial-gradient(rgba(201,124,109,0.32) 1.2px, transparent 1.2px);
                background-size: 14px 14px;
                background-repeat: repeat-x;
                background-position: left center;
                opacity: 0.9;
            }
            .dotted-path {
                position: relative;
                height: 26px;
                margin: 0.3rem 0 0.4rem;
            }
            .dotted-path::before {
                content: "";
                position: absolute;
                left: 0;
                right: 0;
                top: 50%;
                height: 2px;
                background-image: radial-gradient(rgba(201,124,109,0.34) 1.2px, transparent 1.2px);
                background-size: 14px 4px;
                background-repeat: repeat-x;
                transform: translateY(-50%);
            }
            .dotted-path::after {
                content: "♡";
                position: absolute;
                right: 14%;
                top: 50%;
                transform: translateY(-54%);
                color: rgba(201,124,109,0.52);
                font-size: 0.9rem;
                background: var(--bg);
                padding: 0 0.3rem;
            }
            .section-divider {
                height: 1px;
                background: rgba(53, 43, 59, 0.08);
                margin: 0.6rem 0 1rem;
            }
            .match-card {
                padding: 1.45rem;
                margin-bottom: 1rem;
                transition: transform 0.18s ease, box-shadow 0.18s ease;
                background:
                    linear-gradient(180deg, rgba(255,253,252,0.98), rgba(249,243,238,0.94));
            }
            .match-card:hover {
                transform: translateY(-2px);
                box-shadow: 0 22px 46px rgba(53, 43, 59, 0.1);
            }
            .match-top {
                display: flex;
                justify-content: space-between;
                align-items: flex-start;
                gap: 1rem;
                margin-bottom: 0.85rem;
            }
            .identity-row {
                display: flex;
                align-items: center;
                gap: 0.8rem;
            }
            .avatar {
                width: 54px;
                height: 54px;
                border-radius: 50%;
                background: linear-gradient(135deg, var(--primary), #d9a497);
                color: white;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                font-weight: 800;
                font-size: 1rem;
                box-shadow: 0 10px 22px rgba(201, 124, 109, 0.24);
            }
            .score-badge {
                min-width: 88px;
                height: 88px;
                border-radius: 999px;
                display: inline-flex;
                align-items: center;
                justify-content: center;
                text-align: center;
                background: radial-gradient(circle at top, rgba(255,255,255,0.96), rgba(243,217,210,0.76));
                border: 2px solid rgba(201, 124, 109, 0.2);
                color: var(--text);
                font-weight: 800;
                line-height: 1.1;
            }
            .score-tone {
                display: inline-block;
                border-radius: 999px;
                padding: 0.34rem 0.72rem;
                font-size: 0.82rem;
                font-weight: 800;
                margin-top: 0.45rem;
            }
            .score-tone.strong {
                background: rgba(126, 174, 128, 0.16);
                color: #4f7b51;
            }
            .score-tone.promising {
                background: rgba(201, 124, 109, 0.18);
                color: #9A5B4F;
            }
            .score-tone.gentle {
                background: rgba(203, 191, 217, 0.26);
                color: #6a5c7d;
            }
            .progress-shell {
                background: rgba(203, 191, 217, 0.22);
                border-radius: 999px;
                overflow: hidden;
                height: 10px;
                margin: 0.6rem 0 1rem;
            }
            .progress-fill {
                height: 100%;
                border-radius: 999px;
                background: linear-gradient(90deg, var(--primary), #d8a493);
            }
            .suggestion-box {
                background: linear-gradient(135deg, rgba(243,217,210,0.42), rgba(255,252,250,0.96));
                border: 1px solid rgba(201,124,109,0.12);
                border-left: 5px solid var(--primary);
                border-radius: 18px;
                padding: 1rem;
                margin-top: 0.8rem;
            }
            .match-meta {
                color: var(--muted);
                font-size: 0.92rem;
                margin-bottom: 0.7rem;
            }
            .match-about {
                margin-top: 0.9rem;
                padding-top: 0.85rem;
                border-top: 1px solid rgba(201,124,109,0.12);
            }
            .results-explainer {
                background: linear-gradient(135deg, rgba(255,253,252,0.98), rgba(243,217,210,0.24));
                border: 1px solid rgba(201,124,109,0.14);
                border-radius: 22px;
                padding: 1rem 1.1rem;
                margin-bottom: 1rem;
                box-shadow: 0 14px 30px rgba(53, 43, 59, 0.05);
            }
            .icon-wrap {
                width: 48px;
                height: 48px;
                border-radius: 14px;
                background: linear-gradient(135deg, rgba(201,124,109,0.18), rgba(203,191,217,0.35));
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 1.35rem;
                margin-bottom: 0.8rem;
            }
            .safety-grid {
                display: grid;
                grid-template-columns: repeat(2, minmax(0, 1fr));
                gap: 1rem;
            }
            [data-testid="stTextInputRootElement"] > div,
            [data-baseweb="select"] > div,
            [data-testid="stTextArea"] textarea {
                background: rgba(255,253,252,0.92) !important;
                border-color: rgba(201,124,109,0.16) !important;
                border-radius: 18px !important;
                box-shadow: 0 10px 24px rgba(53, 43, 59, 0.03);
            }
            [data-baseweb="select"] input,
            [data-baseweb="select"] div,
            [data-baseweb="select"] span {
                color: var(--text) !important;
            }
            [data-baseweb="select"] input::placeholder {
                color: rgba(110, 94, 106, 0.62) !important;
            }
            [data-testid="stMultiSelect"] [data-baseweb="tag"] {
                background: rgba(243,217,210,0.45) !important;
                border-radius: 999px !important;
                color: var(--text) !important;
                border: 1px solid rgba(201,124,109,0.16) !important;
            }
            [data-testid="stMultiSelect"] [data-baseweb="tag"] span,
            [data-testid="stMultiSelect"] [data-baseweb="tag"] div,
            [data-testid="stMultiSelect"] [data-baseweb="tag"] svg {
                color: var(--text) !important;
                fill: var(--text) !important;
            }
            [data-testid="stMultiSelect"] [data-baseweb="tag"] svg {
                opacity: 0.72;
            }
            [data-testid="stSliderTickBarMin"],
            [data-testid="stSliderTickBarMax"] {
                background: linear-gradient(90deg, rgba(201,124,109,0.28), rgba(203,191,217,0.28)) !important;
            }
            div[data-testid="stButton"] > button {
                border-radius: 999px;
                border: 1px solid rgba(201, 124, 109, 0.18);
                background: linear-gradient(135deg, var(--primary), #d49282);
                color: white;
                font-weight: 750;
                padding: 0.78rem 1.18rem;
                box-shadow: 0 16px 32px rgba(201, 124, 109, 0.22);
            }
            div[data-testid="stButton"] > button:hover,
            div[data-testid="stFormSubmitButton"] > button:hover {
                transform: translateY(-1px);
                box-shadow: 0 18px 34px rgba(201, 124, 109, 0.24);
            }
            div[data-testid="stFormSubmitButton"] > button {
                min-height: 3rem;
                border-radius: 18px;
                font-weight: 800;
                background: linear-gradient(135deg, var(--primary), #d49282);
                color: white;
                border: 1px solid rgba(201, 124, 109, 0.2);
                box-shadow: 0 16px 32px rgba(201, 124, 109, 0.22);
            }
            div[data-testid="stMetric"] {
                background: rgba(255, 253, 252, 0.88);
                border: 1px solid #EFE3DD;
                border-radius: 20px;
                padding: 0.95rem 1rem;
                box-shadow: 0 14px 30px rgba(53, 43, 59, 0.06);
            }
            .stImage img {
                max-width: 100%;
                height: auto;
                border-radius: 24px;
                box-shadow: 0 18px 42px rgba(53, 43, 59, 0.1);
            }
            .stMarkdown, .stText, .stCaption {
                overflow-wrap: anywhere;
            }
            @media (max-width: 768px) {
                .block-container {
                    padding-left: 0.95rem;
                    padding-right: 0.95rem;
                    padding-top: 0.2rem;
                    padding-bottom: 2.5rem;
                }
                .hero-title {
                    font-size: 2.05rem;
                    line-height: 0.96;
                }
                .hero-headline {
                    font-size: 1.08rem;
                    margin-top: 0.45rem;
                }
                .hero-subtitle,
                .small-note {
                    font-size: 0.94rem;
                    line-height: 1.5;
                }
                .shape-grid {
                    grid-template-columns: 1fr;
                }
                .feature-card,
                .match-card,
                .section-card,
                .score-card,
                .safety-card,
                .editorial-card,
                .gallery-card,
                .floating-note {
                    padding: 0.95rem;
                    border-radius: 20px;
                }
                .feature-card {
                    min-height: auto;
                }
                .feature-card h3 {
                    min-height: auto;
                }
                .score-hero {
                    align-items: flex-start;
                    flex-direction: column;
                }
                .score-ring {
                    width: 74px;
                    height: 74px;
                }
                .score-ring::before {
                    width: 48px;
                    height: 48px;
                    font-size: 0.8rem;
                }
                .top-brand {
                    align-items: flex-start;
                    flex-direction: column;
                }
                .story-block::before {
                    display: none;
                }
                .stColumn {
                    min-width: 0;
                }
                [data-testid="stHorizontalBlock"] {
                    flex-direction: column;
                }
                [data-testid="stHorizontalBlock"] > div {
                    min-width: 100% !important;
                    width: 100% !important;
                }
                [data-testid="stRadio"] {
                    gap: 0.5rem;
                }
                [data-testid="stRadio"] > div {
                    flex-direction: column;
                    align-items: stretch;
                }
                [data-testid="stRadio"] label {
                    width: 100%;
                    justify-content: center;
                    padding: 0.8rem 0.95rem;
                }
                .safety-grid {
                    grid-template-columns: 1fr;
                }
                .match-top {
                    flex-direction: column;
                    gap: 0.8rem;
                }
                .identity-row {
                    align-items: flex-start;
                }
                .score-badge {
                    min-width: 76px;
                    height: 76px;
                }
                .match-card {
                    padding: 1rem;
                }
                .match-meta,
                .gallery-title {
                    font-size: 0.94rem;
                }
                .stImage img {
                    width: 100%;
                    max-height: 220px;
                    object-fit: cover;
                }
                div[data-testid="stButton"] > button,
                div[data-testid="stFormSubmitButton"] > button {
                    width: 100%;
                    min-height: 3rem;
                }
                .top-divider,
                .section-transition {
                    margin-top: 0.4rem;
                    margin-bottom: 0.75rem;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_section_image(path: Path, caption: str | None = None) -> None:
    st.image(str(path), use_container_width=True)
    if caption:
        st.markdown(f'<div class="small-note" style="margin-top:0.55rem;">{caption}</div>', unsafe_allow_html=True)


def render_gallery_card(path: Path, title: str, description: str) -> None:
    render_section_image(path)
    st.markdown(
        f"""
        <div class="gallery-meta">
            <div class="gallery-title">{title}</div>
            <div class="small-note">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_wordmark() -> None:
    st.markdown(
        """
        <div class="top-brand">
            <div class="wordmark">
                <div class="wordmark-mark"><span>♡✦</span></div>
                <div class="wordmark-text">
                    <div class="wordmark-name">Kindred</div>
                    <div class="wordmark-tag">boundary-first connection</div>
                </div>
            </div>
            <div class="small-note">Local prototype • synthetic demo data • no external APIs</div>
        </div>
        <div class="top-divider"></div>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    render_wordmark()
    left, right = st.columns([1.05, 0.95], gap="large")
    with left:
        st.markdown(
            """
            <div class="hero-panel">
            <div class="section-kicker">For ace-spectrum connection</div>
            <span class="eyebrow">Boundary-first connection prototype</span>
            <h1 class="hero-title">Kindred</h1>
            <div class="hero-headline">Connection without pressure</div>
            <p class="hero-subtitle">
                A boundary-first matching prototype for ace-spectrum friendship, dating,
                queerplatonic partnership, and community.
            </p>
            <div class="hero-callout story">
                <div class="hero-callout-label">Why Kindred exists</div>
                <div>Most connection apps are designed around quick attraction and fast escalation. Kindred explores something different: a calmer, boundary-first approach where compatibility grows through emotional pace, communication style, shared intent, and comfort.</div>
            </div>
            <div class="chip-row">
                <span class="kindred-chip">Explainable matching</span>
                <span class="kindred-chip">Synthetic profiles only</span>
                <span class="kindred-chip">Local-only demo</span>
            </div>
            <p class="hero-caption">Synthetic demo profiles only. No real user storage.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        cta1, cta2 = st.columns(2)
        with cta1:
            if st.button("Build your profile", type="primary", use_container_width=True):
                st.session_state["current_page"] = "💛 Build Profile"
                st.rerun()
        with cta2:
            if st.button("See how matching works", use_container_width=True):
                st.session_state["show_matching_explainer"] = True
                st.session_state["current_page"] = "🏠 Overview"
                st.rerun()
    with right:
        if HERO_IMAGE.exists():
            render_section_image(HERO_IMAGE)
            st.markdown(
                '<div class="hero-image-note">A soft local illustration anchors the concept in warmth, inclusivity, and a calm boundary-first atmosphere.</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div class="hero-side-card">
                    <h3 style="margin-top:0;">Designed for clarity</h3>
                    <p class="small-note">Kindred keeps goals, boundaries, and pacing visible so connection starts from shared understanding.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown(
            """
            <div class="hero-side-card">
                <div class="section-kicker" style="margin-bottom:0.35rem;">What shapes a match</div>
                <div class="shape-grid">
                    <div class="shape-pill">Connection goals</div>
                    <div class="shape-pill">Boundaries</div>
                    <div class="shape-pill">Emotional pace</div>
                    <div class="shape-pill">Communication style</div>
                    <div class="shape-pill">Affection comfort</div>
                    <div class="shape-pill">Shared interests</div>
                </div>
                <div class="hero-shapes-note">Kindred does not just suggest a match. It makes compatibility legible.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown('<div class="top-divider" style="margin-top:1rem;"></div>', unsafe_allow_html=True)


def render_navigation() -> str:
    pages = ["🏠 Overview", "💛 Build Profile", "🔒 Safety & Privacy"]
    current = st.session_state.get("current_page", pages[0])
    page = st.radio(
        "Navigate",
        pages,
        index=pages.index(current) if current in pages else 0,
        label_visibility="collapsed",
        horizontal=True,
    )
    st.session_state["current_page"] = page
    return page


def render_overview() -> None:
    st.markdown('<div class="story-block">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">How it works</h2>', unsafe_allow_html=True)
    cards = st.columns(3, gap="large")
    items = [
        ("♡", "Step 1", "Choose your connection goals", "Start with the kind of connection you want to build."),
        ("✦", "Step 2", "Set boundaries and comfort levels", "Define pace, affection comfort, and the boundaries that matter."),
        ("☼", "Step 3", "See explainable compatibility matches", "Get a shortlist with reasons, overlap, and a gentle opener."),
    ]
    for column, (icon, step, title, body) in zip(cards, items):
        with column:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-icon">{icon}</div>
                    <div class="eyebrow" style="margin-bottom:0.8rem;">{step}</div>
                    <h3 style="margin-top:0;">{title}</h3>
                    <div class="dotted-path"></div>
                    <p class="small-note">{body}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="section-transition"></div>', unsafe_allow_html=True)
    st.markdown('<div class="story-block">', unsafe_allow_html=True)
    score_left, score_right = st.columns([0.95, 1.05], gap="large")
    with score_left:
        st.markdown(
            """
            <div class="score-card">
                <div class="section-kicker">Signature feature</div>
                <div class="score-hero">
                    <div class="score-ring"></div>
                    <div>
                        <h3 style="margin:0;">Boundary Compatibility Score</h3>
                        <div class="small-note">The core matching idea behind Kindred</div>
                    </div>
                </div>
                <p>
                    Matching is based on connection goals, boundaries, emotional pace,
                    communication style, affection comfort, and shared interests.
                </p>
                <div class="dot-path"></div>
                <p class="small-note">
                    The strongest matches rise because they align on intent and respect for boundaries first,
                    not because they imply pressure or speed.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with score_right:
        if MATCH_IMAGE.exists():
            render_section_image(
                MATCH_IMAGE,
                "Explainable matching makes the scoring feel transparent instead of mysterious.",
            )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<h2 class="section-title">Why this feels useful</h2>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="section-card">
            <p>
                Most connection apps optimize for ambiguity and escalation. Kindred demonstrates a clearer alternative:
                compatibility that is easy to understand, boundary-forward, and practical for ace-spectrum users.
            </p>
            <p class="small-note">
                The app is local-only, uses synthetic data, and stays stable without external services or API keys.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-transition"></div>', unsafe_allow_html=True)
    st.markdown('<div class="story-block">', unsafe_allow_html=True)
    editorial_left, editorial_right = st.columns([0.9, 1.1], gap="large")
    with editorial_left:
        st.markdown(
            """
            <div class="editorial-card">
                <div class="section-kicker">What connection can feel like</div>
                <h2 class="editorial-headline">Gentle, intentional, and a little bit dreamy.</h2>
                <p>
                    Kindred is built around the idea that connection can be warm without being rushed,
                    affectionate without assumptions, and clear without losing softness.
                </p>
                <p class="small-note">
                    The product language centers emotional safety, companionship, and space for different kinds of intimacy.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with editorial_right:
        if ROMANTIC_IMAGE.exists():
            render_section_image(
                ROMANTIC_IMAGE,
                "A softer editorial moment that frames the app as lifestyle-forward, not dashboard-first.",
            )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<h2 class="section-title">Connection can look different</h2>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="floating-note gallery-shell" style="margin-bottom:1rem;">
            <div class="section-kicker">Different rhythms</div>
            <p style="margin:0;">
                Kindred is designed for many kinds of connection, across identities, genders, and relationship styles.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    gallery_rows = [
        (
            ROMANTIC_IMAGE,
            "Cozy conversation",
            "A gentle romantic moment that keeps the tone soft, calm, and emotionally present.",
        ),
        (
            QUEER_ROMANTIC_IMAGE,
            "Queer connection",
            "Intimacy can be affirming, playful, and clearly grounded across genders and identities.",
        ),
        (
            TENNIS_IMAGE,
            "Shared activity",
            "Companionship can also show up through motion, routine, and a little light competition.",
        ),
        (
            PICNIC_IMAGE,
            "Low-pressure date",
            "Low-pressure dates can begin with warmth, conversation, and unhurried shared time.",
        ),
        (
            QUEER_PICNIC_IMAGE,
            "Playful chemistry",
            "Some matches feel easy right away: relaxed, inclusive, and open to whatever form connection takes.",
        ),
    ]
    visible_items = [item for item in gallery_rows if item[0].exists()]
    for start in range(0, len(visible_items), 3):
        columns = st.columns(3, gap="large")
        for column, item in zip(columns, visible_items[start : start + 3]):
            with column:
                render_gallery_card(*item)


def render_matching_explainer() -> None:
    if not st.session_state.get("show_matching_explainer"):
        return
    with st.expander("How the Boundary Compatibility Score works", expanded=True):
        st.write(
            "Kindred weights connection goals and shared boundaries most heavily, then adds smaller boosts "
            "for emotional pace, affection comfort, communication fit, romantic orientation, and shared interests."
        )
    st.session_state["show_matching_explainer"] = False


def init_build_state() -> None:
    defaults = {
        "build_step": "1. Profile",
        "profile_name": "",
        "profile_connection_goal": CONNECTION_GOALS[0],
        "profile_romantic_orientation": ROMANTIC_ORIENTATIONS[0],
        "profile_about": "",
        "pref_emotional_pace": "slow",
        "pref_affection_comfort": "open to discussion",
        "pref_boundaries": ["no pressure", "friendship first", "no sexual expectations"],
        "pref_communication_style": ["texting often", "slow replies okay"],
        "pref_interests": ["books", "cafes", "movies"],
        "generated_profile": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def sync_build_step_from_widget() -> None:
    st.session_state["build_step"] = st.session_state["build_step_selector"]


def set_build_step(step: str) -> None:
    st.session_state["build_step"] = step
    if "build_step_selector" in st.session_state:
        del st.session_state["build_step_selector"]


def render_profile_step_navigation() -> str:
    steps = ["1. Profile", "2. Preferences", "3. Matches"]
    current = st.session_state.get("build_step", steps[0])
    if "build_step_selector" not in st.session_state:
        st.session_state["build_step_selector"] = current
    step = st.radio(
        "Build steps",
        steps,
        horizontal=True,
        key="build_step_selector",
        label_visibility="collapsed",
        on_change=sync_build_step_from_widget,
    )
    st.session_state["build_step"] = step
    return step


def render_profile_builder() -> None:
    init_build_state()
    header_left, header_right = st.columns([1.03, 0.97], gap="large")
    with header_left:
        st.markdown("### Build your demo profile")
        st.caption("Complete the profile, set your preferences, and preview your top explainable matches.")
        active_step = render_profile_step_navigation()
    with header_right:
        if MATCH_IMAGE.exists() and active_step != "3. Matches":
            render_section_image(
                MATCH_IMAGE,
                "A preview of how match explanations feel once your profile is set.",
            )
    render_matching_explainer()
    if active_step == "1. Profile":
        render_profile_identity_step()
    elif active_step == "2. Preferences":
        render_profile_preferences_step()
    else:
        render_profile_matches_step()


def render_profile_identity_step() -> None:
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("#### Relationship Intent")
        st.caption("Choose your goal and orientation so the app starts from shared relational intent.")
        st.text_input("Display name", placeholder="Taylor", key="profile_name")
        st.selectbox("Connection goal", CONNECTION_GOALS, key="profile_connection_goal")
        st.selectbox(
            "Romantic orientation",
            ROMANTIC_ORIENTATIONS,
            key="profile_romantic_orientation",
        )
    with right:
        st.markdown("#### Ideal Connection")
        st.caption("Add a few lines about the dynamic that feels grounded, affirming, and low-pressure.")
        st.text_area(
            "A few lines about your ideal connection",
            placeholder="I like steady connection, clear expectations, and low-pressure first conversations.",
            height=220,
            key="profile_about",
        )

    action_left, action_right = st.columns([0.3, 0.7], gap="large")
    with action_left:
        if st.button("Continue to preferences", type="primary", use_container_width=True):
            set_build_step("2. Preferences")
            st.rerun()
    with action_right:
        st.markdown(
            '<div class="small-note" style="padding-top:0.55rem;">Step 1 captures identity and relationship intent before comfort preferences.</div>',
            unsafe_allow_html=True,
        )


def render_profile_preferences_step() -> None:
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("#### Comfort & Boundaries")
        st.caption("Set your pace, affection comfort, and the non-negotiables that shape a safe connection.")
        st.select_slider("Emotional pace", EMOTIONAL_PACE, key="pref_emotional_pace")
        st.select_slider("Affection comfort", AFFECTION_COMFORT, key="pref_affection_comfort")
        st.multiselect("Boundaries", BOUNDARIES, key="pref_boundaries")
    with right:
        st.markdown("#### Communication Style")
        st.caption("Choose the rhythms and formats that make connection easier to sustain.")
        st.multiselect("Communication style", COMMUNICATION_STYLES, key="pref_communication_style")
        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        st.markdown("#### Interests")
        st.caption("Shared interests give the algorithm a human starting point for conversation.")
        st.multiselect("Interests", INTERESTS, key="pref_interests")

    action_left, action_mid, action_right = st.columns([0.25, 0.35, 0.4], gap="large")
    with action_left:
        if st.button("Back to profile", use_container_width=True):
            set_build_step("1. Profile")
            st.rerun()
    with action_mid:
        if st.button("Find my demo matches", type="primary", use_container_width=True):
            profile = build_user_profile_from_state()
            if profile:
                st.session_state["generated_profile"] = profile
                set_build_step("3. Matches")
                st.rerun()
    with action_right:
        st.markdown(
            '<div class="small-note" style="padding-top:0.55rem;">Step 2 defines your boundaries, communication style, and shared-interest signals.</div>',
            unsafe_allow_html=True,
        )


def render_profile_matches_step() -> None:
    profile = st.session_state.get("generated_profile")
    if not profile:
        st.info("Generate matches from Step 2 to view your top compatibility results here.")
        action_left, action_right = st.columns([0.25, 0.75], gap="large")
        with action_left:
            if st.button("Go to preferences", type="primary", use_container_width=True):
                set_build_step("2. Preferences")
                st.rerun()
        with action_right:
            st.markdown(
                '<div class="small-note" style="padding-top:0.55rem;">You can still click the step navigation above to review Profile or Preferences first.</div>',
                unsafe_allow_html=True,
            )
        return

    render_matches(profile)


def build_user_profile_from_state() -> dict | None:
    communication_style = st.session_state.get("pref_communication_style", [])
    interests = st.session_state.get("pref_interests", [])
    boundaries = st.session_state.get("pref_boundaries", [])

    if not communication_style or not interests or not boundaries:
        st.error("Select at least one communication style, interest, and boundary to generate matches.")
        return None

    return build_user_profile(
        name=st.session_state.get("profile_name", ""),
        connection_goal=st.session_state.get("profile_connection_goal", CONNECTION_GOALS[0]),
        romantic_orientation=st.session_state.get(
            "profile_romantic_orientation", ROMANTIC_ORIENTATIONS[0]
        ),
        emotional_pace=st.session_state.get("pref_emotional_pace", "slow"),
        affection_comfort=st.session_state.get("pref_affection_comfort", "open to discussion"),
        communication_style=communication_style,
        interests=interests,
        boundaries=boundaries,
        about=st.session_state.get("profile_about", ""),
    )


def render_matches(user_profile: dict) -> None:
    profiles = load_profiles("demo_profiles.csv")
    matches = find_top_matches(user_profile, profiles, top_n=3)

    st.markdown("### Top matches")
    st.markdown(
        """
        <div class="results-explainer">
            <strong>Kindred does not just show who matched. It explains why.</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )
    intro_left, intro_right = st.columns([1.02, 0.98], gap="large")
    with intro_left:
        st.markdown(
            """
            <div class="section-card">
                <h3 style="margin-top:0;">Your Boundary Compatibility Score in action</h3>
                <p class="small-note">
                    These top matches rose because they align on relational intent, boundary comfort,
                    pacing, and conversation fit before anything else.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with intro_right:
        if MATCH_IMAGE.exists():
            render_section_image(MATCH_IMAGE, "Synthetic matches surfaced through local, deterministic scoring.")

    metric_cols = st.columns(3, gap="large")
    for column, match in zip(metric_cols, matches):
        with column:
            st.metric(match.name, f"{match.score}%", "compatibility")

    for match in matches:
        tone_label, tone_class = _match_tone(match.score)
        shared_interests = (
            "".join(_chip_html(item) for item in match.shared_interests)
            if match.shared_interests
            else _chip_html("complementary interests")
        )
        boundary_alignment = (
            "".join(_chip_html(item) for item in match.boundary_alignment)
            if match.boundary_alignment
            else _chip_html("low-pressure alignment")
        )
        st.markdown(
            f"""
            <div class="match-card">
                <div class="match-top">
                    <div class="identity-row">
                        <div class="avatar">{_initials(match.name)}</div>
                        <div>
                            <div style="font-size:1.2rem; font-weight:800;">{match.name}</div>
                            <div class="small-note">{match.profile['connection_goal'].title()} • {match.profile['romantic_orientation']}</div>
                            <span class="score-tone {tone_class}">{tone_label}</span>
                        </div>
                    </div>
                    <div class="score-badge">{match.score}%<br><span style="font-size:0.72rem; font-weight:700;">fit</span></div>
                </div>
                <div class="progress-shell">
                    <div class="progress-fill" style="width:{match.score}%;"></div>
                </div>
                <div class="match-meta">Shared intent, boundaries, pacing, and communication all contribute to this fit.</div>
                <p><strong>Why you matched:</strong> {match.why_matched}</p>
                <p><strong>Shared interests</strong></p>
                <div class="pill-row">{shared_interests}</div>
                <p style="margin-top:0.9rem;"><strong>Boundary alignment</strong></p>
                <div class="pill-row">{boundary_alignment}</div>
                <div class="suggestion-box">
                    <strong>Suggested first message</strong>
                    <div style="margin-top:0.4rem;">{match.first_message}</div>
                </div>
                <div class="match-about">
                    <strong>About them</strong>
                    <div class="small-note" style="margin-top:0.35rem;">{match.profile['about']}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_safety() -> None:
    left, right = st.columns([1.03, 0.97], gap="large")
    with left:
        st.markdown('<h2 class="section-title">Safety & Privacy</h2>', unsafe_allow_html=True)
        st.markdown(
            """
            <div class="editorial-card">
                <div class="section-kicker">Boundary-first trust</div>
                <p>
                    Kindred uses synthetic demo profiles only. No real sensitive identity data is stored,
                    shared, or sent to external services.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        if SAFETY_IMAGE.exists():
            render_section_image(SAFETY_IMAGE, "Safety stays visible as a product principle, not just a policy note.")

    st.markdown(
        """
        <div class="safety-grid">
            <div class="safety-card">
                <div class="icon-wrap">🤝</div>
                <h3 style="margin-top:0;">Consent-first</h3>
                <p class="small-note">Connection is opt-in, visible boundaries matter, and pace is discussed rather than assumed.</p>
            </div>
            <div class="safety-card">
                <div class="icon-wrap">🔒</div>
                <h3 style="margin-top:0;">Privacy-aware</h3>
                <p class="small-note">The prototype is local-only and keeps control over disclosure with the user.</p>
            </div>
            <div class="safety-card">
                <div class="icon-wrap">☕</div>
                <h3 style="margin-top:0;">Public first meetups</h3>
                <p class="small-note">Early conversations and first meetups should happen in public, low-pressure spaces when possible.</p>
            </div>
            <div class="safety-card">
                <div class="icon-wrap">🌿</div>
                <h3 style="margin-top:0;">No outing users</h3>
                <p class="small-note">Kindred should never expose or infer ace-spectrum identity without explicit consent.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _initials(name: str) -> str:
    parts = [part for part in name.split() if part]
    if not parts:
        return "K"
    return "".join(part[0].upper() for part in parts[:2])


def _chip_html(label: str) -> str:
    return f'<span class="pill">{label}</span>'


def _match_tone(score: int) -> tuple[str, str]:
    if score >= 80:
        return "Strong match", "strong"
    if score >= 60:
        return "Promising match", "promising"
    return "Explore gently", "gentle"


def main() -> None:
    inject_styles()
    render_header()
    page = render_navigation()

    if page == "🏠 Overview":
        render_overview()
    elif page == "💛 Build Profile":
        render_profile_builder()
    else:
        render_safety()


if __name__ == "__main__":
    main()
