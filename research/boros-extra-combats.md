# Boros vigilance + extra combats (Standard / Pioneer)

Researched 2026-12-19 against Scryfall bulk data (2026-12-18), CR and card rulings.

## Decision (2026-12-19)

**No delirium, no FOMO.** The only enablers that made Boros delirium work (C below)
are weak cards: Tweeze, Plasma Cascade, the conditional surveil lands. Raph & Leo is
the only extra-combat engine, so the deck gets two combats a turn and spends its
slots on vigilant value bodies, removal and card advantage.

## The idea

Extra-combat cards that untap only *a few* creatures (Fear of Missing Out, Raph & Leo)
normally fizzle out after the second combat. Make the rest of the board vigilant
and the untap clause only has to cover the engine pieces themselves. Then every
creature attacks in every combat, and "whenever you attack" triggers fire once
per combat.

## Engines

| Card | Cost | Gate | Untaps | Notes |
|---|---|---|---|---|
| Fear of Missing Out (DSK) | {1}{R} | Delirium, *first time it attacks each turn* | 1 target creature | Loots on ETB, which helps delirium. |
| Raph & Leo, Sibling Rivals (TMT) | {1}{R/W}{R/W} | Only in the *first* combat phase (intervening if, CR 603.4) | 1–2 target attacking creatures | No condition beyond that. Hybrid, so it's castable off mono-W or mono-R mana. |

### Rules corners (verified)

- **They stack additively.** Each trigger adds its own combat after the current one
  (CR 500.8: several extra phases after the same phase are all added, newest first).
  Combats per turn = 1 + Raph & Leo + one per delirious FOMO.
- **FOMO can be staggered, Raph & Leo can't.** FOMO's trigger is "first time *it*
  attacks each turn", so a second FOMO can stay home in combat 1 and attack for the
  first time in combat 2, which still adds a combat. Raph & Leo has to swing in combat 1.
  Staggering doesn't add combats but lets a FOMO dodge combat-1 blocks.
- **FOMO's extra combat depends on its target** (ruling): if the "untap target
  creature" target is gone on resolution, the whole ability fizzles and there's no
  extra combat. Target something removal can't easily hit, or FOMO itself only
  when you're not holding up anything else. Raph & Leo's says "one or two targets"
  so it fails only if all targets are illegal.
- **No extra main phases** (ruling). Combats chain end-of-combat → beginning-of-combat.
  Only instants and flash between combats.
- With vigilance on everything else, the untaps go to the non-vigilant engine pieces:
  Raph & Leo untaps itself + FOMO, FOMO untaps itself.

## The Boros problem: delirium

FOMO needs four card types in the graveyard. Gruul does this with self-mill; Boros
has to do it with discard/loot. Boros-available types: land, creature, instant,
sorcery, enchantment (FOMO itself is an enchantment creature, two types at once),
artifact. Loot-on-attack enablers that also fire every combat:

- **Cool but Rude** ({1}{R} Class): whenever you attack, may loot. Level 2 pings
  for 2 per discard.
- **Inti, Seneschal of the Sun** ({1}{R}): whenever you attack, may discard → +1/+1
  counter and trample on an attacker; discards exile-draw.

Raph & Leo has no condition, so a Boros list leans on it and treats FOMO as the
second engine. Naya (white splashed into the existing Gruul delirium shell) gets
reliable delirium but is mostly that deck with different threats.

### Measured: Boros delirium speed

`python3 tools/delirium-sim.py research/sims/*.deck.toml` (40k games, on the play,
P(delirium by my combat on turn N)). Compare lists against each other, not as absolutes.

| List | T3 | T4 | T5 | T6 |
|---|---|---|---|---|
| Gruul delirium (current deck, baseline) | 51% | 79% | 90% | 95% |
| B: Boros, no enablers | 1% | 4% | 7% | 10% |
| A: + 4 Fear of Surveillance, 2 Inti, 2 Cool but Rude, 2 Pursue the Past, 4 Elegant Parlor | 7% | 33% | 58% | 71% |
| **C: A + Tweeze/Plasma Cascade over Take Out the Trash, + 2 Federation Outpost, 2 Quark's Bar** | **29%** | **58%** | **75%** | **84%** |
| D: C with 2 The Naked Time over 2 Pursue the Past | 21% | 54% | 70% | 80% |

Delirium in Boros is real with a dedicated package (C): FOMO comes online around turn
4–5 instead of turn 3. That suits a midrange deck, since FOMO is a 2/3 looter until then.
Without the package (B) FOMO is basically blank. Run both engines only with the package.

**The Naked Time** ({1}{R} saga: fetch a Mountain; next turn creatures that enter
get +1/+1 and haste; then sacrifice a land) adds two types itself (enchantment, plus
the sacrificed land). It still measures slightly *worse* than Pursue the Past, most
likely because Pursue was the list's only sorcery. Its actual case is tempo, which the
sim doesn't model: a hasty 4-drop on turn 3. Agrus Kos on turn 3 with haste suspects on
ETB and exiles on attack.

## The Naked Time as a tempo card

{1}{R} saga. I: basic Mountain onto the battlefield tapped. II: creatures that enter
this turn get a +1/+1 counter and haste. III: sacrifice a land.

- Cast on turn 2: 4 mana on turn 3 with haste for whatever enters. Hasty Agrus Kos
  suspects on ETB and exiles on its first attack, so it's removal on turn 3. Hasty
  Raph & Leo gets two combats on the turn it lands.
- **Chapter III costs no mana that turn.** It triggers in the precombat main phase.
  Tap the land you'll sacrifice in response, and the mana stays in your pool for the
  rest of that main phase (CR 500.5: pools empty only as a step or phase ends).
  Net effect: +1 mana on turns 3 and 4, then even with a list that didn't play it.
- The cost is a card spent on tempo, which matters in a grindy matchup. It pairs with
  a 4-drop-heavy curve (Agrus Kos, Bruse Tarl, Daredevil, The Sentry) and turn-4 Aurelia.
  Needs basic Mountains in the deck.

## Removal on a body: Agrus Kos, Spirit of Justice

{2}{R}{W} 2/4 double strike, vigilance (mythic). "Whenever Agrus Kos enters or
attacks, choose up to one target creature. If it's suspected, exile it. Otherwise,
suspect it." Suspected creatures can't block.

- ETB suspect, then the first attack exiles. With Raph & Leo's second combat, every
  turn after that is suspect + exile: **one exile a turn**, and the creature can't block
  in between.
- Vigilant, so it's one of the three untapped bodies Aurelia needs.
- Mainboard in a midrange shell. It's repeatable removal, which is the slugfest card.

## Vigilance bodies (Standard, R/W/G, MV ≤ 5, non-common)

Best fits, ranked by how much they gain from multiple combats:

- **Dalkovan Packbeasts** ({2}{W} 0/4): Mobilize 3. Packbeasts is vigilant, so it
  attacks and triggers every combat, but each combat's tokens are fresh 1/1s: earlier
  ones stay tapped. That's a flat 3 power per combat, the same rate as any 3-power
  vigilant body, so it doesn't scale. It's filler unless something uses the tapped
  tokens (sacrifice or death payoffs). Mobilize tokens also don't count toward
  "attacks with N or more" thresholds, because they weren't declared as attackers.
- **Aurelia, the Law Above** ({3}{R}{W} 4/4 flying, vigilance, haste): draws a card
  per combat with 3+ attackers, and 3 damage to each opponent per combat with 5+.
- **Agrus Kos, Spirit of Justice** ({2}{R}{W} 2/4 double strike, vigilance): attack
  trigger every combat (removal on suspected creatures).
- **Daredevil, Man Without Fear** ({2}{R}{W}, vigilance, haste): "whenever you
  attack" impulse draw, every combat.
- **Swiftblade Vindicator** ({R}{W} 1/1 double strike, vigilance, trample): best
  carrier for pump.
- **Seedglaive Mentor** ({1}{R}{W} 3/2 vigilance, haste; valiant). The FOMO/R&L untap
  targets trigger valiant.
- **Shrike Force** ({2}{W} 1/3 flying, double strike, vigilance).
- **The Sentry, Golden Guardian** ({3}{W} 5/5 flying, vigilance, indestructible), with
  a drawback for the opponent (creates a 5/5 for them).
- **Karlov Watchdog** ({3}{W}): +1/+1 team per combat with 3+ attackers.
- Green-side if Naya: Selvala, Eager Trailblazer, Finneas, Ace Archer, Wylie Duke.

Team-vigilance granters exist but are mostly one-shot (Stagecoach Security,
Pyrewood Gearhulk). **Alacrian Armory** ({3}{W}, static team vigilance + 0/+1) is
the only permanent one in Standard.

## Midrange framing: card advantage per combat

The deck should grind rather than race, so the best payoffs are the ones that turn
each combat into a card. The extra combats themselves are the value engine.

**Timing trap: no extra main phases.** Impulse draws that say "play that card *this
turn*" from combats 1–2 can only be spent in the single postcombat main phase (or at
instant speed), so they compete for one turn's mana. Real draws, Clues and "until end
of your next turn" impulse are worth more here than "this turn" impulse.

| Card | Per combat | Notes |
|---|---|---|
| **Aurelia, the Law Above** ({3}{R}{W}) | Draw with 3+ declared attackers; 3 dmg + 3 life with 5+ | Real cards. Needs three *untapped* bodies every combat, which is exactly what vigilance provides. She's one of them. |
| **Stormbeacon Blade** ({1}{W} equipment) | Draw if you control 3+ attacking creatures | Wording counts *any* attacking creature, so mobilize tokens and Anim Pakal's Gnomes do count here, unlike Aurelia. Put it on a vigilant creature and it draws every combat. |
| **Bruse Tarl, Roving Rancher** ({2}{R}{W}) | Impulse until end of *next* turn; lands become an untapped 2/2 Ox with double strike | Dodges the timing trap. Ox tokens enter untapped, so they attack in the next combat. |
| **Daredevil, Man Without Fear** ({2}{R}{W}, vigilance) | Optional impulse, "this turn" | You can see the top card, so only exile what you can cast in main 2. |
| **Meddling Youths** ({3}{R}{W}, haste) | Clue with 3+ declared attackers | Clues keep, so no timing trap. 4/5 body. |
| Kirk, Commanding Officer ({1}{R}{W}) | Impulse, "this turn", at 8+ total power | Hits the timing trap. Weaker. |

Resilience for the slugfest: **Summoned Dromedary** ({3}{W} vigilant 4/3, returns
itself from the graveyard to hand for {1}{W}), **Shepherd of the Clouds** ({4}{W}
flying, vigilance, returns a ≤3 permanent), and **The Sentry** (indestructible).

## Per-combat payoffs (non-vigilant, still good)

"Whenever you attack" means once per combat, so these scale with the engine:

- **Anim Pakal, Thousandth Moon** ({1}{R}{W}): +1 counter, then X tapped-and-attacking
  Gnomes, X = its counters. Combat 1 makes 1, combat 2 makes 2, combat 3 makes 3.
  The best payoff found.
- **Warren Warleader** ({2}{W}{W}, mythic): per combat, a token or team +1/+1.
- **Leader's Talent** ({1}{W} Class), **Araña, Heart of the Spider** ({1}{R}{W}): a
  +1/+1 counter per combat.
- **Voice of Victory** ({1}{W}): Mobilize 2, and opponents can't cast spells on your turn.
- **Dalkovan Encampment** (land): activate once, then two attacking Warriors *per combat*.
- **Lionheart Glimmer**, **War Effort**, **Razorkin Hordecaller**: same idea, worse rate.

Other Standard extra-combat cards, for reference: Great Train Heist (instant, untaps
all, spree), Aurelia, the Warleader (6 MV), Full Throttle (6 MV), All-Out Assault (Mardu).

## Pioneer adds

- **Adeline, Resplendent Cathar** ({1}{W}{W} vigilance): a token per combat. The
  natural payoff.
- **Brimaz, King of Oreskos** ({1}{W}{W} vigilance): an attacking *vigilant* Cat token
  per combat. Those tokens attack again in later combats.
- **Combat Celebrant** ({2}{R}, exert): untaps *all other* creatures, extra combat.
  A third engine with no delirium.
- **Taranika, Akroan Veteran** ({1}{W}{W} vigilance): untaps another creature on attack.
- **Response // Resurgence**: removal half, or team vigilance + extra combat + main phase.
- Raiyuu, Storm's Edge and Moraug are less on-plan.

## Open questions

- Does Boros hit delirium by turn 3–4 often enough? Needs a sim like
  `tools/delirium-sim.py` with a loot-based list before committing to 4 FOMO.
- Pioneer probably favours Boros over Naya: Adeline, Brimaz and Combat Celebrant
  cover what FOMO does without needing delirium.

## Post-rotation (Standard, from 2027-01-29 paper / 2027-02-02 Arena)

Nauctis rotates out WOE, LCI, MKM, OTJ (+BIG), BLB and DSK. Sources:
[TCGplayer](https://www.tcgplayer.com/content/article/Everything-You-Need-to-Know-About-MTG-s-Upcoming-2027-Standard-Rotation/20f960b6-5286-47ea-88a2-4cd1c5dd4b20/),
[Draftsim](https://draftsim.com/mtg-standard-rotation/). Checked against printings
in the gauntlet index (FDN and DFT→TRK/MSH stay).

**Survives:** Raph & Leo, The Naked Time, Stormbeacon Blade, Daredevil, Araña,
Leader's Talent, Swiftblade Vindicator, The Sentry, Summoned Dromedary, Kirk,
Commanding Officer, Dalkovan Packbeasts, Voice of Victory, Thor Odinson, Captain
Mar-Vell, Serra Angel, Aurelia, the Warleader, Full Throttle, Alacrian Armory.

**Rotates:** Aurelia, the Law Above, Agrus Kos, Anim Pakal, Bruse Tarl, Great Train
Heist, Warren Warleader, Shrike Force, Seedglaive Mentor, Karlov Watchdog, Meddling
Youths, Shepherd of the Clouds, Fear of Missing Out.

The engine survives. The card advantage and the removal on a body don't. What's left
to rebuild around:

- **Star Trek "8 total power" package (TRK).** "Whenever you attack while creatures
  you control have total power 8 or greater" fires every combat with a vigilant
  board: Kirk, Commanding Officer (impulse), **Tactical Officer** ({1}{W}: +1/+1
  counter and *untaps itself*, so it attacks every combat without vigilance), Worf,
  Hologram Janeway, La'An Noonien-Singh (a creature can't block), Una Chin-Riley.
- **Aurelia, the Warleader** (6 MV): a second engine that untaps everything. With
  Raph & Leo that's three combats, but it's a 6-drop.
- **Card advantage gets thin:** Stormbeacon Blade, Daredevil and Araña are what's left.
  Nauctis may add more. Recheck after its full spoiler.
- **Pioneer keeps everything**, including Aurelia, the Law Above, Agrus Kos and Anim
  Pakal, plus Adeline, Brimaz and Combat Celebrant.

## Already owned on Arena (Rhystic Tracker, 2026-12-19, lower bound)

Superseded 2026-12-23 by `arena-collection.toml`, the exact collection read from client memory.

Rhystic only sees cards from submitted decks and draws, so absence ≠ not owned.
Wildcards at the time: 0 rare, 5 mythic, 123 uncommon, 325 common.

On-plan and rotation-proof:

- **Aurelia, the Law Above** (owned, missed by Rhystic; rotates)
- **The Naked Time ×4**
- **Lightning, Army of One ×3** ({1}{R}{W} 3/2 first strike, trample, lifelink).
  Stagger: after it deals combat damage to a player, damage to that player and
  their permanents is doubled until your next turn. With first strike, its damage
  lands in the first-strike step, so the *rest of the team's regular damage that
  same combat* is already doubled. Then Raph & Leo's second combat is doubled too.
- **Dalkovan Packbeasts ×4, Voice of Victory ×4, Dalkovan Encampment ×4**: tokens
  every combat. Stormbeacon Blade's "3+ attacking creatures" counts them.
- **Kinscaer Sentry ×4** ({1}{W} first strike, lifelink): on each attack, put a
  creature with MV ≤ number of attackers from hand onto the battlefield attacking.
  It fires every combat. Note: creatures put in attacking weren't declared, so
  "whenever X attacks" on the cheated creature doesn't trigger (CR 508.4).
- **Mana:** Sacred Foundry ×4, Sunbillow Verge ×4, Temple of Triumph ×4.
- **Removal:** Burst Lightning ×3, Seam Rip ×3, Perilous Snare ×2, Sear ×2, Essence
  Burn ×2, Boros Charm ×1.
- ~~United Battlefront ×4~~: cut. A creature-heavy list runs only about 8 hits
  (Stormbeacon Blade, Seam Rip, Perilous Snare). With 6–8 of them left in a 53-card
  library, the top 7 has no hit 29–41% of the time and one hit about 42% of the time,
  so it's mostly 4 mana for one 2-mana card. It also takes a creature slot from Kinscaer Sentry.

Raph & Leo ×4 crafted 2026-12-23; list on the `decks/boros-extra-combats/main` branch.
Still to craft at the time: Raph & Leo ×4 (rare, the blocker), plus uncommons (Stormbeacon Blade,
Kirk, Commanding Officer, La'An) and Tactical Officer (common).

## First list, revised (2026-12-23)

Commons/uncommons are effectively free on Arena, so only rares/mythics constrain the list.
The first cut had almost no vigilance, which left the second combat as Raph & Leo plus the
two creatures it untaps. Fixed with **Alacrian Armory** ×2 (static team vigilance, survives
rotation), **Rustler Rampage** ×2 (instant: untap the whole team after combat 1, OTJ so it
rotates) and **Summoned Dromedary** ×2. Stormbeacon Blade up to 4; Harsh Annotation (2-mana
instant hard removal, SOS) over Perilous Snare/Burst Lightning; Naked Time and Packbeasts out.

Alacrian Armory out again (same day) for **Soaring Stoneglider** ×2 ({2}{W} 4/3 flying,
vigilance; extra cost: exile two cards from your graveyard or pay {1}{W}). Armory is a 4-mana
permanent that doesn't attack, half its text is blank here, and its vigilance doesn't touch the
attackers this deck makes the most of: Voice's mobilize tokens and Kinscaer's cheated
creatures enter tapped and attacking anyway. Vigilance belongs on bodies that swing, and
Stoneglider is the best Stormbeacon Blade carrier available.

Aurelia, the Law Above is owned (Rhystic missed it). −2 Summoned Dromedary −1 Kirk,
+3 Aurelia: vigilant, hasty flier that draws per combat with 3+ *declared* attackers, so two
cards a turn with Raph & Leo. Rotates 2027-02-02; Aurelia, the Warleader is the replacement.

## Rebuilt against the exact collection (2026-12-23)

`arena-collection.toml` showed the Rhystic list had missed most of the original research
picks: Agrus Kos ×4, Aurelia, the Law Above ×4, Swiftblade Vindicator ×4, Daredevil ×2.
They're vigilant, so the second combat is the whole board again and the patch cards
(Rustler Rampage, Soaring Stoneglider, Tactical Officer, Kirk) are out. Get Lost ×3 is
owned too. A vigilant body by turn 4 in 93% of games.

Rotation (2027-02-02) takes Agrus Kos, Aurelia, the Law Above and Get Lost. Planned
swaps: Soaring Stoneglider, Kirk, Commanding Officer, Harsh Annotation, and Aurelia, the
Warleader (one owned).

Playtesting (2026-12-23): Stormbeacon Blade triggered once. Equip {2} plus three attackers
only lines up on turns that were already winning. −3 Blade, +2 Voice of Victory (all four
main: mobilize bodies every combat, and no counterspells or instant-speed removal on our
turn), +1 Aurelia, the Law Above (fourth copy) as the card-draw slot.

+2 Lightstall Inquisitor ({W} 2/1 vigilance, owned) for −1 Boros Charm −1 Seam Rip. A
vigilant one-drop attacks in both combats and turns on Aurelia's and Kinscaer's attacker
counts by turn 3. It was in the owned-rares list at the rebuild and got skipped because
that pass looked at two-drops and up.

## Maybeboard (2026-12-23)

Every card considered for the deck lives in the deck file's Maybeboard, each with a comment
on why it isn't in. That's the single place for "what about X". `tools/arena-export` prints
the Arena import (main deck and sideboard, never the maybeboard).

Watch list from it: **Full Throttle** (own 1; four combats with Raph & Leo) as top end,
**Painter's Studio** as rotating card advantage, and post-rotation **Soaring Stoneglider**,
**Harsh Annotation** and **Aurelia, the Warleader**.
