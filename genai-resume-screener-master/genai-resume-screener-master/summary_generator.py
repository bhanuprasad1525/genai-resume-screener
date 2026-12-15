def generate_summary(match):
    summary = f"**Filename:** {match['filename']}\n"
    summary += f"**Match Percentage:** {match['match_percent']}%\n"
    return summary
