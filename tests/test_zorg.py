import zorg

def test_ideas_have_required_fields():
    ideas = zorg.load_ideas()
    assert ideas
    assert all({"id", "title", "hook", "body"} <= set(i) for i in ideas)

def test_script_starts_with_hook():
    idea = zorg.load_ideas()[0]
    assert zorg.script_editor(idea).startswith(idea["hook"])
