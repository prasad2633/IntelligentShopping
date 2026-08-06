from collections import Counter


def analyze_user(events):

    profile = {
        "session_id": None,
        "visited_sections": [],
        "buttons_clicked": [],
        "scroll_depth": "0%",
        "mouse_moves": 0,
        "rage_clicks": 0,
        "time_spent_ms": 0
    }

    section_counter = Counter()

    button_counter = Counter()

    scroll = 0

    for e in events:

        profile["session_id"] = e.session_id

        if e.event == "section_view":

            section_counter[e.target] += 1

        elif e.event == "click":

            button_counter[e.target] += 1

        elif e.event == "scroll_depth":

            try:

                depth = int(str(e.target).replace("%",""))

                scroll = max(scroll, depth)

            except:

                pass

        elif e.event == "mouse_move":

            profile["mouse_moves"] += 1

        elif e.event == "rage_click":

            profile["rage_clicks"] += 1

        elif e.event == "time_spent":

            try:

                profile["time_spent_ms"] = max(
                    profile["time_spent_ms"],
                    float(e.value)
                )

            except:

                pass

    profile["visited_sections"] = list(section_counter.keys())

    profile["buttons_clicked"] = list(button_counter.keys())

    profile["scroll_depth"] = f"{scroll}%"

    return profile
