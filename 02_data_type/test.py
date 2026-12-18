state = {
    "decisions": [
        {"action": "search", "source": "tickets"},
        {"action": "search", "source": "deploy"}
    ]
}

log = {"action": "finish"}

update = {
    "decisions": [*state["decisions"], log]
}

print(update)