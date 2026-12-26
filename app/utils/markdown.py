<<<<<<< HEAD
import markdown as md


def render_markdown(text: str) -> str:
    """
    Превращает Markdown-текст в HTML.
    """
    return md.markdown(
        text,
        extensions=["extra", "nl2br", "sane_lists"],
=======
import markdown as md


def render_markdown(text: str) -> str:
    """
    Превращает Markdown-текст в HTML.
    """
    return md.markdown(
        text,
        extensions=["extra", "nl2br", "sane_lists"],
>>>>>>> 45005c0859b7d75d46a75790334d5fe203a875dc
    )