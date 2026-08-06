def generate(stats):

    recommendations = []

    if stats["top_cta"] is None:

        recommendations.append(
            "No CTA clicks detected. Improve CTA visibility and placement."
        )

    if stats["most_viewed"] == "hero":

        recommendations.append(
            "The Hero section receives the most attention. Add stronger social proof and a more prominent CTA."
        )

    if stats["most_viewed"] == "reviews":

        recommendations.append(
            "Users engage heavily with reviews. Consider moving testimonials higher on the page."
        )

    if stats["average_time_ms"] < 30000:

        recommendations.append(
            "Average engagement is low. Consider improving the first screen with a stronger value proposition."
        )

    if "100%" not in stats["scroll_depth"]:

        recommendations.append(
            "Few users reach the bottom of the page. Shorten the page or surface important content earlier."
        )

    return recommendations