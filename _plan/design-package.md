# Blue Skies Financial Network: Main Page Design Package

Version 1, for Trevor's review. Every line of copy here ships exactly as written once approved.
Lines marked **[NEEDS TREVOR]** are waiting on details only Trevor can give.

---

## 1. Brand premise

Fee-only financial planning built only for aviation careers. The page should feel like a calm cruise above the clouds: open sky, clear air, a steady hand on the plan. Plain words, pilot fluency, zero sales pressure. One goal for every section: book an intro call.

**The one call to action:** "See if you're a fit." Opens Trevor's Calendly. **[NEEDS TREVOR: Calendly link]**

---

## 2. The hero film

**Concept (recommended): "Cruise above the deck."**
A 15-second, silent, 1080p clip. The camera glides straight ahead at cruise altitude, just above a sunlit field of white cumulus. Small cloud puffs drift past on the left and right, and one soft wisp brushes the lens before it clears. Thin cirrus streaks slide overhead. The center of the frame stays open blue sky the whole time, so the headline always sits on a clean background.

**How the loop stays seamless:** the clip is generated with the same picture as its first and last frame, so it ends exactly where it started and loops with no visible jump.

**Alternate concept: "Through the puffs."** A little lower, flying between scattered cloud towers that pass close on both sides, with one brief white-out as the camera goes through a cloud. More drama, but more motion behind the words.

**Starting frame prompt (image, 16:9, 2K):**
> Photorealistic view from an aircraft cockpit window position flying level at cruise altitude, looking straight ahead, no aircraft parts visible in frame. Upper third: deep clear cerulean sky with delicate thin cirrus wisps streaking diagonally. Center: open, clean, pale-blue sky toward a soft hazy horizon, completely empty. Lower third: a soft sunlit field of white cumulus clouds with gentle cool-blue shadows, rolling to the horizon. Two or three small isolated cloud puffs float at mid-height near the left and right edges, close to the camera. Bright midday light, high-key, airy, calm, cinematic aerial plate, 35mm lens, crisp cloud detail. Colors in the blue family of #2B75B3, #57A0D9, #82CAFF, #DCF0FF. No text, no logos, no aircraft, no birds, no sun or lens flare.

**Motion prompt (video, 15 s, start frame = end frame):**
> One continuous shot. Smooth, steady forward flight at a constant speed just above a sunlit cumulus cloud field. The camera glides straight ahead and stays level: no turns, no banking, no shake, no cuts. Small white cloud puffs drift toward the camera and pass by on the left and right. Midway, one thin wisp of cloud passes close to the lens, briefly softening the view, then clears. Thin cirrus streaks slide slowly overhead. The center of the frame stays open blue sky the whole time. Calm, airy, serene. The shot ends in the same composition it began with. No text, no logos, no aircraft, no birds.

**Phones:** the loop plays on phones too, as a smaller file. Visitors who turn on "reduce motion" see a still frame. The headline and button never wait on the video, and the page is complete even if it never loads.

---

## 3. Look and feel

**Palette (from your brand guide, matched to the footage):**

| Role | Color | Hex |
|---|---|---|
| Ink (headings, body text) | Navy | `#004B8D` |
| Deep ink (long body text) | Night navy, a darker navy for easy reading | `#0B2A4A` |
| Primary accent | Steel blue | `#2B75B3` |
| Secondary | Light blue | `#57A0D9` |
| Highlight (used rarely) | Sky | `#82CAFF` |
| Soft panels | Pale sky | `#DCF0FF` |
| Page background | Cloud white, never pure white | `#F7FAFD` |

**Fonts:**
- **Poppins SemiBold** for headings (your wordmark font).
- **Lato** for body text (your tagline font).
- **B612 Mono** for small labels and numbers. Airbus designed this typeface for cockpit displays, so the small print reads like a flight instrument.

**Signature element: the altitude rail.** A thin line down the left edge with small mono labels, like the "51 000 ft" marks in your cloud reference. As visitors scroll, the altitude counts down from cruise to the ground. Each section is a phase of flight, and the final call to action is the landing. It stays quiet and easy to miss, and it disappears on phones.

**Motion across the page:** soft cloud wisps drift slowly behind section headings. Your wing lines draw themselves in the Approach section. Every reveal eases in, and nothing snaps.

**Logo use (per your guide):** Reversed (08) in the header over the sky, switching to Primary (01) once the header sits on the light page. White (21) on the navy call-to-action band. Favicon (07) in the browser tab.

---

## 4. The page, section by section

### Nav
Logo · Who We Serve · Our Approach · Why Blue Skies · FAQ · **[See if you're a fit]**

### Section 1: Hero
- Static line: **Financial Planning built for**
- Rotating word (changes every 2.5 seconds, slides up into place): Pilots · Captains · First Officers · Cadets · Part 91 Pilots · Military Pilots · Hobby Aviators · Regional Pilots · Hour Builders · Part 135 Pilots · Flight Attendants · Flight Instructors · Pilot Couples
  - **Note:** your doc says "these 12," and the list has 13. I kept all 13 unless you want one dropped.
- Button: **See if you're a fit.** (Calendly)
- Altitude rail: `FL350 · CRUISE`

### Section 2: Airline logo strip
- Heading: **Pilots we serve fly for.**
- Logos (one row, tinted one brand blue, scrolls right to left, pauses on hover): Delta, United, American, Southwest, Alaska, JetBlue, FedEx, SkyWest, Republic, Breeze, plus Envoy, Endeavor, PSA, Piedmont, NetJets, Flexjet.
  - **[NEEDS TREVOR]** "JetSuites": do you mean JetSuite, or JSX (the airline formerly called JetSuiteX)?
  - The regional and private carriers are my picks. Swap any of them.
- Disclaimer: *Blue Skies Financial Network is not affiliated with or endorsed by any airline.*

### Section 3: Who We Serve
- Heading: **Financial planning for every stage of your aviation career.**
- Three tiles, each a full-bleed photo under a dark overlay. Hover shows the blurb. A click flips the tile to a solid brand-blue back with the button, and a click on the back opens that tier's page. On phones, the first tap flips the tile and the second tap opens the page.

| Tile | Problem line | Blurb | Button |
|---|---|---|---|
| **Cadet** | Training debt and no clear path. | You're investing in a career before it pays. We help you manage training costs, build savings on a starting salary, and map the road to the right seat. | Cadet planning → |
| **First Officer** | Your pay just jumped. Now what? | Income climbs fast, and so do taxes, commuting costs, and lifestyle creep. We help you turn the raise into a plan. | First Officer planning → |
| **Captain** | Peak earnings, bigger decisions. | Tax strategy, retirement timing, and protecting your income all matter more now. We build a plan for the years ahead. | Captain planning → |

### Section 4: The Blue Skies 3 C's
Three rows, each with a large mono number and a small wing-line icon.

1. **Clarity.** See your whole financial life in one place, from your paycheck to your pension.
2. **Confidence.** Make the big calls, like upgrading, buying a home, or retiring, with real numbers in front of you.
3. **Control.** Stay ahead of taxes, contract changes, and life events instead of reacting to them.

### Section 5: The Blue Skies Approach
Your wing logo, drawn large. As the visitor scrolls, each wing line draws in from left to right, and its step slides in beside it like a waypoint along a route. The four lines run top to bottom, in Sky, Light blue, Steel blue, and Navy.

- Heading: **The Blue Skies Approach**
1. **Preflight.** Understand where you want to go.
   We start with your goals: the seat you want, the base you want, when you want to stop flying, and the life you want around it. No spreadsheets yet. Just the destination.
2. **Flight Check.** Understand where you are.
   We look at everything you have today: pay, debt, savings, benefits, insurance, and your airline's retirement plans. You get an honest read on where you stand.
3. **Flight Plan.** Determine how you'll get there.
   We build your plan step by step: what to save, what to pay down, how to lower your taxes, and how to protect your income if you lose your medical. Every step comes with a reason you can see.
4. **In Flight.** Stay on course along the way.
   Upgrades, contract changes, a new base, a new baby. We meet through the year and adjust the plan as life changes, so you stay on course.

### Section 6: Case Stories
- Heading: **Case stories**
- Three cards, each a full-width photo under a dark overlay with the title on top:
  - **Case Story 1: Cadet**
  - **Case Story 2: First Officer**
  - **Case Story 3: Captain**
- Each card shows the label *Illustrative example* and the button **See case study**, which opens a placeholder page until you send the stories.

### Section 7: Why Blue Skies
- Heading: **Why Blue Skies.**
- Three blocks, each fading in on scroll:
  - **Our Niche.** We work with pilots. We know the pay scales, schedules, and benefits, so you don't have to explain them.
  - **Our People.** You work directly with Trevor, not a call center or a rotating team.
  - **Fee Only.** No commissions and nothing to sell. Our only job is you.
- Button: **Learn more** (placeholder Why Blue Skies page)

**Meet Trevor** (your photo on the left, bio on the right, photo on top on phones)
- Heading: **Meet Trevor.**
- Bio: I started Blue Skies to give pilots planning built around how they actually earn and live. **[NEEDS TREVOR: one sentence on why pilots, such as a personal connection to aviation.]** I'm a fee-only advisor, so the only way I'm paid is by you. That keeps my advice simple: what's best for you, your family, and the career you worked so hard to build.
- Button: **Book a call with Trevor** (Calendly)

### Section 8: FAQ
- Heading: **Here's what people are asking.**
- Accordion grouped by tier, one answer open at a time.

**Cadets**
- **I have big training loans. Should I pay them off fast or start saving?**
  Usually some of both. We look at your interest rates, your starting pay, and when you expect to upgrade, then set a payoff pace that still builds an emergency fund and captures any 401(k) match.
- **I barely earn anything yet. Is it too early for a planner?**
  No. The habits you set on a first-year salary carry into every raise that follows. Starting now means your first big raise goes into a plan, not into lifestyle creep.

**First Officers**
- **My pay just jumped. What should I do first?**
  Give the raise a job before you spend it. We set your savings rate, fix your tax withholding for the new income, and plan for commuting costs, so the raise turns into progress.
- **What if I get furloughed or my airline hits hard times?**
  Airline careers run in cycles. We size a cash cushion to your situation, check your disability and loss-of-medical coverage, and keep your plan flexible, so a downturn is a setback and not a crisis.

**Captains**
- **I'm maxing my 401(k). Where does the rest go?**
  Many captains hit the federal limit on retirement contributions, and the extra often arrives as taxable pay. We look at your airline's plans, Roth options, and taxable investing, and build a tax plan around all of it.
- **I have to retire at 65. How do I plan for that?**
  A mandatory retirement date is a gift for planning, because you know exactly when the paychecks stop. We plan the years after: when to start Social Security, which accounts to draw from first, and how to keep your taxes low.

### Section 9: Call to action
Full-width navy band, white logo, soft cloud wisps drifting behind.
- Heading: **Let's plan your next leg.**
- Blurb: Tell me where you are in your career and where you want to go. If we're a fit, we'll build the plan together.
- Button: **See if you're a fit.** (Calendly)
- Altitude rail lands: `0 FT · AT THE GATE`

### Footer
White logo, nav links, the airline disclaimer, and **[NEEDS TREVOR: any required regulatory disclosures, such as firm registration and a Form ADV link]**, © 2026 Blue Skies Financial Network.

---

## 5. Supporting imagery (generated after the hero video is approved)
All in the same world as the hero: bright, airy, cool blues, soft daylight. No real airline logos or liveries, and no faces anyone could mistake for real clients.

1. **Cadet tile:** a training aircraft cockpit, with a student's hands on the yoke and a checklist on the knee, in soft morning light.
2. **First Officer tile:** a jet cockpit right seat at cruise above the clouds, the first officer's shoulder and hand on the throttle quadrant, seen from behind.
3. **Captain tile:** the left seat at golden hour, a captain's epaulets and hand on the side console, clouds below.
4. **Case Story 1 (Cadet):** a flight bag and headset on a table beside a logbook.
5. **Case Story 2 (First Officer):** a pilot walking through an airport terminal with a roller bag, shot from behind.
6. **Case Story 3 (Captain):** a quiet porch at sunset with a coffee mug and a pilot cap on the rail.

---

## 6. Placeholder pages (until the real ones are built)
`/cadet`, `/first-officer`, `/captain`, `/why-blue-skies`, `/case-stories/cadet`, `/case-stories/first-officer`, `/case-stories/captain`
Each page has its title, one line saying the full page is on the way, and the "See if you're a fit." button.

---

## 7. Costs (Higgsfield credits, balance 1,009)
- Hero starting frame: **2**
- Hero video, 15 s at 1080p. The model is chosen after you approve the frame, with these real quotes:
  - MAGI-2: **37.5**
  - FLUX 3 Video: **120**
  - Cinema Studio 3.0: **195**
  - Seedance 2.5: **240**
- Six supporting photos at about 2 each: **about 12**
- Total: **about 52 to 254**, depending on the video model, plus any redos.
