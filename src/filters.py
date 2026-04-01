EXCLUDE=[

"senior",
"lead",
"principal",
"architect",
"manager",
"director",
"staff"

]

ALLOW=[

"analyst",
"associate",
"junior",
"trainee",
"graduate",
"intern",
"entry"

]


def fresher_filter(title):

    t=title.lower()

    if any(x in t for x in EXCLUDE):

        if not any(x in t for x in ALLOW):

            return False

    return True