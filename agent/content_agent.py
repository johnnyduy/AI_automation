from tools.search_tool import search
from core.writer import generate_outline, write_article

def run_agent(topic):
    ideas = search(topic)
    outline = generate_outline(topic, ideas)
    article = write_article(topic, ideas)

    return {
        "topic": topic,
        "ideas": ideas,
        "outline": outline,
        "article": article
    }