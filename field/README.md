# Field kit: replace our last assumption with real numbers

Two numbers in the Round 2 deck now come from public data: how often a kitchen refills (Lok Sabha reply and Crisil) and how many counter sales a distributorship managed in the April 2026 5 kg rush (Petroleum Ministry). One number is still ours: **how many kitchens would choose to walk in and swap**. This kit measures it, plus what the counter looks like on the ground.

| What | Target | Who | When |
|---|---|---|---|
| Consumer survey | 100+ answers from people who cook (students under 40% of the total) | everyone shares the link | Thu 3 to Tue 8 Dec |
| Outlet visits | 15+ visits: 8 HP fuel outlets, 4 HP Gas showrooms, 3 IOCL or BPCL for comparison | in pairs | Sat 5 and Sun 6 Dec |
| Hand the data to Claude | | Raktim | Wed 9 Dec |
| Deck and video updated with real numbers | | Claude | by Thu 10 Dec |
| Submit | | Raktim | Sat 12 Dec (a day early) |

## Step 1: create the two forms (Raktim, 3 minutes, once)

1. Open <https://script.google.com> and click **New project**.
2. Delete what is in the editor. Paste all of [`create-forms.gs`](create-forms.gs). Click **Save**.
3. In the toolbar, pick the function **createAll** and click **Run**. Allow the permissions Google asks for.
4. Open **Execution log**. It prints three links: the survey, the outlet tally, and the response sheet (both forms write to one Google Sheet in your Drive, one tab each).
5. Open the survey link on your phone once and submit a test answer, then delete that row from the sheet.

## Step 2: get 100+ survey answers

- Share the survey link in hostel, PG, apartment and class WhatsApp groups around Potheri, Guduvanchery and Tambaram, and ask friends working on OMR to forward it to colleagues and flatmates.
- Students will answer first and fastest. Keep them under 40% of the total by also asking in person: security guards, delivery riders, shop staff and site workers near SRM. Read the questions aloud in Tamil or Hindi and fill the form on your phone for them. Ask first, and never record a name or number.
- Question 9 is the one that matters. Read the "Imagine this" text exactly as written; don't sell the idea.

## Step 3: visit 15+ outlets

Go in pairs, in college ID, in daylight. Good stretches: GST Road (Potheri, Guduvanchery, Maraimalai Nagar, Vandalur, Tambaram) and OMR (Kelambakkam, Navalur, Sholinganallur, Karapakkam, Thoraipakkam).

At each outlet:
1. Introduce yourselves: "We're SRM students doing a college project for an HPCL competition on small LPG cylinders. Can we ask two or three questions and watch the counter for a while?" If they say no, thank them and leave.
2. Count the small cylinders you can see in stock.
3. Watch the counter for 30 minutes and count every customer who buys, swaps or returns a cylinder.
4. Ask the staff: how many small cylinders on a normal day, how many on the busiest days in April, how often stock comes, and why more people don't walk in. At gas showrooms, also ask whether a walk-in sale earns them less than a home delivery.
5. Fill the **outlet tally** form before you leave. Photos of the shop front or price board are fine; no photos of customers or staff.

## Step 4: hand over the data

Tell Claude "field data is in" and it will read the response sheet from your Google Drive, run [`analyze.py`](analyze.py) and fold the numbers into the deck and video. To run it yourself: download each tab as CSV and run `python3 analyze.py survey.csv tally.csv`.

What the numbers change:
- **Walk-in share** (survey Q9) replaces the 40% assumption in the prototype calculator, and tests the "≈45% walk-in" fit claim on slide 2.
- **Observed customers per hour and staff estimates** test the 2.6 counter sales a day pace, and give slide 1's three "walk-in stays small" hypotheses real evidence ("x of 15 outlets had no way to check stock").
- **Distance and delivery fee answers** (Q10, Q12) size the nukkad radius for the Round 3 pilot.

With 100 answers the walk-in share is accurate to about ±10 points. Say so on the slide: "survey of 112 Chennai residents, Dec 2026".
