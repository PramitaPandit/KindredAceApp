from __future__ import annotations

import csv
from dataclasses import dataclass
from typing import Dict, List, Tuple


HIGH_PRIORITY_BOUNDARIES = {
    "no pressure",
    "friendship first",
    "public first meetups",
    "no sexual expectations",
    "privacy-focused",
}

PACE_MAP = {"slow": 0, "moderate": 1, "open to faster connection": 2}
AFFECTION_MAP = {
    "none": 0,
    "hand-holding": 1,
    "cuddling": 2,
    "kissing": 3,
    "open to discussion": 2,
}


@dataclass
class MatchResult:
    name: str
    score: int
    why_matched: str
    shared_interests: List[str]
    boundary_alignment: List[str]
    first_message: str
    profile: Dict[str, object]


def load_profiles(csv_path: str) -> List[Dict[str, object]]:
    profiles: List[Dict[str, object]] = []
    with open(csv_path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            row["interests"] = _split_pipe_values(row.get("interests"))
            row["boundaries"] = _split_pipe_values(row.get("boundaries"))
            profiles.append(dict(row))
    return profiles


def build_user_profile(
    name: str,
    connection_goal: str,
    romantic_orientation: str,
    emotional_pace: str,
    affection_comfort: str,
    communication_style: List[str],
    interests: List[str],
    boundaries: List[str],
    about: str,
) -> Dict[str, object]:
    return {
        "name": name.strip() or "You",
        "connection_goal": connection_goal,
        "romantic_orientation": romantic_orientation,
        "emotional_pace": emotional_pace,
        "affection_comfort": affection_comfort,
        "communication_style": communication_style,
        "interests": interests,
        "boundaries": boundaries,
        "about": about.strip(),
    }


def find_top_matches(
    user_profile: Dict[str, object], profiles: List[Dict[str, object]], top_n: int = 3
) -> List[MatchResult]:
    matches: List[MatchResult] = []

    for candidate in profiles:
        score, reasons, shared_interests, boundary_alignment = _score_match(
            user_profile, candidate
        )
        matches.append(
            MatchResult(
                name=str(candidate["name"]),
                score=score,
                why_matched=" ".join(reasons[:3]),
                shared_interests=shared_interests,
                boundary_alignment=boundary_alignment,
                first_message=_build_first_message(
                    user_profile=user_profile,
                    candidate=candidate,
                    shared_interests=shared_interests,
                ),
                profile=candidate,
            )
        )

    return sorted(matches, key=lambda item: item.score, reverse=True)[:top_n]


def _score_match(
    user_profile: Dict[str, object], candidate: Dict[str, object]
) -> Tuple[int, List[str], List[str], List[str]]:
    user_interests = set(user_profile["interests"])
    candidate_interests = set(candidate["interests"])
    user_boundaries = set(user_profile["boundaries"])
    candidate_boundaries = set(candidate["boundaries"])
    user_communication = set(user_profile["communication_style"])
    candidate_communication = set(_split_pipe_values(candidate["communication_style"]))

    score = 0.0
    reasons: List[str] = []

    goal_score = 25 if user_profile["connection_goal"] == candidate["connection_goal"] else 8
    score += goal_score
    if goal_score == 25:
        reasons.append(
            f"You both want {candidate['connection_goal']} and are starting from the same intention."
        )
    else:
        reasons.append(
            f"Your goals are adjacent, with their profile centered on {candidate['connection_goal']}."
        )

    shared_boundaries = sorted(user_boundaries & candidate_boundaries)
    high_priority_overlap = len(set(shared_boundaries) & HIGH_PRIORITY_BOUNDARIES)
    boundary_score = min(35, high_priority_overlap * 10 + max(0, len(shared_boundaries) - high_priority_overlap) * 5)
    score += boundary_score
    if shared_boundaries:
        reasons.append(
            f"Boundary alignment is strong around {', '.join(shared_boundaries[:3])}."
        )
    else:
        reasons.append("Their profile still signals a low-pressure approach, but with fewer exact boundary overlaps.")

    shared_interests = sorted(user_interests & candidate_interests)
    interest_score = min(15, len(shared_interests) * 4)
    score += interest_score
    if shared_interests:
        reasons.append(f"You share interests like {', '.join(shared_interests[:3])}.")

    pace_gap = abs(PACE_MAP[user_profile["emotional_pace"]] - PACE_MAP[candidate["emotional_pace"]])
    pace_score = {0: 10, 1: 6, 2: 2}[pace_gap]
    score += pace_score
    reasons.append(f"Your emotional pace match is {candidate['emotional_pace']}.")

    affection_gap = abs(
        AFFECTION_MAP[user_profile["affection_comfort"]]
        - AFFECTION_MAP[candidate["affection_comfort"]]
    )
    affection_score = {0: 8, 1: 5, 2: 2, 3: 0}.get(affection_gap, 0)
    score += affection_score

    communication_overlap = user_communication & candidate_communication
    communication_score = min(7, len(communication_overlap) * 3)
    score += communication_score
    if communication_overlap:
        reasons.append(
            f"Your communication preferences overlap on {', '.join(sorted(communication_overlap)[:2])}."
        )

    if user_profile["romantic_orientation"] == candidate["romantic_orientation"]:
        score += 5
        reasons.append(
            f"You both describe your romantic orientation as {candidate['romantic_orientation']}."
        )
    elif "questioning" in {
        str(user_profile["romantic_orientation"]),
        str(candidate["romantic_orientation"]),
    }:
        score += 3

    final_score = max(0, min(100, round(score)))
    return final_score, reasons, shared_interests, shared_boundaries


def _build_first_message(
    user_profile: Dict[str, object],
    candidate: Dict[str, object],
    shared_interests: List[str],
) -> str:
    opening = (
        f"Hi {candidate['name']}, I liked how clear you were about wanting "
        f"{candidate['connection_goal']} without pressure."
    )
    if shared_interests:
        return (
            f"{opening} I also noticed we both enjoy {shared_interests[0]}. "
            "Would you be open to a low-key chat and see if the vibe feels good?"
        )
    return (
        f"{opening} Your approach to connection feels thoughtful. "
        "Would you be open to a gentle intro conversation?"
    )


def _split_pipe_values(value: object) -> List[str]:
    if isinstance(value, list):
        return value
    if value is None:
        return []
    text = str(value).strip()
    if not text:
        return []
    return [item.strip() for item in text.split("|") if item.strip()]
