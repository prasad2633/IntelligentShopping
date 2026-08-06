def recommend(profile):

    recs = []

    # Left too early

    if profile["time_spent_ms"] < 15000:

        recs.append(
            "User left quickly. Improve hero section with a stronger value proposition."
        )

    # Didn't scroll

    if profile["scroll_depth"] in ["0%", "25%"]:

        recs.append(
            "User did not explore the page. Surface the primary CTA above the fold."
        )

    # Read reviews

    if "reviews" in profile["visited_sections"]:

        recs.append(
            "User showed interest in reviews. Highlight testimonials earlier."
        )

    # Viewed bundles

    if "bundles" in profile["visited_sections"]:

        recs.append(
            "User explored bundles. Recommend bundle offers or discounts."
        )

    # Clicked CTA

    if "100-off" in profile["buttons_clicked"]:

        recs.append(
            "User interacted with the discount CTA. Show a personalized coupon popup."
        )

    # Rage Click

    if profile["rage_clicks"] > 0:

        recs.append(
            "User appears frustrated. Investigate CTA responsiveness."
        )

    if len(recs) == 0:

        recs.append(
            "User engagement is healthy."
        )

    return recs