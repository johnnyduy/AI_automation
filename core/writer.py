def generate_outline(topic, ideas):
    outline = f"Tiêu đề: {topic}\n\n"
    for i, idea in enumerate(ideas, 1):
        outline += f"{i}. {idea}\n"
    return outline


def write_article(topic, ideas):
    content = f"{topic}\n\n"
    for idea in ideas:
        content += f"- {idea}\n"
    return content