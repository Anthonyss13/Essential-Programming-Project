from pyscript import web # type: ignore

def calculate_score(event=None):
    # Getting form values
    rewear = web.page["rewear"].value
    upcycle = web.page["upcycle"].value
    donate = web.page["donate"].value
    shopping = web.page["shopping"].value
    repair = web.page["repair"].value  # NEW

    # --- Clothing Usage ---
    if rewear == "often":
        usage_score = 30
    elif rewear == "sometimes":
        usage_score = 20
    else:
        usage_score = 10

    # --- Upcycling & Donation ---
    upcycle_score = 0
    if upcycle == "yes":
        upcycle_score += 20
    if donate == "yes":
        upcycle_score += 20

    # --- Shopping ---
    if shopping == "rarely":
        shopping_score = 30
    elif shopping == "sometimes":
        shopping_score = 20
    else:
        shopping_score = 10

    # --- Care & Longevity (NEW) ---
    if repair == "often":
        repair_score = 25
    elif repair == "sometimes":
        repair_score = 15
    else:
        repair_score = 5

    # --- Total Score ---
    total = usage_score + upcycle_score + shopping_score + repair_score

    # --- Feedback ---
    if total >= 100:
        feedback = "Excellent 👗 You are a circular fashion champion!"
        tips = [
            "Keep upcycling and inspiring others.",
            "Share your designs or join a fashion swap community."
        ]
    elif total >= 70:
        feedback = "Good 👍 You are on the right path."
        tips = [
            "Try upcycling more items.",
            "Reduce fast fashion purchases."
        ]
    else:
        feedback = "Needs Improvement ⚠"
        tips = [
            "Start reusing clothes instead of discarding.",
            "Explore upcycling workshops.",
            "Buy fewer, better-quality items."
        ]

    # --- Updating the page ---
    web.page["score"].textContent = f"Score: {total}/125"
    web.page["feedback"].textContent = feedback

    tips_html = "<ul>"
    for tip in tips:
        tips_html += f"<li>{tip}</li>"
    tips_html += "</ul>"

    web.page["tips"].innerHTML = tips_html
