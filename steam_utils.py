import os
import requests
import pandas as pd
import re
import time
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("STEAM_API_KEY")

PCT_URL = "https://api.steampowered.com/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v2/"
SCHEMA_URL = "https://api.steampowered.com/ISteamUserStats/GetSchemaForGame/v2/"


def get_achievements(app_id):
    """Fetch and combine achievement percentages and metadata for one Steam game."""

    # 1. Fetch global completion percentages. This endpoint does not need the API key.
    pcts = requests.get(PCT_URL, params={"gameid": app_id}).json()
    pcts = pd.DataFrame(pcts["achievementpercentages"]["achievements"])

    # Convert strings such as "12.34" to numeric values for sorting and filtering.
    pcts["percent"] = pcts["percent"].astype(float)

    # 2. Fetch names, descriptions, and the hidden flag. This endpoint needs the API key.
    schema = requests.get(SCHEMA_URL, params={"key": KEY, "appid": app_id}).json()
    names = pd.DataFrame(schema["game"]["availableGameStats"]["achievements"])

    # Reindex keeps a predictable set of columns even if Steam omits an optional field.
    names = names.reindex(columns=["name", "displayName", "description", "hidden"])

    # 3. Join the two tables and sort by the percentage of players who unlocked the achievement.
    df = pcts.merge(names, on="name").sort_values("percent", ascending=False)

    # Retain the game ID so results can later be traced back to their source game.
    df["app_id"] = app_id
    return df


def show(app_id, n=30):
    """Display the first n achievements for a Steam app in a compact table."""
    d = get_achievements(app_id)

    # Show only columns that are useful for visually identifying story achievements.
    return d[["name", "displayName", "description", "hidden", "percent"]].head(n)


ENDING_WORDS = r"finish the game|complete the game|main story|main storyline|complete the story|beat the game|final chapter|epilogue|credits"


def guess_story_end(df):
    """Guess the story-ending achievement by searching names and descriptions."""

    # Join the display name and description, fill missing text with an empty string,
    # and lowercase everything so matching does not depend on capitalization.
    text = (df["displayName"].fillna("") + " " + df["description"].fillna("")).str.lower()

    # Keep only rows whose combined text contains at least one ending keyword.
    matches = df[text.str.contains(ENDING_WORDS, regex=True)]

    if len(matches) == 0:
        # No matching achievement means the rule is unsure and needs a human label.
        return None

    # Data is sorted by percentage, so the first match is the most commonly unlocked one.
    return matches.iloc[0]["name"]
