"""All website copy lives here. Edit this file, then run `python build.py`."""

SITE = {
    "name": "Atrium Intelligence",
    "url": "https://www.atriumintelligence.net",
    "description": ("Atrium Intelligence brings a small business's sales, marketing, staff and customer "
                    "data into one internal dashboard and one client-facing portal."),
    "email": "atriumintelligence@outlook.com",
    "phone": "860-836-7624",
    "phone_href": "+18608367624",
    "location": "Lebanon, CT 06249",
    "demo_url": "https://smartbrewpitchdemo.streamlit.app/",
}

NAV = [
    {"label": "Services", "href": "index.html#services"},
    {"label": "Who we serve", "href": "index.html#industries"},
    {"label": "Monthly report", "href": "numbers-report.html"},
    {"label": "Books cleanup", "href": "books-cleanup.html"},
    {"label": "Assessment check", "href": "assessment-check.html"},
    {"label": "Live demo", "href": "demo.html"},
    {"label": "About", "href": "index.html#about"},
    {"label": "Contact", "href": "contact.html"},
]

HERO = {
    "title": "All your business data, in one room.",
    "lede": ("Your sales are in the register, your ads are in three apps, your schedule is in a "
             "spreadsheet. We bring it together into one dashboard for your team and a clean portal "
             "for your clients, so you can see what's working and fix what isn't."),
    "primary": {"label": "Explore the live demo", "href": "demo.html"},
    "secondary": {"label": "Talk to us", "href": "contact.html"},
}

# The rooms drawn around the atrium in the hero plan.
PLAN_ROOMS = ["Sales & POS", "Marketing", "Staff & payroll", "Bookkeeping", "Customers", "Reviews"]

# Research-backed numbers shown under the hero. Each has a numbered source in SOURCES.
STATS = {
    "title": "Small businesses are drowning in disconnected apps",
    "items": [
        {"figure": "10", "text": "different apps the average business uses to run its operations", "source": 1},
        {"figure": "25 hrs", "text": "a week spent typing data in and reconciling it across those apps", "source": 1},
        {"figure": "66%", "text": "of restaurant leaders run four or more separate technology systems", "source": 2},
    ],
}

INDUSTRIES = {
    "title": "Who we build for",
    "lede": ("We focus on owner-run businesses whose numbers are spread across a register, a few apps "
             "and a spreadsheet. These three are where we see the biggest gap."),
    "items": [
        {
            "name": "Restaurants & cafés",
            "figure": "42%",
            "stat": "of restaurant operators say their data is siloed across systems.",
            "source": 3,
            "body": ("POS, labor, delivery apps, reviews and inventory in one view, by location and by hour. "
                     "Our Smart Brew demo is built for exactly this."),
        },
        {
            "name": "Gas stations & convenience stores",
            "figure": "$1,703",
            "stat": "a month: the average merchandise shrink per convenience store in 2025.",
            "source": 4,
            "body": ("Fuel, inside sales, inventory and shrink side by side, so you can see which items "
                     "go missing, at which store and on which shifts."),
        },
        {
            "name": "Landscaping & lawn care",
            "figure": "4–7%",
            "stat": "is the typical profit margin for landscapers who track jobs only in spreadsheets.",
            "source": 5,
            "body": ("Job costing by crew and property: estimated versus actual hours, materials and margin, "
                     "so you can fix underpriced work before the season is over."),
        },
    ],
    "also": "We also build for auto repair shops, contractors and independent grocers.",
}

SOURCES = [
    ("Intuit QuickBooks Business Solutions Survey, 2024",
     "https://quickbooks.intuit.com/r/enterprise/business-solutions-survey-2024"),
    ("Restaurant Dive, global survey of 1,200 restaurant leaders",
     "https://www.restaurantdive.com/spons/when-your-pos-cant-keep-up-the-real-cost-of-disconnected-restaurant-tech/813583/"),
    ("Nation's Restaurant News 2026 Tech Outlook, via CrunchTime",
     "https://www.crunchtime.com/blog/2026-nrn-tech-outlook"),
    ("NACS State of the Industry data, 2025",
     "https://convenience.org/stay-current/news/2026/may/27/reduce%20back-office-blind-spots%20through-smarter-data-analysis"),
    ("Aspire 2026 Landscaping Technology Trends Report (510 contractors)",
     "https://www.youraspire.com/guides/2026-landscaping-tech-trends-report"),
]

PRODUCTS = [
    {
        "name": "Internal dashboard",
        "for": "For you and your managers",
        "summary": ("One place to check the health of the business every morning, with plain-English "
                    "notes on what changed and what to do about it."),
        "areas": [
            ("Operations", "Sales by location and hour, busiest times, staffing gaps, menu or product margins."),
            ("Marketing", "What each channel costs, which customers it brings in, and whether they come back."),
            ("People", "Turnover, tenure, labor cost, and what customers say about service."),
        ],
    },
    {
        "name": "Client portal",
        "for": "For your customers",
        "summary": ("A branded page your business clients can open any time instead of calling or "
                    "emailing you to ask."),
        "areas": [
            ("Orders", "Upcoming deliveries, order history and a simple form to request the next one."),
            ("Invoices", "What's been billed, what's due, and what's been paid."),
            ("Their account", "Who to contact, their ratings, and how on-time you've been for them."),
        ],
    },
]

QUESTIONS = [
    "Which shifts are short-staffed, and by how many people?",
    "Which ads bring in customers who actually come back?",
    "What sells best, and what earns the most per sale?",
    "Why are new hires leaving in their first 90 days?",
    "Which months slow down, and how far?",
    "Which clients have unpaid invoices right now?",
]

SERVICES = [
    {
        "name": "Data cleanup and organization",
        "body": ("We connect the tools you already use, such as your POS, payroll, ad accounts and "
                 "bookkeeping, and turn their exports into one accurate, consistent set of numbers."),
    },
    {
        "name": "Dashboards and reporting",
        "body": ("An internal dashboard for your team and an optional client portal, both built around "
                 "the questions you actually ask, not a generic template."),
    },
    {
        "name": "Forecasting",
        "body": ("Predictive models for demand, staffing and seasonality, so you can schedule, order "
                 "and budget ahead of the slow months and the busy ones."),
    },
]

PROCESS = [
    ("Connect", "We start with a conversation about how your business runs, then link the systems you already use."),
    ("Organize", "We clean and combine the data so every number means the same thing everywhere."),
    ("Build", "We design your dashboards and client portal around your questions, then walk you through them."),
    ("Improve", "We check in regularly and add what you need as the business changes."),
]

ABOUT = {
    "title": "Why “Atrium”",
    "body": [
        ("An atrium is the open room at the center of a building. Light comes in from above, and every "
         "other room opens onto it. That's what we build for your data: one central place where sales, "
         "marketing, staff and customers all come together and are easy to see."),
        ("We're based in Lebanon, Connecticut, and we work with small businesses that have outgrown "
         "spreadsheets but don't need an enterprise software contract."),
    ],
}

DEMO = {
    "title": "Meet Smart Brew",
    "lede": ("Smart Brew Coffee Co. is a made-up coffee shop with three locations. Every number in this "
             "demo is invented, but the dashboards are exactly what we'd build for you."),
    "try": [
        ("Executive Overview", "The cards at the top flag what needs attention, worked out from the data."),
        ("Operations", "Pick Riverside and look at the weekend mornings. The +N marks show how many baristas to add."),
        ("Marketing", "Compare what each channel costs per new customer."),
        ("Smart Brew for Business", "Switch to the client portal and choose a client in “Viewing as.”"),
    ],
    "sleep_note": ("If the demo hasn't been opened in a while, it will show a button to wake it up. "
                   "Click it and the demo will load in about 30 seconds."),
}

CONTACT = {
    "title": "Let's look at your data together",
    "lede": ("Tell us a little about your business and the questions you wish you could answer. "
             "We'll set up a short call and show you what a dashboard could look like for you."),
    "subject": "Dashboard for my business",
}

# Fixed-price offers. Each gets its own page from templates/offer.html.
# "pay" is the Square payment link. While it is empty the button opens an email instead.
OFFERS = {
    "assessment-check.html": {
        "title": "Property assessment check",
        "h1": "Is your new assessment in line with similar homes?",
        "lede": ("Hebron, Columbia, Plainville and Manchester all set new property values in 2026. "
                 "We compare yours with the most similar homes in your town and send you a two-page report."),
        "price": "$49.99", "price_note": "One home. Pay securely through Square, and the report comes by email within one business day.",
        "pay": "https://square.link/u/QBPs3lgr", "button": "Order my check", "subject": "Assessment check for my home",
        "sample": "static/sample-assessment-check.pdf", "sample_label": "See a sample report",
        "get": ["What the town has on file for your home, to check line by line",
                "At least 10 similar homes, ranked by the town's own building value per square foot",
                "Recent recorded sales next to the town's 2026 values, where the town's cards show them",
                "A plain answer on whether the comparison gives you something to raise",
                "The steps and the date if you decide to appeal"],
        "steps": [("Order", "Enter the property address and town at checkout."),
                  ("We compare", "We read the town's public property cards for your home and similar ones."),
                  ("You decide", "You get the report. Appeals are due by March 22, 2027 in Manchester and by February 20, 2027 in the other towns unless they get an extension. Confirm the date with your assessor.")],
        "qa": [("Which towns do you cover?", "Hebron, Columbia, Plainville and Manchester. If your town also set new values in 2026, email us and we'll tell you if we can do it before you pay."),
               ("What if my assessment looks fine?", "The report says so. When we tested similar homes in these four towns, more than half showed no clear case."),
               ("When do I get my money back?", "If we can't find at least 10 similar homes, you get a full refund."),
               ("Is this an appraisal?", "No. We report public facts and don't estimate what your home is worth. We are not appraisers or lawyers, and we don't predict the result of an appeal."),
               ("Can I do this myself for free?", "Yes. The town's property cards are public. You are paying for the hours of searching and the finished comparison.")],
    },
    "books-cleanup.html": {
        "title": "Year-end books cleanup",
        "h1": "Your 2026 books, sorted and ready for your accountant",
        "lede": ("Send us the year's bank, card and register exports. You get back one clean workbook, "
                 "with every transaction sorted and the odd ones listed for you to answer."),
        "price": "$299.99", "price_note": "Up to 1,500 transactions and 4 accounts. Ready 2 business days after we have your files. Pay securely through Square, and we email you a private folder for them.",
        "pay": "https://square.link/u/8STx3IUl", "button": "Start my cleanup", "subject": "Year-end books cleanup",
        "sample": "static/sample-cleanup.xlsx", "sample_label": "Download a sample workbook",
        "get": ["Income and expenses by month, from your real transactions",
                "Duplicates and card payments caught, so nothing counts twice",
                "A short list of items only you can explain",
                "Contractors and others you paid $2,000 or more, for the February 1 forms your accountant handles",
                "A test that your bank rows tie to the running balance, where the export has one"],
        "steps": [("Send files", "Order, then download CSV exports from your bank, card and register. Drop them in the private folder we email you. We never need your logins."),
                  ("We sort", "We sort the year and mark anything unclear instead of guessing."),
                  ("You answer", "Reply to the short list and we send the finished workbook.")],
        "qa": [("What if I have more transactions?", "Email us before you order and we tell you the price."),
               ("What if it isn't right?", "Tell us within 14 days and we fix it. If we can't, you get your money back."),
               ("Do you file my taxes or 1099s?", "No. We organize the numbers. Your accountant files and gives the tax advice."),
               ("What happens to my files?", "You drop them in a private folder. Our own code sorts them on our computer, and no AI service receives them. We delete them 30 days after delivery, or sooner if you ask.")],
    },
}
