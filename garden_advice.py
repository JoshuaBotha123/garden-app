"""Garden advice app.

Asks the user for the season and the type of plant, then gives gardening
tips and recommends plants that grow well in that season.
"""

# Advice is stored in dictionaries, so new seasons and plants can be
# added in one place without writing more if/elif statements.
SEASON_ADVICE = {
    "summer": "Water your plants regularly and provide some shade.",
    "winter": "Protect your plants from frost with covers.",
    "spring": "Prepare your soil and start planting new seedlings.",
    "autumn": "Clear fallen leaves and plant spring-flowering bulbs.",
}

PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
    "herb": "Pick leaves often to keep the plant bushy.",
    "succulent": "Water sparingly and give it plenty of sun.",
}

# Plants that grow well in each season.
SEASON_RECOMMENDATIONS = {
    "summer": ["sunflowers", "tomatoes", "basil"],
    "winter": ["pansies", "spinach", "garlic"],
    "spring": ["daisies", "lettuce", "peas"],
    "autumn": ["chrysanthemums", "carrots", "kale"],
}


def get_season_advice(season):
    """Return the advice for a season, or a default message."""
    return SEASON_ADVICE.get(season, "No advice for this season.")


def get_plant_advice(plant_type):
    """Return the advice for a type of plant, or a default message."""
    return PLANT_ADVICE.get(plant_type, "No advice for this type of plant.")


def recommend_plants(season):
    """Return a sentence recommending plants for the season."""
    plants = SEASON_RECOMMENDATIONS.get(season)
    if not plants:
        return "No plant recommendations for this season."
    return "Good plants to grow in " + season + ": " + ", ".join(plants) + "."


def build_advice(season, plant_type):
    """Combine the season advice, plant advice and recommendations."""
    return "\n".join([
        get_season_advice(season),
        get_plant_advice(plant_type),
        recommend_plants(season),
    ])


def ask(prompt, options):
    """Ask the user a question and return a cleaned-up answer.

    The answer is lower-cased and trimmed so "Summer " matches "summer".
    The valid options are shown to help the user.
    """
    return input(prompt + " (" + "/".join(options) + "): ").strip().lower()


def main():
    """Ask for the season and plant type, then print the advice."""
    season = ask("Which season is it?", SEASON_ADVICE)
    plant_type = ask("What type of plant are you growing?", PLANT_ADVICE)
    print()
    print(build_advice(season, plant_type))


if __name__ == "__main__":
    main()
