"""Rows a named person has checked against the source, and what they found.

Each entry is keyed by the row's id (ids never change, even when a person finds
that IMR's title is wrong: the corrected title goes in the note). A check means
the person opened IMR's link, looked for the official full text, compared the
title, year, issuer and status with it, and wrote what the document says about
migrant workers, farm work or domestic work. It does not mean they read every
page.

Keys:
    by          name as the person agreed to be credited
    date        date of the check (YYYY-MM-DD); becomes last_checked
    url, link   optional: a better link the person found (official full text)
    year        optional: the year to show, once IMR has decided (the id keeps its old year)
    note        what the person found, added after IMR's own note

Credits are shown only with the person's agreement (asked in the listing email).
A corrected title goes in the note (the title makes the id). A year is changed only
once IMR has decided; the rule is the year of formal approval, with the publication
or launch date in the note.
"""
VILDE = "Vilde Myhre Grønningen"

CHECKS = {
    # Checks returned 27 Dec 2026 (sheet "01 Checking migration policies", rows 2-4 and 20).
    # Years for Ghana and Kenya: year of formal approval, as Vilde recommended (29 Dec 2026).
    # Row 1 (Djibouti) is not credited yet: the French text still has to be read.
    "pol-gh-2016-national-migration-policy-for-ghana": dict(
        by=VILDE, date="2026-12-27", year="2015",
        url="https://www.mint.gov.gh/public/documents/national-migration-policy-for-ghana", link="official",
        note="Checked against the full text on the Ministry of the Interior's site. Year shown is the year of formal "
             "approval: approved by Cabinet in 2015, published and launched in April 2016; no end date; a review began in 2025 and no replacement has been found. "
             "The policy covers migrant workers in farming and fishing and proposes rules for agencies that recruit "
             "domestic workers, many of whom are child migrants."),
    "pol-gh-2024-ghana-national-implementation-plan-for-the-global-compact-fo": dict(
        by=VILDE, date="2026-12-27",
        note="Checked against the full text. Official title: National Implementation Plan for the Global Compact "
             "for Safe, Orderly and Regular Migration (GCM) in Ghana. Issued by the National Coordination Mechanism "
             "on Migration in Ghana (NCM); runs 2025-2027. Covers fair recruitment and complaints for Ghanaian "
             "workers in Arab states, including in private households, and workers from Burkina Faso, Niger and "
             "Nigeria on Ghana's cocoa farms. The plan (PDF page 12) calls ILO Convention No. 190 the domestic "
             "workers convention; that is Convention No. 189 (No. 190 is on violence and harassment at work)."),
    "pol-ke-2023-sessional-paper-no-5-of-2023-on-the-national-policy-on-labou": dict(
        by=VILDE, date="2026-12-27", year="2025",
        url="https://www.parliament.go.ke/sites/default/files/2024-10/Sessional%20paper%20no.5%20of%202023%20on%20the%20national%20policy%20on%20labour%20migration_0.pdf",
        link="official",
        note="Checked against the copy on the Parliament of Kenya site. Year shown is the year of formal approval: "
             "approved by the National Assembly on 3 December 2025; the Sessional Paper itself is dated 2023; reviewed every five years. Offers legal help and pre-departure training; "
             "describes the MUSANED platform for recruiting domestic workers to Saudi Arabia; does not mention farm "
             "or seasonal work."),
    "pol-jp-2022-roadmap-for-realising-a-society-of-harmonious-coexistence-wi": dict(
        by=VILDE, date="2026-12-27",
        url="https://www.moj.go.jp/isa/content/001447751.pdf", link="official",
        note="Checked against the full text. Official English title: Roadmap for the Realization of a Society of "
             "Harmonious Coexistence with Foreign Nationals; issued by the Ministerial Conference on Acceptance and "
             "Coexistence of Foreign Nationals; adopted 2022, revised 2023, 2024 and 2025, runs to the end of fiscal "
             "year 2026. Covers skills, language training and information; for farm work, information and job-matching "
             "events; it mentions foreign care workers but not domestic work in private homes."),
}
