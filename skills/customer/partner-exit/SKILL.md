---
name: partner-exit
description: >-
  Use when exiting a named partnership or channel: notice, customers, IP,
  economics, message. NOT for channel-conflict, not partner-memo, not churn-
  save.
license: MIT
---

# Partner Exit

**Partner / channel exit pack — one page** — named partner, contract path (convenience / cause / non-renew), notice & cure, customer continuity, IP & data, economics wind-down, message trio, one ASK. Default: SaaS / ISV channel or alliance exit; same spine for distributor / reseller / technology partnership.

Method origin: public channel-exit playbooks (Umbrex lifecycle & exit: notice/cure, customer continuity, replacement coverage) + high-level termination checklists (read the master agreement first; convenience vs cause vs expiry) + SaaS/public partner terms patterns (e.g. HubSpot Solutions Partner: notice periods, effects on end-user subscriptions) + exit/transition-assistance clause primers (data return, transition services). Reconstruct the operator pack. Do not practise law.

If they want a termination-law lecture: one paragraph then produce or stop.

## When to use

- Decision is made (or nearly made) to exit a **named** partner / channel relationship
- Notice window or auto-renew is approaching and exit must be planned
- Performance failure, strategy change, or M&A forces unwind
- Customers, IP, MDF/rebates, and message are still unowned
- Transition assistance is undefined and leverage is about to hit zero

## When not to use

- Two partners fighting over **one account this week** — [Channel Conflict](../channel-conflict/SKILL.md)
- Whether to **enter / hire / vendor / partner** with a counterparty — [Partner Memo](../../bet/partner-memo/SKILL.md)
- Saving a **customer** renewal — [Churn Save](../churn-save/SKILL.md)
- Live vendor SOW change mid-delivery — [Vendor SOW](../../deliver/vendor-sow/SKILL.md) / [Change Control](../../deliver/change-control/SKILL.md)
- Post-M&A contract move — [Contract Novation](../../integrate/contract-novation/SKILL.md)

If the partner is unnamed or exit is still "maybe later" with no date, stop.

## Modes

| Mode | When | Output |
|---|---|---|
| **produce** | Default. Named partner + agreement access | Exit pack + ASK |
| **redline** | They pasted "just stop paying / cut access" | Force notice path, customers, IP; kill cowboy exit |
| **refuse** | No agreement, or dual-quote war mislabelled as exit | Issues list. Stop |

## Hard rules

1. **Read the termination clause first.** Path: convenience / cause (+ cure) / non-renewal. Wrong path = wrongful-termination risk (public primers). Not legal advice — flag for counsel.
2. **Notice and cure on the page** with calendar dates. Auto-renew windows are load-bearing.
3. **Customers first.** Named top accounts, who owns the relationship post-exit, one customer message, replacement coverage or HOLE.
4. **IP, data, access.** Return/destruction, brand/license wind-down, portal keys, MDF creatives — owner + date.
5. **Economics wind-down.** Open orders, unpaid commissions/rebates, clawbacks, transition services fees — numbers from books or HOLE. Do not invent.
6. **Message trio:** partner notice (factual), internal field script, customer continuity note. No smear.
7. **One ASK** — named commercial lead / GC / MD to authorize notice on date X under path Y.
8. **Do not** run a live two-quote conflict here — that is [Channel Conflict](../channel-conflict/SKILL.md).
9. **Do not** re-open "should we partner" — that was [Partner Memo](../../bet/partner-memo/SKILL.md); this is exit.
10. **One page** (+ optional customer annex).

## Intake

If **two** of 1–4 are missing after one round: issues list, not a fake exit.

1. Named partner + agreement (or clear HOLE that counsel must fetch) — load-bearing
2. Exit reason (performance / strategy / cause evidence / convenience) — load-bearing
3. Desired effective date / notice deadline — load-bearing
4. Top customers touched by this partner — load-bearing
5. Open economics (orders, rebates, MDF, commissions)
6. IP / data / portal inventory
7. Replacement route (direct, other partner, none)
8. Who signs the notice (and whether GC engaged)

## Output shape

```
PARTNER EXIT PACK  —  NOT LEGAL ADVICE  |  [partner]  |  as-of: [date]
ASK: [owner] to [authorize notice under PATH] on [date] (cure ends [ ] / n/a)

PATH AND CLOCK
Agreement: [title, date]     Path: convenience | cause | non-renew
Notice required: [N days]     Cure: [N days / n/a]     Auto-renew trap: [date / none]
Evidence for cause (if any): [ ] or "use convenience"

CUSTOMERS
| Account | ARR/impact | Owner today | Owner after | Message date |
|  |  |  |  |  |
Replacement coverage: [direct / partner B / HOLE]

IP / DATA / ACCESS
Return or destroy by: [ ]     Portals off: [ ]     Brand/license end: [ ]

ECONOMICS
Open orders: [ ]     Unpaid commissions/rebates: [ ]     Clawback risk: [ ]
Transition assistance: [in contract / negotiate TSA / HOLE]     Est. cost: [or HOLE]

MESSAGE TRIO
1 Partner notice (factual): [owner]     2 Field script: [ ]     3 Customer note: [ ]

NOT THIS PAGE
Same-week two quotes → channel-conflict    Enter/align partner → partner-memo
Save a customer → churn-save

Holes: [ ]
```

Annex: the bundled template customer-continuity.md in this skill.

## QA (must pass)

1. Named partner; path and notice dates (or HOLE + counsel fetch).
2. Customer continuity table or explicit HOLE on top accounts.
3. IP/data/access wind-down owned.
4. Economics from books or labelled HOLE — no invented $.
5. Message trio named.
6. One ASK: authorize notice, path, date.
7. "Not legal advice" on page.
8. Not channel-conflict, not partner-memo, not churn-save.

If 1, 2, 6, or 7 fail: do not ship.

## Escalate / stop

- Cause evidence thin but they insist on cause → counsel; prefer convenience if available.
- Partner may sue / regulated channel (franchise, insurance, health) → GC before notice.
- Customers already churning → still this pack for partner exit; parallel [Churn Save](../churn-save/SKILL.md) per customer.
- Live quote war this week → [Channel Conflict](../channel-conflict/SKILL.md) first; exit later.

## Related

- [Channel Conflict](../channel-conflict/SKILL.md) — live two-party quote war; this is planned unwind
- [Partner Memo](../../bet/partner-memo/SKILL.md) — enter/align; this is leave
- [Churn Save](../churn-save/SKILL.md) — keep the customer, not the partner
- [Vendor SOW](../../deliver/vendor-sow/SKILL.md) — if the "partner" was really a vendor
- [Deal Desk](../deal-desk/SKILL.md) — special pricing still live during notice

## Bundled templates

These templates ship in this skill. The directory package does not keep them as separate files.

### customer-continuity.md

# Partner Exit — customer continuity annex

Partner: [ ]  Notice date: [ ]  Effective: [ ]

| Account | Segment | Impact (ARR or HOLE) | Owner today (partner/field) | Owner after exit | Replacement route | Customer message date | Status |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  | direct / other partner / HOLE |  | planned/sent |

End-user subscriptions generally survive partner exit — confirm in agreement; do not cancel customers by accident.
