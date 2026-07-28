# Flosana — Full Client Discovery Questionnaire

*Answer as the app's product owner. Mark anything as "not sure — advise us" and we'll bring options. This document drives what we build; the more precise the answers, the fewer surprises during development.*

---

## A. The Product — What is sold?
1. What are the core purchasable things? (Individual meals / fixed plans / weekly bundles / custom-built meals / all?)
2. Do you sell fixed chef-decided meals, customer-built custom meals, or both?
3. For custom meals, what exactly can a customer choose? (Protein type, protein grams, carb base, veg, sauce, seasoning, portion, calorie target?)
4. Are there preset "recipes/templates" a customer starts from and then tweaks, or fully blank build-your-own?
5. Is there a rotating base menu? How often does it change — daily, weekly, seasonally?
6. How many distinct dishes are available at any time?
7. What portion sizes/tiers exist (Regular / Large / XL / custom grams)? Exact sizes/weights?
8. Do you sell add-ons — snacks, drinks, shakes, supplements, sauces, desserts, bread?
9. Do you sell bundles/packs (e.g. "5 lunches", "cut week", "bulk pack", "family pack")? List them.
10. Will every meal show macros (protein/carbs/fat) and calories? Who calculates and guarantees accuracy?
11. Do you show additional nutrition detail — fiber, sugar, sodium, ingredients weight, glycemic info?
12. Which dietary tags do you want? (High-protein, low-carb, keto, paleo, vegan, vegetarian, pescatarian, gluten-free, dairy-free, low-FODMAP…)
13. How are allergens handled — display EU-14 list per meal? "May contain / cross-contamination" disclaimers?
14. Can customers exclude specific ingredients globally (e.g. "never send cilantro")?
15. Can a customer customize/substitute a menu meal (swap sides, remove items)? Free or surcharge?
16. How are meals packaged (single tray, sealed, microwave-safe, eco/compostable)?
17. Are there reheating instructions shown per meal?
18. Shelf life per meal — how many days fresh? Does this cap how many can be ordered at once?
19. Are meals delivered fresh (chilled) or frozen? Both options?
20. Do you offer spice level / cooking preference options (mild/medium/hot, well-done)?

## B. Meal Recommendations & Personalization
21. Should the app recommend meals based on the customer's goal (cut/bulk/maintain) and macros?
22. Should it auto-build a daily/weekly plan hitting a calorie/macro target?
23. Do you want a "chef's choice / surprise me" option?
24. Should past orders and ratings influence recommendations?
25. Any nutritionist-designed programs (e.g. "12-week transformation") to sell as products?

## C. Subscriptions
26. How many subscription tiers? Name and describe each.
27. What defines a plan — meals/day, meals/week, number of days, calorie band, goal?
28. Billing cycle — weekly, bi-weekly, 4-weekly, monthly?
29. Minimum commitment or fully flexible?
30. Does it auto-renew? When exactly is the customer charged relative to delivery?
31. Can customers pause? Max pause length, notice required, does billing pause too?
32. Can customers skip individual days/meals? Do skips become credit or are they lost?
33. Can customers swap meals within their plan each week, and until what cutoff?
34. Can they change plan mid-cycle (up/downgrade)? How is proration handled?
35. Discount for subscribing vs one-time — how much?
36. Free trial / discounted first week / first box?
37. Cancellation policy — notice period, refund of unused portion?
38. Can a subscription be gifted to someone else?
39. Can a customer hold a spot but change delivery days weekly (flexible scheduling)?

## D. One-Time / À La Carte
40. Can customers order without subscribing?
41. Same menu as subscription, or a subset/different?
42. Minimum order value or minimum item count?
43. Priced higher per meal than subscription? By how much?
44. Can a one-time buyer later convert to a subscription with their order pre-filled?

## E. Pricing & Fees
45. Full price list — price per meal by size and category.
46. Plan prices per tier.
47. Delivery fee — per delivery, per order, per zone, or distance-based? Exact amounts.
48. Free-delivery threshold (order over €X)?
49. Is pickup free / discounted vs delivery?
50. Do custom meals or premium proteins (salmon, steak, seafood) cost extra? How much?
51. Tax (IGIC) — included in shown prices or added at checkout? What rate(s)?
52. Currency — EUR only, or multi-currency for tourists?
53. Surcharges — peak days, holidays, express, small-order fee, remote-zone fee?
54. Tipping — do you want customers to tip drivers? Suggested amounts?
55. Deposit or fee for reusable packaging returns?

## F. Delivery — Coverage & Schedule
56. Where do you deliver — whole Tenerife or specific municipalities/zones? List them.
57. Do fees or availability vary by zone? Provide the zone→fee map if so.
58. Which days of the week do you deliver? (e.g. Mon–Sat)
59. Days you never deliver (specific weekday, Sundays, public holidays, blackout dates)?
60. For subscriptions, deliver every day or batch-deliver several days at once (e.g. 3 drops/week for 6 days of food)?
61. Delivery time windows/slots offered (fixed windows, customer-chosen, "morning/evening")?
62. Same-day, next-day, or scheduled-in-advance?
63. Order cutoff time for a given delivery day?
64. How far ahead can a customer schedule deliveries?
65. Who delivers — own drivers or third-party courier? Which service?
66. Do you need live driver tracking/map, or just status updates?
67. Do you need proof of delivery (photo, signature, PIN)?
68. Contactless / leave-at-door option?
69. Delivery instructions field (gate code, floor, "call on arrival")?
70. How are failed/missed deliveries handled — retry, leave, refund, credit?
71. What about customer no-show / no-access? Any re-delivery fee?
72. Do you deliver to special locations — gyms, offices, hotels, apartment lobbies, cold lockers?
73. Cold-chain constraints — max time out of refrigeration, temperature logging needed?
74. Do you guarantee a delivery window, or best-effort ETA?
75. Can a customer reschedule a specific delivery? Cutoff and any fee?
76. Can a customer change the delivery address for a single upcoming order?

## G. Pickup
77. How many pickup locations? Addresses.
78. Pickup hours per location.
79. Lead time before an order is ready.
80. Do customers choose a pickup time slot, or "ready in X min"?
81. Any locker/fridge self-pickup, or always counter service?
82. Pickup notifications ("your order is ready")?
83. What ID/confirmation is needed to collect (order code, QR)?

## H. Scheduling & Recurrence
84. On subscribing, does the customer set a recurring weekly schedule (which days, which meals)?
85. Different meals per day, or same daily?
86. Can they edit an upcoming delivery (meals, date, address) — until what cutoff?
87. How do holidays affect the schedule — auto-skip, reschedule, notify?
88. Can they set a vacation/hold on the whole plan for a date range?

## I. Ordering Flow & Cart
89. Minimum order rules (value, item count) — for one-time and for delivery eligibility?
90. Can an order be edited or cancelled after placing? Until when? Any fee?
91. Reorder a past order in one tap?
92. Favorites / saved meals list?
93. What filters and sorting matter in the menu (by macro, calories, price, tag, prep time, popularity)?
94. Is search important (search meals by name/ingredient)?
95. Do you want a cart that mixes subscription + one-time + add-ons in a single checkout, or separate flows?

## J. Accounts & Users
96. Sign-up methods — email, phone/OTP, Apple, Google, social? Guest checkout allowed?
97. Profile data collected — dietary prefs, allergens, goal, height/weight/activity for macro calc?
98. Multiple delivery addresses per account?
99. One account ordering for multiple people (household, family, team)?
100. Corporate/B2B accounts (gyms, offices, wellness programs)?
101. Account deletion & data export (GDPR) — self-service in app?

## K. Gym / Nutrition Features
102. Macro & calorie tracking in-app (daily totals vs goals)?
103. Goal setting (lose fat / build muscle / maintain) driving recommendations?
104. Integrations with Apple Health, Google Fit, MyFitnessPal, Fitbit, Garmin?
105. Coach/trainer-recommended plans, or gym partnerships (co-branded plans, promo codes)?
106. Progress tracking (weight log, streaks, adherence)?

## L. Payments
107. Payment methods — card, Apple Pay, Google Pay, PayPal, Bizum, cash on delivery/pickup?
108. Preferred processor (Stripe, Redsys, other)? Existing merchant account?
109. Subscription billing — charge upfront per cycle or per delivery? Retry logic on failed payment?
110. Refunds & credits policy for cancelled/missed/wrong orders? Store-credit wallet?
111. Do you need Spanish invoices/facturas for customers or businesses? Auto-generated?
112. Split payment or paying partly with wallet/points + card?
113. Handling of failed/declined subscription payments — pause, retry, notify, grace period?

## M. Promotions, Loyalty & Growth
114. Referral program — give €X / get €Y? Exact amounts and rules?
115. Referral abuse/fraud controls (one reward per new paying customer)?
116. Discount codes — types (%/fixed/free delivery/first order), stacking rules?
117. First-order discount amount?
118. Loyalty/points — earn rate and redemption value? Tiers (silver/gold)?
119. Gift cards — sell them? Denominations?
120. Seasonal campaigns (New Year fitness, summer cut) — need a way to run them?
121. Streak/adherence rewards or gamification?

## N. Notifications & Communication
122. Which events notify — order confirmed, preparing, out for delivery, delivered, renewal reminder, cutoff reminder, promos, plan ending?
123. Channels — push, SMS, email, WhatsApp?
124. Marketing opt-in — required, granular (order vs promo), frequency caps?
125. Do you want segmented campaigns (e.g. lapsed subscribers, high-spenders)?

## O. Reviews, Ratings & Feedback
126. Rate meals and delivery separately?
127. Reviews public to other users, or private to kitchen?
128. Incentivize reviews (points for rating)?
129. Should low ratings trigger a support follow-up or auto-credit?
130. Should meal ratings influence menu decisions/reporting?

## P. Support
131. Support channels — in-app chat, WhatsApp, phone, email?
132. Support hours?
133. FAQ / help center in-app?
134. Live chat handoff to a human, or bot first?

## Q. Operations, Kitchen & Inventory
135. Daily capacity limit (max orders/meals per day)? Per zone limits?
136. How to handle sold-out meals — hide, waitlist, auto-substitute?
137. How do orders reach the kitchen — dashboard, printed tickets, POS, KDS, email?
138. Existing systems to integrate (POS, accounting, ERP/Business Central, inventory, delivery software)?
139. Who updates menu, prices, availability daily — admin panel needed. Who are the users?
140. Ingredient sourcing/suppliers — any "local Canarian produce" story to surface in-app?
141. Prep lead time — how long before a delivery day must an order be locked for the kitchen?
142. Batch cooking model — do you cook to order or cook batches and allocate?
143. Food-safety/HACCP requirements that affect labeling, dates, or temperature logging?

## R. Admin, Roles & Reporting
144. Admin roles needed (owner, manager, kitchen, driver, support)? Permissions per role?
145. Reports needed — daily orders, revenue, popular meals, subscriber churn, delivery performance, wastage?
146. Driver app/view for their route/delivery list, with status updates and proof-of-delivery?
147. Export data (CSV) for accounting?
148. Real-time order dashboard for the day's operations?

## S. Localization & Legal
149. Languages — Spanish, English, German, others?
150. Default language and auto-detect by device?
151. Legal docs — allergen declaration, GDPR privacy policy, terms, cookie/consent, returns policy. Drafted already?
152. Age/eligibility restrictions?
153. Business entity for invoicing/tax (CIF, IGIC handling, invoice numbering)?
154. Data retention policy (how long to keep order/customer data)?

## T. Platform, Branding & Tech
155. Confirm platforms — iOS and Android (Flutter)? Also web/responsive?
156. Need a kitchen tablet/KDS app or a driver app as separate builds?
157. Existing branding — logo, colors, fonts, tone? (The mockups use placeholder Flo branding.)
158. Existing website/domain (flosana.es) — keep, replace, or link to app?
159. Existing customer/menu/order data to migrate?
160. Any hosting/backend preferences or existing infrastructure?
161. Analytics — what do you want tracked (funnels, conversion, retention)? Any preferred tools?

## U. App UX & Accessibility
162. Onboarding — should first launch collect goal, dietary prefs, and allergens to personalize immediately?
163. Should the app work offline for browsing (view menu without connection)?
164. Dark mode required?
165. Accessibility needs — large text, screen-reader support, high contrast?
166. Any specific screens or flows Flo already has strong opinions about?
167. Home screen priority — what's the first thing a returning user should see (today's delivery, menu, plan status)?

## V. Business Context & Roadmap
168. Target launch date?
169. Expected order volume at launch and in 6–12 months?
170. Expansion plans (other Canary Islands, mainland Spain)?
171. Competitor apps you like or want to beat?
172. What does success look like 6 months post-launch?
173. Budget range and priority — MVP fast, or full-featured first?
174. Which features are must-have for launch vs nice-to-have later? (Please rank.)

## W. Content
175. Who provides meal photos, descriptions, macros, copy?
176. Professional photography available, or do we need placeholders/stock?
177. Brand voice/tone (energetic gym vibe, premium clean-eating, friendly local)?
178. Multi-language content — who translates?

## X. Edge Cases (commonly forgotten)
179. Meal sells out after a customer already subscribed to it — what happens?
180. Ingredient substitutions when something's unavailable — allowed? Customer approval?
181. Address outside the delivery zone — block, waitlist, offer pickup?
182. Partial delivery (part of order unavailable) — refund/credit/substitute?
183. Cross-contamination disclaimer for severe allergies?
184. Customer changes dietary restriction mid-subscription — how do existing scheduled meals adjust?
185. Payment fails on renewal day — deliver on grace or pause immediately?
186. Customer moves address mid-subscription to a non-served zone?
187. Weather/road issue prevents delivery — mass-notify + credit flow?
188. Duplicate/accidental order — self-service cancel window?
189. Fraud/chargeback handling policy?
190. What happens to a customer's data and active plan if they request account deletion mid-cycle?

---

*Prepared for the Flosana app project. Tenerife, Canary Islands. Meal-prep app — subscription & one-time, delivery or pickup.*
