from collections import Counter


def analyze(events):

    section_counter = Counter()

    button_counter = Counter()

    scroll_counter = Counter()

    total_time = []

    for e in events:

        if e.event == "section_view":

            if e.target:

                section_counter[e.target] += 1

        elif e.event == "click":

            button_counter[e.target] += 1

        elif e.event == "scroll_depth":

            scroll_counter[e.target] += 1

        elif e.event == "time_spent":

            if e.value:

                total_time.append(float(e.value))

    return {

        "total_events": len(events),

        "sections": dict(section_counter),

        "buttons": dict(button_counter),

        "scroll_depth": dict(scroll_counter),

        "average_time_ms": (

            sum(total_time) / len(total_time)

            if total_time

            else 0

        ),

        "most_viewed": (

            section_counter.most_common(1)[0][0]

            if section_counter

            else None

        ),

        "top_cta": (

            button_counter.most_common(1)[0][0]

            if button_counter

            else None

        )

    }